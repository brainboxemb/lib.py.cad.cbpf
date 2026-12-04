"""Exercise evidence publication against a real shallow Git checkout."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools import publish_evidence
from forge_dev_tools.publish_evidence import publish


@pytest.fixture
def checkout(tmp_path):
    origin = tmp_path / "origin.git"
    seed = tmp_path / "seed"
    repo = tmp_path / "source"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "dev", str(seed))
    _git(seed, "config", "user.name", "Test")
    _git(seed, "config", "user.email", "test@example.invalid")
    for name in ("step0001", "step0002"):
        (seed / name).mkdir()
        (seed / name / "pyproject.toml").touch()
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {"step0001": ["static"], "step0002": ["static"]},
            }
        )
    )
    (seed / "source.txt").write_text("source")
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "source")
    _git(seed, "remote", "add", "origin", origin.as_uri())
    _git(seed, "push", "origin", "dev")
    _git(tmp_path, "clone", "--depth=1", "-b", "dev", origin.as_uri(), str(repo))
    return origin, seed, repo, _git(repo, "rev-parse", "HEAD")


def _prepare(repo, source, scope="active-step"):
    names = ["step0002"] if scope == "active-step" else ["step0001", "step0002"]
    rows = []
    for name in names:
        folder = repo / "build" / name
        folder.mkdir(parents=True, exist_ok=True)
        manifest = {
            "step": name,
            "branch": "dev",
            "source_sha": source,
            "exploratory": False,
            "result": "passed",
            "gates": {"static": "passed"},
        }
        rows.append(manifest)
        (folder / "manifest.json").write_text(json.dumps(manifest))
    (repo / "build/summary.json").write_text(
        json.dumps(
            {
                "source_sha": source,
                "mode": "qualification",
                "scope": scope,
                "result": "passed",
                "steps": rows,
            }
        )
    )


def test_publish_preserves_history_and_source_index(checkout):
    origin, _, repo, source = checkout
    _prepare(repo, source, "all-steps")
    (repo / "build/step0001/historical.txt").write_text("history")
    old_file = repo / "build/step0002/obsolete.txt"
    old_file.write_text("obsolete")
    index = (repo / ".git/index").read_bytes()
    first = publish(repo, "dev", source)
    assert _git(origin, "rev-list", "--count", first) == "1"
    assert _git(origin, "ls-tree", "--name-only", first) == "step0001\nstep0002"
    assert publish(repo, "dev", source) == first
    shutil.rmtree(repo / "build/step0001")
    _prepare(repo, source)
    old_file.unlink()
    (repo / "build/step0002/new.txt").write_text("new")
    second = publish(repo, "dev", source)
    assert _git(origin, "rev-parse", f"{second}^") == first
    assert _git(origin, "show", f"{second}:step0001/historical.txt") == "history"
    assert _git(origin, "show", f"{second}:step0002/new.txt") == "new"
    assert "obsolete.txt" not in _git(origin, "ls-tree", "-r", second)
    assert _git(repo, "rev-parse", "HEAD") == source
    assert (repo / ".git/index").read_bytes() == index
    assert publish(repo, "dev", source) == second


def test_publish_rejects_moved_source(checkout):
    origin, seed, repo, source = checkout
    _prepare(repo, source)
    (seed / "source.txt").write_text("changed")
    _git(seed, "commit", "-am", "change")
    _git(seed, "push", "origin", "dev")
    with pytest.raises(RuntimeError, match="source moved"):
        publish(repo, "dev", source)
    assert not _git(origin, "branch", "--list", "build/dev")


def test_publish_rejects_target_race(checkout, monkeypatch):
    origin, _, repo, source = checkout
    _prepare(repo, source)
    first = publish(repo, "dev", source)
    (repo / "build/step0002/new.txt").touch()
    original = publish_evidence._git

    def race(repo, *args, **kwargs):
        if args[0] == "push":
            # Simulate another writer moving the target after freshness check.
            _git(origin, "update-ref", "refs/heads/build/dev", source, first)
        return original(repo, *args, **kwargs)

    monkeypatch.setattr(publish_evidence, "_git", race)
    with pytest.raises(subprocess.CalledProcessError):
        publish(repo, "dev", source)
    assert _git(origin, "rev-parse", "build/dev") == source


@pytest.mark.parametrize("defect", ["failed", "exploratory", "missing", "extra"])
def test_publish_rejects_invalid_evidence(checkout, defect):
    origin, _, repo, source = checkout
    _prepare(repo, source)
    path = repo / "build/summary.json"
    summary = json.loads(path.read_text())
    row = summary["steps"][0]
    if defect == "failed":
        row["gates"]["static"] = "failed"
    elif defect == "exploratory":
        row["exploratory"] = True
    elif defect == "missing":
        row["gates"] = {}
    else:
        (repo / "build/step0001").mkdir()
    path.write_text(json.dumps(summary))
    (repo / "build/step0002/manifest.json").write_text(json.dumps(row))
    with pytest.raises(ValueError):
        publish(repo, "dev", source)
    assert not _git(origin, "branch", "--list", "build/dev")


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
