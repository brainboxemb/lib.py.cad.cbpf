"""Observe native case artifacts without guessing workspace or trace names."""

import hashlib
import json
import re
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path, PurePosixPath
from typing import Any

_active: tuple[Path, dict[Path, dict[Path, str]]] | None = None


@contextmanager
def observe_native_case(output: Path) -> Iterator[list[dict[str, str]]]:
    """Collect changed wire traces from workspaces requested during one case."""
    global _active
    if _active is not None:
        raise RuntimeError("Nested native case capture")
    workspaces: dict[Path, dict[Path, str]] = {}
    output = output.resolve()
    artifacts: list[dict[str, str]] = []
    _active = (output, workspaces)
    try:
        yield artifacts
    finally:
        _active = None
        for workspace, before in sorted(workspaces.items()):
            for path in _json_files(workspace):
                try:
                    data = path.read_bytes()
                except OSError:
                    continue
                digest = hashlib.sha256(data).hexdigest()
                if before.get(path) == "":
                    continue
                if digest != before.get(path) and _is_trace(data):
                    artifacts.append(
                        {
                            "kind": "jsonrpc-trace",
                            "path": path.relative_to(output).as_posix(),
                            "sha256": digest,
                        }
                    )


def record_native_workspace(workspace: Path) -> None:
    """Register the actual native command workspace, if a case is active."""
    if _active is None:
        return
    output, workspaces = _active
    workspace = workspace.resolve()
    if not workspace.is_relative_to(output / "examples"):
        raise ValueError("Native artifact workspace outside evidence root")
    if workspace not in workspaces:
        workspaces[workspace] = {path: _digest(path) for path in _json_files(workspace)}


def retained_case_artifacts(
    report: Path,
    output: Path,
    *,
    source_sha: str,
    step: str,
    native_scope: str,
) -> dict[str, list[dict[str, str]]]:
    """Resolve actual retained trace bytes, including relocated worker evidence."""
    sidecar = report.with_suffix(".artifacts.json")
    if not sidecar.is_file():
        return {}
    data = json.loads(sidecar.read_text(encoding="utf-8"))
    if (
        data.get("schema") != 1
        or data.get("source_sha") != source_sha
        or data.get("step") != step
        or data.get("native_scope") != native_scope
    ):
        raise ValueError("Stale native artifact evidence")
    result: dict[str, list[dict[str, str]]] = {}
    for case in data["cases"]:
        node = case["nodeid"]
        if node in result or "::" not in node:
            raise ValueError("Ambiguous native artifact case")
        links = []
        for artifact in case["artifacts"]:
            relative = PurePosixPath(artifact["path"])
            if (
                relative.is_absolute()
                or ".." in relative.parts
                or len(relative.parts) < 3
                or relative.parts[0] != "examples"
                or artifact["kind"] != "jsonrpc-trace"
                or not re.fullmatch(r"[a-f0-9]{64}", artifact["sha256"])
            ):
                raise ValueError("Invalid native artifact path or digest")
            for candidate in (report.parent.parent / relative, output / relative):
                if (
                    candidate.is_file()
                    and candidate.resolve().is_relative_to(output.resolve())
                    and _digest(candidate) == artifact["sha256"]
                ):
                    links.append(
                        {**artifact, "path": candidate.relative_to(output).as_posix()}
                    )
                    break
        result[node] = links
    return {node: links for node, links in result.items() if links}


def _json_files(workspace: Path) -> list[Path]:
    return sorted(
        path
        for path in workspace.glob("*.json")
        if path.is_file() and not path.is_symlink()
    )


def _digest(path: Path) -> str:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return ""


def _is_trace(data: bytes) -> bool:
    try:
        rows: Any = json.loads(data)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return False
    return isinstance(rows, list) and any(
        isinstance(row, dict)
        and any(
            isinstance(row.get(key), dict) and row[key].get("jsonrpc") == "2.0"
            for key in ("request", "response")
        )
        for row in rows
    )
