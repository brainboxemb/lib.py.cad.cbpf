import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools.runtime import prepare


IMAGE = "ghcr.io/brainboxemb/cad-solidcraft:v0.3.8"


def test_reuse_is_job_local_and_preserves_step_evidence(tmp_path, monkeypatch):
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
    first = _step(tmp_path, "first", IMAGE, "0.50.0")
    second = _step(tmp_path, "second", IMAGE, "0.50.0")
    third = _step(tmp_path, "third", IMAGE + "-other", "0.51.0")
    for step in (first, second, third):
        prepare(step, step, cache=cache)
    assert pull.call_count == 2
    assert command.call_count == 4
    assert (first / "runtime.json").read_bytes() == (
        second / "runtime.json"
    ).read_bytes()
    assert json.loads((third / "runtime.json").read_text())["image_id"] == "sha256:b"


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


def _step(root: Path, name: str, image: str, version: str) -> Path:
    step = root / name
    step.mkdir()
    (step / "runtime.yml").write_text(
        f"image: {image}\nsolidcraft_version: {version}\n", encoding="utf-8"
    )
    return step
