"""Prove permanent lane qualification selection independently of rendering."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.qualification import QualificationInputs

HEAD = "a" * 40
BUILD = "b" * 40
ACTIVE = "step0137"


@pytest.fixture
def reader(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    source = GitSource(tmp_path)
    manifests = {}
    refs = {
        "refs/remotes/origin/dev": HEAD,
        "refs/remotes/origin/build/dev": BUILD,
    }
    monkeypatch.setattr(source, "revision", refs.get)
    monkeypatch.setattr(source, "active_step", lambda revision: ACTIVE)
    monkeypatch.setattr(
        source, "files", lambda revision: list(manifests) if revision == BUILD else []
    )
    monkeypatch.setattr(
        source, "read", lambda revision, path: json.dumps(manifests[path])
    )
    return QualificationInputs(source), manifests, refs


def test_current_qualification_takes_precedence(reader) -> None:
    inputs, manifests, _ = reader
    current = f"current/{ACTIVE}/manifest.json"
    manifests[current] = {"step": ACTIVE, "result": "passed", "source_sha": HEAD}
    manifests["step0136/manifest.json"] = {"result": "passed"}
    selected = inputs.lane("dev")
    assert selected.head == HEAD
    assert selected.build == BUILD
    assert selected.steps == ["step0136", ACTIVE]
    assert selected.latest == ACTIVE
    assert selected.current_root == f"current/{ACTIVE}"
    assert selected.manifest == manifests[current]


@pytest.mark.parametrize(
    "manifest",
    [
        {"step": ACTIVE, "result": "failed"},
        {"step": "step0136", "result": "passed"},
    ],
)
def test_invalid_current_does_not_fall_back(reader, manifest) -> None:
    inputs, manifests, _ = reader
    manifests[f"current/{ACTIVE}/manifest.json"] = manifest
    manifests["step0136/manifest.json"] = {"result": "passed"}
    with pytest.raises(ValueError, match="Invalid current qualification manifest"):
        inputs.lane("dev")


def test_historical_fallback_selects_latest_passed(reader) -> None:
    inputs, manifests, _ = reader
    manifests[f"{ACTIVE}/manifest.json"] = {"result": "failed"}
    manifests["step0136/manifest.json"] = {"gates": {"unit": "passed"}}
    manifests["step0135/manifest.json"] = {"result": "passed"}
    selected = inputs.lane("dev")
    assert selected.latest == "step0136"
    assert selected.current_root is None
    assert selected.manifest == manifests["step0136/manifest.json"]


def test_absent_evidence_and_source_remain_absent(reader) -> None:
    inputs, _, refs = reader
    refs.clear()
    selected = inputs.lane("dev")
    assert selected.head is None and selected.build is None
    assert selected.steps == []
    assert selected.latest is None and selected.current_root is None
    assert selected.manifest == {}
