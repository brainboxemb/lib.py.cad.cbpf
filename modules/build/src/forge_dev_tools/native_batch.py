"""Batch native test sessions by immutable runtime image, not by CAD model."""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any
from uuid import uuid4

from forge_dev_tools.layout import runtime_config, runtime_digest_matches
from forge_dev_tools.verification_artifacts import record_native_workspace

# Every CLI launch has its own writable home and temporary state. Records
# distinguish observed process launches from merely generated commands.
_SESSION_SCRIPT = r"""set -eu
workspace=$1
shift
records="$workspace/native-sessions"
mkdir -p "$records"
record=$(mktemp "$records/launch.XXXXXX")
printf '%s\n%s\n' "$1" "$(date +%s%N)" > "$record"
home=$(mktemp -d /tmp/forge-native.XXXXXX)
export HOME="$home" TMPDIR="$home"
{host_policy}
status=0
"$@" || status=$?
rm -rf "$home"
printf '%s\n%s\n' "$status" "$(date +%s%N)" > "$record.done"
exit "$status"
"""

_EXECUTABLES = {"solidcraft": "solidcraft-cli", "mitcad": "mitcad-cli"}
_active: RuntimeBatch | None = None


@contextmanager
def native_batch(step: Path, output: Path, *, mode: str = "batch") -> Iterator[None]:
    """Own one test session's containers and retain measured launch evidence."""
    global _active
    if _active is not None:
        raise RuntimeError("Nested native runtime batches are not supported")
    batch = RuntimeBatch(step, output, mode=mode)
    _active = batch
    key = "CBPF_SOLIDCRAFT_ALLOWED_PATHS"
    previous = os.environ.get(key)
    try:
        # The selected immutable runtime owns this policy, not model code
        # or ambient developer settings. The Docker UID is non-root.
        if batch.legacy_path_policy and batch.solidcraft_allowed_paths:
            os.environ[key] = os.pathsep.join(batch.solidcraft_allowed_paths)
        else:
            os.environ.pop(key, None)
        yield
    finally:
        _active = None
        if previous is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = previous
        batch.close()


def native_command(output: Path, *, role: str = "solidcraft") -> tuple[str, ...]:
    """Return a fresh native CLI command inside the selected test runtime."""
    if _active is None:
        raise RuntimeError("Native command requires the session's runtime batch")
    return _active.command(output, role=role)


class RuntimeBatch:
    """Own container lifetimes while keeping CAD document lifetimes independent."""

    def __init__(self, step: Path, output: Path, *, mode: str = "batch") -> None:
        """Read the selected snapshot's runtime pins and evidence location."""
        if mode not in {"batch", "isolated"}:
            raise ValueError(f"Unknown native runtime mode: {mode}")
        self._output = output.resolve()
        self._mode = mode
        self._config = runtime_config(step)
        solidcraft = self._config["solidcraft"]
        paths = solidcraft.get("allowed_paths", [])
        if (
            not isinstance(paths, list)
            or not all(isinstance(path, str) and path.startswith("/") for path in paths)
            or any(os.pathsep in path for path in paths)
        ):
            raise ValueError("Invalid SolidCraft runtime allowed paths")
        self.solidcraft_allowed_paths = tuple(paths)
        policy = solidcraft.get("path_policy", "connector-env")
        if policy not in ("connector-env", "host"):
            raise ValueError("Invalid SolidCraft runtime path policy")
        self.legacy_path_policy = policy == "connector-env"
        self._runtimes: dict[str, dict[str, Any]] = {}
        self._containers: dict[str, str] = {}
        self._failures: dict[str, str] = {}
        self._starts: dict[str, float] = {}
        self._started = time.monotonic()

    def command(self, output: Path, *, role: str) -> tuple[str, ...]:
        """Resolve a known runtime and constrain writes to the evidence root."""
        workspace = output.resolve()
        if (
            role not in _EXECUTABLES
            or not workspace.is_relative_to(self._output / "examples")
            or not workspace.is_dir()
        ):
            raise ValueError("Invalid native runtime role or test workspace")
        record_native_workspace(workspace)
        if role in self._failures:
            raise RuntimeError(self._failures[role])
        if role not in self._runtimes:
            try:
                self._prepare(role)
            except Exception as error:
                self._failures[role] = str(error)
                raise
        runtime = self._runtimes[role]
        prefix: tuple[str, ...]
        if self._mode == "batch":
            prefix = ("docker", "exec", "-i", self._containers[role])
        else:
            prefix = self._isolated(runtime["image_id"], workspace)
        host_policy = ""
        if role == "solidcraft" and not self.legacy_path_policy:
            flags = [
                value
                for path in self.solidcraft_allowed_paths
                for value in ("--allow-path", path)
            ]
            if flags:
                # The host owns the runtime's native grants. Append only to MCP
                # startup, using quoted argv rather than guest environment.
                host_policy = (
                    'if [ "${2:-}" = mcp ]; then\n'
                    f'    set -- "$@" {shlex.join(flags)}\n'
                    "fi"
                )
        return (
            *prefix,
            "sh",
            "-c",
            _SESSION_SCRIPT.format(host_policy=host_policy),
            "forge-native",
            str(workspace),
            _EXECUTABLES[role],
        )

    def close(self) -> None:
        """Remove every owned container and fail on incomplete process evidence."""
        cleanup_errors = []
        for role, name in self._containers.items():
            try:
                subprocess.run(
                    ["docker", "rm", "-f", name],
                    check=True,
                    capture_output=True,
                    timeout=30,
                )
            except (OSError, subprocess.SubprocessError) as error:
                cleanup_errors.append(f"{role}: {error}")
        sessions, incomplete = self._sessions()
        report = {
            "schema": 1,
            "mode": self._mode,
            "runtimes": self._runtimes,
            "solidcraft_allowed_paths": list(self.solidcraft_allowed_paths),
            "solidcraft_path_policy": (
                "connector-env" if self.legacy_path_policy else "host"
            ),
            "batch_container_starts": len(self._starts),
            "container_start_seconds": self._starts,
            "observed_cli_launches": len(sessions) + len(incomplete),
            "completed_cli_launches_by_role": {
                role: sum(row["executable"] == cli for row in sessions)
                for role, cli in _EXECUTABLES.items()
            },
            "completed_cli_seconds": sum(row["duration_seconds"] for row in sessions),
            "isolated_session_container_starts": (
                len(sessions) + len(incomplete) if self._mode == "isolated" else 0
            ),
            "sessions": sessions,
            "incomplete_sessions": incomplete,
            "cleanup_errors": cleanup_errors,
            "preparation_errors": self._failures,
            "duration_seconds": time.monotonic() - self._started,
        }
        (self._output / "runtime-batch.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8"
        )
        if cleanup_errors or incomplete or self._failures:
            raise RuntimeError("Native runtime batch has incomplete lifecycle evidence")

    def _prepare(self, role: str) -> None:
        if role == "solidcraft":
            runtime = json.loads(
                (self._output / "runtime.json").read_text(encoding="utf-8")
            )
            if (
                runtime["image"] != self._config["solidcraft"]["image"]
                or runtime["cli_version"]
                != f"solidcraft-cli {self._config['solidcraft']['version']}"
                or not runtime_digest_matches(self._config["solidcraft"], runtime)
            ):
                raise RuntimeError(
                    "SolidCraft runtime evidence differs from snapshot pin"
                )
        else:
            pin = self._config["mitcad"]
            image = pin["image"]
            if not re.fullmatch(
                r"ghcr\.io/brainboxemb/cad-mitcad@sha256:[0-9a-f]{64}", image
            ):
                raise ValueError("Mitcad requires an immutable repository digest")
            subprocess.run(["docker", "pull", image], check=True, timeout=180)
            metadata = json.loads(
                subprocess.check_output(
                    ["docker", "image", "inspect", image], text=True, timeout=30
                )
            )[0]
            if image not in metadata["RepoDigests"]:
                raise RuntimeError("Mitcad runtime digest differs from snapshot pin")
            runtime = {
                "image": image,
                "image_id": metadata["Id"],
                "repo_digests": metadata["RepoDigests"],
            }
        image_id = runtime["image_id"]
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", image_id):
            raise RuntimeError("Invalid observed native image identity")
        if self._mode == "batch":
            self._start_container(role, image_id)
        if role == "mitcad":
            prefix = (
                ("docker", "exec", self._containers[role])
                if self._mode == "batch"
                else self._isolated(image_id, self._output)
            )
            raw_version = subprocess.check_output(
                [*prefix, "mitcad-cli", "--version"], text=True, timeout=60
            ).strip()
            versions = re.findall(r"(?<![\d.])\d+\.\d+\.\d+(?![\d.])", raw_version)
            expected = str(self._config["mitcad"]["version"])
            if versions != [expected]:
                raise RuntimeError(
                    f"Expected Mitcad {expected}, observed {raw_version}"
                )
            runtime["cli_version"] = f"mitcad-cli {expected}"
            runtime["cli_version_output"] = raw_version
            (self._output / "mitcad-runtime.json").write_text(
                json.dumps(runtime, indent=2) + "\n", encoding="utf-8"
            )
        self._runtimes[role] = runtime

    def _start_container(self, role: str, image_id: str) -> None:
        name = f"forge-native-{uuid4().hex}"
        self._containers[role] = name
        started = time.monotonic()
        subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "-d",
                "--init",
                "--name",
                name,
                "--network",
                "none",
                "--user",
                f"{os.getuid()}:{os.getgid()}",
                "-e",
                "HOME=/tmp",
                "-v",
                f"{self._output}:{self._output}",
                "--entrypoint",
                "sleep",
                image_id,
                "infinity",
            ],
            check=True,
            capture_output=True,
            timeout=60,
        )
        self._starts[role] = time.monotonic() - started
        observed = subprocess.check_output(
            ["docker", "inspect", "--format", "{{.Image}}", name],
            text=True,
            timeout=30,
        ).strip()
        if observed != image_id:
            raise RuntimeError("Batch container did not start the verified image")

    @staticmethod
    def _isolated(image_id: str, output: Path) -> tuple[str, ...]:
        return (
            "docker",
            "run",
            "--rm",
            "-i",
            "--network",
            "none",
            "--user",
            f"{os.getuid()}:{os.getgid()}",
            "-e",
            "HOME=/tmp",
            "-v",
            f"{output}:{output}",
            image_id,
        )

    def _sessions(self) -> tuple[list[dict[str, Any]], list[str]]:
        sessions = []
        incomplete = []
        for record in sorted(self._output.rglob("native-sessions/launch.*")):
            if record.name.endswith(".done"):
                continue
            relative = str(record.relative_to(self._output))
            try:
                executable, started = record.read_text().splitlines()
                status, finished = (
                    record.with_name(record.name + ".done").read_text().splitlines()
                )
                if executable not in _EXECUTABLES.values():
                    raise ValueError("Unknown executable in native process record")
                duration = (int(finished) - int(started)) / 1e9
                if duration < 0:
                    raise ValueError("Invalid native process duration")
                sessions.append(
                    {
                        "record": relative,
                        "executable": executable,
                        "exit_status": int(status),
                        "started_ns": int(started),
                        "finished_ns": int(finished),
                        "duration_seconds": duration,
                    }
                )
            except (OSError, ValueError):
                incomplete.append(relative)
        return sessions, incomplete
