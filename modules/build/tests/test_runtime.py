import json
import subprocess
from pathlib import Path
from unittest.mock import Mock, call

import pytest

from forge_dev_tools.runtime import prepare

IMAGE = "ghcr.io/brainboxemb/cad-solidcraft:v0.3.8"


@pytest.mark.parametrize("central", [False, True])
def test_reuse_is_job_local_and_preserves_step_evidence(tmp_path, monkeypatch, central):
    pull = Mock()
    command = Mock(
        side_effect=[
            json.dumps([{"Id": "sha256:a", "RepoDigests": ["image@sha256:a"]}]),
            "solidcraft-cli 0.50.0\n",
            json.dumps([{"Id": "sha256:b", "RepoDigests": ["image@sha256:b"]}]),
            "solidcraft-cli 0.51.0\n",
        ]
    )
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.run", pull)
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.check_output", command)
    cache = tmp_path / "cache"
    cache.mkdir()
    first = _step(tmp_path, "first", IMAGE, "0.50.0", central=central)
    second = _step(tmp_path, "second", IMAGE, "0.50.0", central=central)
    third = _step(tmp_path, "third", IMAGE + "-other", "0.51.0", central=central)
    for step in (first, second, third):
        prepare(step, step, cache=cache)
    assert pull.call_count == 2
    assert command.call_count == 4
    assert (first / "runtime.json").read_bytes() == (
        second / "runtime.json"
    ).read_bytes()
    assert json.loads((third / "runtime.json").read_text())["image_id"] == "sha256:b"


def test_preparation_times_only_executed_commands(tmp_path, monkeypatch, capsys):
    """Cold preparation logs three durations; cache reuse logs none."""
    pull = Mock()
    command = Mock(
        side_effect=[
            json.dumps([{"Id": "sha256:a", "RepoDigests": ["image@sha256:a"]}]),
            "solidcraft-cli 0.50.0\n",
        ]
    )
    clock = Mock(side_effect=[10.0, 16.25, 16.25, 16.5, 16.5, 18.0])
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.run", pull)
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.check_output", command)
    monkeypatch.setattr("forge_dev_tools.runtime.monotonic", clock)
    cache = tmp_path / "cache"
    cache.mkdir()
    first = _step(tmp_path, "first", IMAGE, "0.50.0")
    second = _step(tmp_path, "second", IMAGE, "0.50.0")

    prepare(first, first, cache=cache)
    assert capsys.readouterr().out.splitlines() == [
        "Docker image pull: 6.250 s",
        "Docker image inspection: 0.250 s",
        "SolidCraft CLI version probe: 1.500 s",
        "solidcraft-cli 0.50.0",
    ]
    prepare(second, second, cache=cache)
    assert capsys.readouterr().out.splitlines() == [
        f"Reusing prepared runtime {IMAGE}",
        "solidcraft-cli 0.50.0",
    ]
    pull.assert_called_once_with(["docker", "pull", IMAGE], check=True)
    assert command.call_args_list == [
        call(["docker", "image", "inspect", IMAGE], text=True),
        call(
            [
                "docker",
                "run",
                "--rm",
                "--network",
                "none",
                "sha256:a",
                "solidcraft-cli",
                "--version",
            ],
            text=True,
        ),
    ]
    expected = {
        "image": IMAGE,
        "image_id": "sha256:a",
        "repo_digests": ["image@sha256:a"],
        "cli_version": "solidcraft-cli 0.50.0",
    }
    evidence = (json.dumps(expected, indent=2) + "\n").encode()
    assert (first / "runtime.json").read_bytes() == evidence
    assert (second / "runtime.json").read_bytes() == evidence
    assert next(cache.iterdir()).read_bytes() == evidence
    assert clock.call_count == 6


def test_failed_pull_does_not_log_success_or_write_evidence(
    tmp_path, monkeypatch, capsys
):
    pull = Mock(side_effect=subprocess.CalledProcessError(1, ["docker", "pull"]))
    command = Mock()
    clock = Mock(return_value=10.0)
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.run", pull)
    monkeypatch.setattr("forge_dev_tools.runtime.subprocess.check_output", command)
    monkeypatch.setattr("forge_dev_tools.runtime.monotonic", clock)
    cache = tmp_path / "cache"
    cache.mkdir()
    step = _step(tmp_path, "failed", IMAGE, "0.50.0")
    with pytest.raises(subprocess.CalledProcessError):
        prepare(step, step, cache=cache)
    assert capsys.readouterr().out == ""
    command.assert_not_called()
    assert not list(cache.iterdir())
    assert not (step / "runtime.json").exists()


def test_reused_runtime_still_checks_step_version(tmp_path, monkeypatch):
    inspect = Mock(
        return_value={
            "image": IMAGE,
            "image_id": "sha256:a",
            "repo_digests": [],
            "cli_version": "solidcraft-cli 0.50.0",
        }
    )
    monkeypatch.setattr("forge_dev_tools.runtime._inspect", inspect)
    cache = tmp_path / "cache"
    cache.mkdir()
    first = _step(tmp_path, "first", IMAGE, "0.50.0")
    wrong = _step(tmp_path, "wrong", IMAGE, "0.51.0")
    prepare(first, first, cache=cache)
    with pytest.raises(RuntimeError, match="Expected SolidCraft 0.51.0"):
        prepare(wrong, wrong, cache=cache)
    assert inspect.call_count == 1
    assert not (wrong / "runtime.json").exists()


def test_failed_version_does_not_populate_cache(tmp_path, monkeypatch):
    inspect = Mock(
        return_value={
            "image": IMAGE,
            "image_id": "sha256:a",
            "repo_digests": [],
            "cli_version": "solidcraft-cli 0.50.0",
        }
    )
    monkeypatch.setattr("forge_dev_tools.runtime._inspect", inspect)
    cache = tmp_path / "cache"
    cache.mkdir()
    wrong = _step(tmp_path, "wrong", IMAGE, "0.51.0")
    with pytest.raises(RuntimeError):
        prepare(wrong, wrong, cache=cache)
    assert not list(cache.iterdir())
    assert not (wrong / "runtime.json").exists()


@pytest.mark.parametrize("cached", [False, True])
def test_digest_mismatch_rejected_before_runtime_evidence(
    tmp_path, monkeypatch, cached
):
    expected = IMAGE.rsplit(":", 1)[0] + "@sha256:" + "a" * 64
    other = IMAGE.rsplit(":", 1)[0] + "@sha256:" + "b" * 64
    evidence = {
        "image": IMAGE,
        "image_id": "sha256:" + "c" * 64,
        "repo_digests": [other],
        "cli_version": "solidcraft-cli 0.50.0",
    }
    inspect = Mock(return_value=evidence)
    monkeypatch.setattr("forge_dev_tools.runtime._inspect", inspect)
    cache = tmp_path / "cache"
    cache.mkdir()
    if cached:
        previous = _step(tmp_path, "previous", IMAGE, "0.50.0", central=True)
        prepare(previous, previous, cache=cache)
    step = _step(tmp_path, "current", IMAGE, "0.50.0", central=True)
    config = step / "ci.yml"
    config.write_text(
        f"schema: 1\nruntimes:\n  solidcraft:\n    image: {IMAGE}\n"
        f'    version: "0.50.0"\n    digest: {expected}\n'
    )
    with pytest.raises(RuntimeError, match="digest differs"):
        prepare(step, step, cache=cache)
    assert not (step / "runtime.json").exists()
    assert inspect.call_count == 1
    assert len(list(cache.iterdir())) == int(cached)
    config.write_text(config.read_text().replace(expected, other))
    prepare(step, step, cache=cache)
    assert json.loads((step / "runtime.json").read_text()) == evidence
    assert inspect.call_count == (1 if cached else 2)


def _step(
    root: Path, name: str, image: str, version: str, *, central: bool = False
) -> Path:
    step = root / name
    step.mkdir()
    if central:
        (step / "ci.yml").write_text(
            f'schema: 1\nruntimes:\n  solidcraft: {{image: "{image}", '
            f'version: "{version}"}}\n',
            encoding="utf-8",
        )
    else:
        (step / "runtime.yml").write_text(
            f"image: {image}\nsolidcraft_version: {version}\n", encoding="utf-8"
        )
    return step
