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


@pytest.mark.parametrize(
    "rejected_path",
    [
        "source.txt",
        ".github/workflows/unknown.yml",
        ".github/workflows/history-unapproved.yml",
    ],
)
def test_frozen_maintenance_preserves_accepted_evidence(checkout, rejected_path):
    origin, seed, repo, previous = checkout
    shutil.rmtree(seed / "step0001")
    shutil.rmtree(seed / "step0002")
    (seed / "step.txt").write_text("step0002\n")
    retired_workflow = seed / ".github/workflows/historical-api-maintenance.yml"
    retired_workflow.parent.mkdir(parents=True)
    retired_workflow.write_text("name: Historical API maintenance\n")
    (seed / "pyproject.toml").touch()
    (seed / "ci.yml").write_text(
        json.dumps(
            {
                "schema": 1,
                "active_step": "step0002",
                "steps": {
                    "step0002": ["static", "unit", "integration", "docs", "backend"]
                },
            }
        )
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "accepted root")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    accepted = _git(repo, "rev-parse", "HEAD")

    def prepare(source):
        _prepare(repo, source)
        summary_path = repo / "build/summary.json"
        summary = json.loads(summary_path.read_text())
        row = summary["steps"][0]
        row["gates"] = dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        )
        row["native_scope"] = "primary"
        summary_path.write_text(json.dumps(summary))
        (repo / "build/step0002/manifest.json").write_text(json.dumps(row))

    prepare(accepted)
    evidence = publish(repo, "dev", accepted)
    snapshot = _git(
        seed,
        "commit-tree",
        f"{accepted}^{{tree}}",
        "-p",
        previous,
        "-p",
        accepted,
        "-m",
        "Archive step0002",
    )
    _git(seed, "tag", "snapshot/step0002", snapshot)
    _git(seed, "push", "origin", "refs/tags/snapshot/step0002")

    assert publish(repo, "dev", accepted) == ""
    (seed / "docs").mkdir()
    (seed / "docs/README.md").write_text("new organization")
    workflows = seed / ".github/workflows"
    workflows.mkdir(parents=True, exist_ok=True)
    retired_workflow.unlink()
    (workflows / "agent-docs.yml").write_text("name: Agent documentation preview\n")
    (workflows / "build-request.yml").write_text("name: Build request\n")
    (workflows / "pr-claim-change.yml").write_text("name: PR claim change\n")
    (workflows / "history.yml").write_text("name: Independent History Update\n")
    (workflows / "history-validation.yml").write_text(
        "name: Independent History Qualification\n"
    )
    _git(seed, "add", ".")
    _git(seed, "commit", "-m", "maintenance")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    maintenance = _git(repo, "rev-parse", "HEAD")
    prepare(maintenance)
    assert publish(repo, "dev", maintenance) == ""
    assert _git(origin, "rev-parse", "build/dev") == evidence
    assert _git(origin, "rev-parse", "snapshot/step0002") == snapshot

    (seed / rejected_path).write_text("unapproved change")
    _git(seed, "add", rejected_path)
    _git(seed, "commit", "-m", "unsafe change")
    _git(seed, "push", "origin", "dev")
    _git(repo, "pull", "--ff-only")
    prepare(_git(repo, "rev-parse", "HEAD"))
    with pytest.raises(ValueError, match="requires a new step") as error:
        publish(repo, "dev", _git(repo, "rev-parse", "HEAD"))
    assert rejected_path in str(error.value)
    assert _git(origin, "rev-parse", "build/dev") == evidence
    assert _git(origin, "rev-parse", "snapshot/step0002") == snapshot


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
