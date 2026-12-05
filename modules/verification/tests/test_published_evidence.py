"""Baseline evidence stays separate and links only retained files."""

import json

import pytest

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
