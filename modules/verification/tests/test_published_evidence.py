"""Baseline evidence stays separate and links only retained files."""

import json

import pytest

from forge_dev_tools.evidence import qualification_document_digest
from forge_dev_tools.published_evidence import published_baseline, write_baseline

STEP = "step0103"
SHA = "a" * 40
OTHER = "b" * 40
MANIFEST = f"{STEP}/manifest.json"
VERIFICATION = f"{STEP}/tests/verification.json"
REPORT = f"{STEP}/tests/backend.xml"


def _evidence():
    return {
        MANIFEST: {
            "step": STEP,
            "source_sha": SHA,
            "branch": "dev",
            "result": "passed",
            "exploratory": False,
            "native_scope": "primary",
            "gates": dict.fromkeys(
                ("static", "unit", "integration", "docs", "backend"), "passed"
            ),
        },
        VERIFICATION: {
            "schema": 1,
            "step": STEP,
            "source_sha": SHA,
            "source_clean": True,
            "exploratory": False,
            "native_scope": "primary",
            "tests": [
                {
                    "id": "TEST-BOX-NATIVE-GEOMETRY",
                    "source": "tests/test_box.py",
                    "function": "test_box",
                    "line": 9,
                    "cases": [
                        {
                            "nodeid": "tests/test_box.py::test_box",
                            "status": "passed",
                            "report": "tests/backend.xml",
                            "artifacts": [
                                {"path": "examples/missing.json", "sha256": "c" * 64},
                                {"path": "../other/trace.json", "sha256": "d" * 64},
                            ],
                        }
                    ],
                }
            ],
        },
        REPORT: {},
    }


def test_historical_baseline_is_separate_and_retained_paths_only(tmp_path):
    data = _evidence()
    index = write_baseline(tmp_path, set(data), lambda p: json.dumps(data[p]), OTHER)
    assert index["relationship"] == "historical-only"
    assert index["source_sha"] == SHA
    assert index["context_source_sha"] == OTHER
    shard = json.loads((tmp_path / index["logical_prefixes"]["box"]).read_text())
    reference = shard["tests"]["TEST-BOX-NATIVE-GEOMETRY"]
    assert reference["record"] == "evidence/tests/test-box-native-geometry.json"
    record = json.loads((tmp_path / reference["record"]).read_text())
    assert record["source_sha"] == SHA
    case = record["test"]["cases"][0]
    assert case["report"] == REPORT
    assert case["artifacts"] == []
    assert shard["source_sha"] == SHA
    exact, _ = published_baseline(set(data), lambda p: json.dumps(data[p]), SHA)
    assert exact["relationship"] == "exact-source"


@pytest.mark.parametrize(
    ("path", "key", "value"),
    [
        (MANIFEST, "exploratory", True),
        (MANIFEST, "gates", {"unit": "passed"}),
        (MANIFEST, "result", "failed"),
        (VERIFICATION, "source_sha", OTHER),
        (VERIFICATION, "source_clean", False),
        (VERIFICATION, "native_scope", "extended"),
    ],
)
def test_incompatible_evidence_is_unavailable(path, key, value):
    data = _evidence()
    data[path][key] = value
    index, observed = published_baseline(set(data), lambda p: json.dumps(data[p]), SHA)
    assert index["status"] == "unavailable"
    assert observed == {}


@pytest.mark.parametrize(
    ("observed", "retained", "native", "linked"),
    [
        ({"cli_version": "0.54.1"}, {"cli_version": "0.54.1"}, True, True),
        ({"cli_version": "0.54.1"}, {"cli_version": "0.54.1"}, False, False),
        ({"cli_version": "0.54.1"}, {"cli_version": "0.53.0"}, True, False),
        ({"cli_version": "0.54.1"}, None, True, False),
        ({}, {}, True, False),
        (None, {"cli_version": "0.54.1"}, True, False),
    ],
)
def test_native_runtime_links_only_matching_retained_record(
    tmp_path, observed, retained, native, linked
):
    data = _evidence()
    runtime = f"{STEP}/runtime.json"
    data[VERIFICATION]["runtime"] = observed
    data[VERIFICATION]["tests"][0]["cases"][0]["native"] = native
    if retained is not None:
        data[runtime] = retained
    index = write_baseline(tmp_path, set(data), lambda p: json.dumps(data[p]), OTHER)
    record = json.loads(
        (tmp_path / "evidence/tests/test-box-native-geometry.json").read_text()
    )
    assert record.get("native_runtime") == (runtime if linked else None)
    assert index.get("native_runtime") == (
        runtime if observed and observed == retained else None
    )
    assert record["source_sha"] == SHA
    assert index["relationship"] == "historical-only"


def test_unreadable_runtime_does_not_invalidate_baseline(tmp_path):
    data = _evidence()
    runtime = f"{STEP}/runtime.json"
    data[VERIFICATION]["runtime"] = {"cli_version": "0.54.1"}
    data[VERIFICATION]["tests"][0]["cases"][0]["native"] = True
    data[runtime] = None
    index = write_baseline(
        tmp_path,
        set(data),
        lambda p: "{" if p == runtime else json.dumps(data[p]),
        OTHER,
    )
    assert index["status"] == "available"
    assert "native_runtime" not in index
    record = json.loads(
        (tmp_path / "evidence/tests/test-box-native-geometry.json").read_text()
    )
    assert "native_runtime" not in record


def test_current_evidence_has_exact_current_paths(tmp_path):
    data = _evidence()
    current = _evidence()
    current[MANIFEST]["source_sha"] = OTHER
    current[VERIFICATION]["source_sha"] = OTHER
    data.update({f"current/{path}": value for path, value in current.items()})
    index = write_baseline(tmp_path, set(data), lambda p: json.dumps(data[p]), OTHER)
    assert index["relationship"] == "exact-source"
    assert index["manifest"] == f"current/{MANIFEST}"
    record = json.loads(
        (tmp_path / "evidence/tests/test-box-native-geometry.json").read_text()
    )
    assert record["test"]["cases"][0]["report"] == f"current/{REPORT}"
    assert data[MANIFEST]["source_sha"] == SHA


def _adopted_evidence():
    data = {f"current/{path}": value for path, value in _evidence().items()}
    manifest = data[f"current/{MANIFEST}"]
    verification = data[f"current/{VERIFICATION}"]
    manifest["branch"] = "issue/7"
    verification["runtime"] = {"cli_version": "0.57.0"}
    binding = {
        "source_sha": SHA,
        "accepted_sha": OTHER,
        "base_sha": "c" * 40,
        "head_sha": "d" * 40,
        "tree": "e" * 40,
        "policy_sha": "f" * 40,
        "base_ref": "dev",
        "head_ref": "issue/7",
        "run_id": 100,
        "artifact_id": 500,
        "policy_run_id": 300,
        "run_attempt": 1,
        "policy_run_attempt": 1,
        "digest": "sha256:" + "1" * 64,
    }
    path = f"current/{STEP}/adoption.json"
    data[path] = {
        "schema": 1,
        "kind": "qualification-adoption",
        "test_executions": 0,
        "validation_run_id": 400,
        "binding_artifact_id": 600,
        "binding_digest": "sha256:" + "2" * 64,
        "binding": binding,
        "validation": {
            "execution_source_sha": SHA,
            "accepted_source_sha": OTHER,
            "tree": binding["tree"],
            "run_id": 100,
            "artifact_id": 500,
            "digest": binding["digest"],
            "validated": {
                "source_sha": SHA,
                "step": STEP,
                "runtime": verification["runtime"],
            },
        },
        "manifest_digest": qualification_document_digest(manifest),
        "verification_digest": qualification_document_digest(verification),
    }
    return data, path


def test_adopted_current_evidence_keeps_execution_source_distinct(tmp_path):
    data, path = _adopted_evidence()
    index = write_baseline(tmp_path, set(data), lambda p: json.dumps(data[p]), OTHER)
    assert index["relationship"] == "adopted-source"
    assert index["source_sha"] == OTHER
    assert index["execution_source_sha"] == SHA
    assert index["adoption"] == path
    record = json.loads(
        (tmp_path / "evidence/tests/test-box-native-geometry.json").read_text()
    )
    assert record["source_sha"] == OTHER
    assert record["execution_source_sha"] == SHA
    assert record["relationship"] == "adopted-source"
    assert data[f"current/{MANIFEST}"]["source_sha"] == SHA
    stale, _ = published_baseline(set(data), lambda p: json.dumps(data[p]), SHA)
    assert stale["relationship"] == "historical-only"


@pytest.mark.parametrize(
    "defect", ["missing", "target", "manifest", "report", "proof", "historical"]
)
def test_adopted_baseline_refuses_invalid_identity(defect):
    data, path = _adopted_evidence()
    if defect == "missing":
        del data[path]
    elif defect == "target":
        data[path]["binding"]["accepted_sha"] = SHA
    elif defect == "manifest":
        data[f"current/{MANIFEST}"]["source_sha"] = OTHER
    elif defect == "report":
        data[f"current/{VERIFICATION}"]["source_clean"] = False
    elif defect == "proof":
        data[path]["validation"]["artifact_id"] = 501
    else:
        data = {key.removeprefix("current/"): value for key, value in data.items()}
    index, observed = published_baseline(
        set(data), lambda p: json.dumps(data[p]), OTHER
    )
    assert index["status"] == "unavailable"
    assert observed == {}
