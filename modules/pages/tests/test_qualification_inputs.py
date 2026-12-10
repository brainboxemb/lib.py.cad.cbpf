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


def test_step_rejects_candidate_source_substitution(reader) -> None:
    inputs, manifests, refs = reader
    original = "c" * 40
    refs[original] = original
    path = f"{ACTIVE}/manifest.json"
    manifests[path] = {"result": "passed", "source_sha": original}
    selected = inputs.step(ACTIVE, HEAD, BUILD, {path}, candidate=True)
    assert selected.status == "passed (stale)"
    assert selected.source is None
    assert selected.files == set()


def test_step_without_manifest_does_not_claim_qualification(
    reader, monkeypatch
) -> None:
    inputs, _, _ = reader
    monkeypatch.setattr(inputs, "step_source", lambda head, step: HEAD)
    selected = inputs.step(ACTIVE, HEAD, BUILD, set())
    assert selected.manifest == {}
    assert selected.status == "unavailable"
    assert selected.source == HEAD


def test_step_with_missing_tested_source_does_not_substitute(
    reader, monkeypatch
) -> None:
    inputs, manifests, _ = reader
    path = f"{ACTIVE}/manifest.json"
    manifests[path] = {"result": "passed", "source_sha": "c" * 40}

    def unexpected(*args):
        pytest.fail("Missing tested source was substituted")

    monkeypatch.setattr(inputs, "step_source", unexpected)
    selected = inputs.step(ACTIVE, HEAD, BUILD, {path})
    assert selected.status == "passed (stale)"
    assert selected.source is None


def test_candidate_without_owner_keeps_evidence_unavailable(reader) -> None:
    inputs, _, refs = reader
    assert inputs.candidate().owner is None
    refs["refs/remotes/origin/build/test"] = BUILD
    selected = inputs.candidate()
    assert selected.build == BUILD
    assert selected.owner is None
    assert selected.steps == ()


def test_waiting_candidate_never_resolves_tested_source(reader, monkeypatch) -> None:
    inputs, manifests, _ = reader
    manifests["owner.json"] = {"status": "waiting", "pr": "7", "base": "dev"}

    def unexpected(*args):
        pytest.fail("Waiting candidate resolved source")

    monkeypatch.setattr(inputs._source, "candidate_revision", unexpected)
    selected = inputs.candidate(BUILD)
    assert selected.status == "waiting"
    assert selected.number == 7
    assert selected.run is None
    assert selected.steps == ()


@pytest.mark.parametrize("stale", [False, True])
def test_published_candidate_resolves_only_exact_merge(
    reader, monkeypatch, stale
) -> None:
    inputs, manifests, _ = reader
    merge = "c" * 40
    manifests["owner.json"] = {
        "status": "published",
        "pr": 7,
        "run_id": "42",
        "base": "dev",
        "base_sha": "d" * 40 if stale else HEAD,
        "merge_sha": merge,
    }
    manifests["step0137/manifest.json"] = {}
    manifests["step0135/manifest.json"] = {}
    manifests["step0136/other.json"] = {}
    calls = []

    def resolve(number, expected):
        calls.append((number, expected))
        return None

    monkeypatch.setattr(inputs._source, "candidate_revision", resolve)
    selected = inputs.candidate(BUILD)
    assert selected.owner == manifests["owner.json"]
    assert selected.status == "published"
    assert selected.number == 7
    assert selected.run == 42
    assert selected.stale is stale
    assert selected.steps == ("step0135", "step0137")
    assert calls == [(7, merge)]
