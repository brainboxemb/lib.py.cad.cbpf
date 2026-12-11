"""Runtime batching is tested without substituting native geometry."""

import json
import os
import subprocess
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools.native_batch import native_batch, native_command
from forge_dev_tools.verification_artifacts import observe_native_case

_IMAGE_ID = "sha256:" + "a" * 64
_IMAGE = "ghcr.io/brainboxemb/cad-solidcraft:v0.3.10"
_MITCAD = "ghcr.io/brainboxemb/cad-mitcad@sha256:" + "b" * 64


@pytest.fixture
def workspace(tmp_path):
    step = tmp_path / "step0059"
    step.mkdir()
    (step / "runtime.yml").write_text(
        f'image: {_IMAGE}\nsolidcraft_version: "0.53.0"\n'
        f'mitcad:\n  image: {_MITCAD}\n  version: "0.79.0"\n'
    )
    output = tmp_path / "evidence"
    case = output / "examples" / "first"
    case.mkdir(parents=True)
    (output / "runtime.json").write_text(
        json.dumps(
            {
                "image": _IMAGE,
                "image_id": _IMAGE_ID,
                "cli_version": "solidcraft-cli 0.53.0",
                "repo_digests": [],
            }
        )
    )
    return step, output, case


def test_reuses_container_but_not_cli_process(workspace, monkeypatch):
    step, output, case = workspace
    run = Mock()
    inspect = Mock(return_value=_IMAGE_ID + "\n")
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.check_output", inspect)
    with native_batch(step, output):
        first = native_command(case)
        second = native_command(case)
        assert first[:4] == second[:4]
        assert first[:3] == ("docker", "exec", "-i")
        assert first[-1] == "solidcraft-cli"
        assert first[-2] == str(case)
        assert run.call_count == 1
        with pytest.raises(ValueError, match="workspace"):
            native_command(output)
        with pytest.raises(ValueError, match="role"):
            native_command(case, role="unknown")
    assert run.call_count == 2
    assert run.call_args_list[0].args[0][:4] == ["docker", "run", "--rm", "-d"]
    assert run.call_args_list[1].args[0] == ["docker", "rm", "-f", first[3]]
    report = json.loads((output / "runtime-batch.json").read_text())
    assert report["batch_container_starts"] == 1
    assert report["observed_cli_launches"] == 0


def test_isolated_mode_keeps_case_mount(workspace, monkeypatch):
    step, output, case = workspace
    run = Mock()
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    with native_batch(step, output, mode="isolated"):
        command = native_command(case)
        assert command[:4] == ("docker", "run", "--rm", "-i")
        assert f"{case}:{case}" in command
        assert _IMAGE_ID in command
    assert not run.called
    assert json.loads((output / "runtime-batch.json").read_text())["mode"] == "isolated"


def test_failed_container_identity_is_not_retried(workspace, monkeypatch):
    step, output, case = workspace
    run = Mock()
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    monkeypatch.setattr(
        "forge_dev_tools.native_batch.subprocess.check_output",
        Mock(return_value="sha256:wrong"),
    )
    with pytest.raises(RuntimeError, match="incomplete lifecycle"):
        with native_batch(step, output):
            for _ in range(2):
                with pytest.raises(RuntimeError, match="verified image"):
                    native_command(case)
    assert run.call_count == 2
    assert json.loads((output / "runtime-batch.json").read_text())["preparation_errors"]


def test_digest_mismatch_never_starts_container(workspace, monkeypatch):
    step, output, case = workspace
    (step / "runtime.yml").unlink()
    digest = _IMAGE.rsplit(":", 1)[0] + "@sha256:" + "b" * 64
    (step / "ci.yml").write_text(
        f"schema: 1\nruntimes:\n  solidcraft:\n    image: {_IMAGE}\n"
        f'    version: "0.53.0"\n    digest: {digest}\n'
    )
    run = Mock()
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    with pytest.raises(RuntimeError, match="incomplete lifecycle"):
        with native_batch(step, output):
            with pytest.raises(RuntimeError, match="differs from snapshot pin"):
                native_command(case)
    run.assert_not_called()


def test_mitcad_pin_is_prepared_once_and_recorded(workspace, monkeypatch):
    step, output, case = workspace
    run = Mock()
    inspect = Mock(
        side_effect=[
            json.dumps([{"Id": _IMAGE_ID, "RepoDigests": [_MITCAD]}]),
            _IMAGE_ID,
            "mitcad-cli 0.79.0",
        ]
    )
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.check_output", inspect)
    with native_batch(step, output):
        first = native_command(case, role="mitcad")
        assert native_command(case, role="mitcad") == first
        assert first[-1] == "mitcad-cli"
    assert run.call_args_list[0].args[0] == ["docker", "pull", _MITCAD]
    assert run.call_count == 3
    assert inspect.call_count == 3
    runtime = json.loads((output / "mitcad-runtime.json").read_text())
    assert runtime["repo_digests"] == [_MITCAD]
    assert runtime["cli_version"] == "mitcad-cli 0.79.0"


def test_process_records_and_private_home(workspace):
    step, output, case = workspace
    homes = []
    with native_batch(step, output, mode="isolated"):
        command = native_command(case)
        shell = command[command.index("sh") : -1]
        for _ in range(2):
            completed = subprocess.run(
                [*shell, "sh", "-c", 'printf "%s" "$HOME"'],
                capture_output=True,
                text=True,
                check=True,
            )
            homes.append(completed.stdout)
            assert not Path(completed.stdout).exists()
        # The local shell exercise is not a native CLI launch.
        for record in case.glob("native-sessions/launch.*"):
            if not record.name.endswith(".done"):
                _, started = record.read_text().splitlines()
                record.write_text(f"solidcraft-cli\n{started}\n")
    assert homes[0] != homes[1]
    report = json.loads((output / "runtime-batch.json").read_text())
    assert report["observed_cli_launches"] == 2
    assert report["isolated_session_container_starts"] == 2


def test_incomplete_process_evidence_fails(workspace):
    step, output, case = workspace
    with pytest.raises(RuntimeError, match="incomplete lifecycle"):
        with native_batch(step, output, mode="isolated"):
            record = case / "native-sessions" / "launch.incomplete"
            record.parent.mkdir()
            record.write_text("solidcraft-cli\n123\n")
    assert json.loads((output / "runtime-batch.json").read_text())[
        "incomplete_sessions"
    ]


def test_cleanup_failure_fails_gate(workspace, monkeypatch):
    step, output, case = workspace
    run = Mock(side_effect=[None, subprocess.CalledProcessError(1, ["docker", "rm"])])
    monkeypatch.setattr("forge_dev_tools.native_batch.subprocess.run", run)
    monkeypatch.setattr(
        "forge_dev_tools.native_batch.subprocess.check_output",
        Mock(return_value=_IMAGE_ID),
    )
    with pytest.raises(RuntimeError, match="incomplete lifecycle"):
        with native_batch(step, output):
            native_command(case)
    assert json.loads((output / "runtime-batch.json").read_text())["cleanup_errors"]


def test_requires_explicit_session(workspace):
    _, _, case = workspace
    with pytest.raises(RuntimeError, match="requires the session"):
        native_command(case)


def test_native_command_registers_actual_case_workspace(workspace):
    step, output, case = workspace
    with observe_native_case(output) as artifacts:
        with native_batch(step, output, mode="isolated"):
            native_command(case)
            (case / "wire.json").write_text(
                '[{"request": {"jsonrpc": "2.0", "method": "measure"}}]'
            )
    assert [row["path"] for row in artifacts] == ["examples/first/wire.json"]


def test_runtime_owned_allowed_paths(workspace, monkeypatch):
    step, output, _ = workspace
    key = "CBPF_SOLIDCRAFT_ALLOWED_PATHS"
    monkeypatch.setenv(key, "/ambient")
    with native_batch(step, output):
        assert key not in os.environ
    assert os.environ[key] == "/ambient"

    config = step / "runtime.yml"
    config.write_text(
        config.read_text() + "solidcraft_allowed_paths: [/usr/share/fonts]\n"
    )
    with native_batch(step, output):
        assert os.environ[key] == "/usr/share/fonts"
    assert os.environ[key] == "/ambient"
    report = json.loads((output / "runtime-batch.json").read_text())
    assert report["solidcraft_allowed_paths"] == ["/usr/share/fonts"]


@pytest.mark.parametrize("central", [False, True])
def test_explicit_host_path_policy_uses_native_mcp_argv(
    workspace, monkeypatch, central
):
    step, output, case = workspace
    key = "CBPF_SOLIDCRAFT_ALLOWED_PATHS"
    monkeypatch.setenv(key, "/ambient")
    config = step / "runtime.yml"
    roots = ("/usr/share/fonts", "/trusted/font's collection")
    config.write_text(
        config.read_text()
        + "solidcraft_path_policy: host\n"
        + 'solidcraft_allowed_paths: ["/usr/share/fonts", "/trusted/font\'s collection"]\n'
    )
    if central:
        (step / "ci.yml").write_text(
            f'schema: 1\nruntimes:\n  solidcraft:\n    image: "{_IMAGE}"\n'
            '    version: "0.53.0"\n    path_policy: host\n'
            '    allowed_paths: ["/usr/share/fonts", "/trusted/font\'s collection"]\n'
        )
        config.unlink()
    # Exercise the actual host launch script without claiming native geometry.
    executable = step / "solidcraft-cli"
    executable.write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
    executable.chmod(0o755)
    monkeypatch.setenv("PATH", str(step) + os.pathsep + os.environ["PATH"])
    with native_batch(step, output, mode="isolated"):
        assert key not in os.environ
        command = native_command(case)
        shell = command[command.index("sh") :]
        request = ["mcp", "--headless", "--allow-path", str(case)]
        result = subprocess.run(
            [*shell, *request], capture_output=True, text=True, check=True
        )
        assert result.stdout.splitlines() == [
            *request,
            "--allow-path",
            roots[0],
            "--allow-path",
            roots[1],
        ]
        version = subprocess.run(
            [*shell, "--version"], capture_output=True, text=True, check=True
        )
        assert version.stdout.splitlines() == ["--version"]
    assert os.environ[key] == "/ambient"
    report = json.loads((output / "runtime-batch.json").read_text())
    assert report["solidcraft_path_policy"] == "host"
    assert report["solidcraft_allowed_paths"] == list(roots)
    assert report["observed_cli_launches"] == 2
