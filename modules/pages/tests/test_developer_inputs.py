"""Check developer evidence identity before the page writer receives data."""

import json

import pytest

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.developer import read_developer_data
from forge_dev_tools.pages.inputs.qualification import LaneInputs
from forge_dev_tools.published_evidence import published_baseline

SOURCE = "a" * 40
BUILD = "b" * 40
ROOT = "current/step0137"
URL = "https://github.com/owner/repo/blob"


def _inputs(evidence: set[str]) -> LaneInputs:
    return LaneInputs(None, BUILD, set(), evidence, [], None, None, {})


def test_absent_bundle_does_not_read_other_evidence(tmp_path) -> None:
    assert read_developer_data(GitSource(tmp_path), URL, _inputs(set())) is None


@pytest.mark.parametrize("field", ["source_sha", "topics", "declared_tests"])
def test_mismatched_developer_bundle_is_rejected(tmp_path, monkeypatch, field) -> None:
    data = {"source_sha": SOURCE, "topics": {}, "tests": {}}
    manifest = {"source_sha": SOURCE, "topics": 0, "declared_tests": 0}
    manifest[field] = "different"
    artifacts = {
        "agent/developer-data.json": data,
        "agent/manifest.json": manifest,
    }
    reader = GitSource(tmp_path)
    monkeypatch.setattr(
        reader, "read", lambda revision, path: json.dumps(artifacts[path])
    )
    with pytest.raises(ValueError, match="Developer bundle identity differs"):
        read_developer_data(reader, URL, _inputs(set(artifacts)))


@pytest.mark.parametrize("matching_index", [True, False])
def test_baseline_index_requires_exact_identity(tmp_path, monkeypatch, matching_index):
    manifest = {
        "step": "step0137",
        "source_sha": SOURCE,
        "branch": "dev",
        "result": "passed",
        "exploratory": False,
        "native_scope": "primary",
        "gates": dict.fromkeys(
            ("static", "unit", "integration", "docs", "backend"), "passed"
        ),
    }
    verification = {
        "schema": 1,
        "step": "step0137",
        "source_sha": SOURCE,
        "source_clean": True,
        "exploratory": False,
        "native_scope": "primary",
        "tests": [],
    }
    artifacts = {
        "agent/developer-data.json": {"source_sha": SOURCE, "topics": {}, "tests": {}},
        "agent/manifest.json": {
            "source_sha": SOURCE,
            "topics": 0,
            "declared_tests": 0,
        },
        f"{ROOT}/manifest.json": manifest,
        f"{ROOT}/tests/verification.json": verification,
    }
    baseline, _ = published_baseline(
        set(artifacts), lambda path: json.dumps(artifacts[path]), SOURCE
    )
    assert baseline["status"] == "available"
    index = dict(baseline)
    if not matching_index:
        index["source_sha"] = "c" * 40
    artifacts["agent/evidence/index.json"] = index
    reader = GitSource(tmp_path)

    def read(revision, path):
        assert revision == BUILD
        return json.dumps(artifacts[path])

    monkeypatch.setattr(reader, "read", read)
    data = read_developer_data(reader, URL, _inputs(set(artifacts)))
    assert data is not None
    observed = data["accepted_baseline"]
    assert observed["manifest_link"] == f"{URL}/{BUILD}/{ROOT}/manifest.json"
    assert (
        observed["verification_link"] == f"{URL}/{BUILD}/{ROOT}/tests/verification.json"
    )
    if matching_index:
        assert observed["index_link"] == f"{URL}/{BUILD}/agent/evidence/index.json"
    else:
        assert "index_link" not in observed
