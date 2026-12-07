"""Exercise exact migration evidence without launching a CAD runtime."""

import json
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from forge_dev_tools.migration_audit import audit_migration, validate_primary_receipt
from forge_dev_tools.native_parallel import junit_identity

SHA = "a" * 40
OTHER = "b" * 40
OLD = "tests/native_legacy/test_probe.py"
NEW = "tests/integration/forge/test_probe.py"
COMMON = "tests/integration/forge/test_other.py::test_other"
HOLD = "tests/integration/retired/test_hold.py::test_hold"
RUNTIME = {"cli_version": "solidcraft-cli 0.54.1"}


def _write(root: Path, name: str, data: dict) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


def _read(root: Path, name: str) -> dict:
    return json.loads((root / name).read_text(encoding="utf-8"))


def _xml(root: Path, name: str, nodes: list[str], status: str = "passed") -> None:
    suite = ET.Element("testsuite")
    for node in nodes:
        owner, member = junit_identity(node).split("::", 1)
        case = ET.SubElement(suite, "testcase", classname=owner, name=member)
        if status != "passed":
            ET.SubElement(case, status)
    ET.ElementTree(suite).write(root / "tests" / name, encoding="utf-8")


@pytest.fixture
def pair(tmp_path: Path) -> tuple[Path, Path]:
    before, after = tmp_path / "before", tmp_path / "after"
    for root, sha, path, branch in (
        (before, SHA, OLD, "dev"),
        (after, OTHER, NEW, "candidate"),
    ):
        node = path + "::test_case[one]"
        identity = junit_identity(node)
        _write(
            root,
            "manifest.json",
            {
                "step": "step0089",
                "source_sha": sha,
                "branch": branch,
                "result": "passed",
                "exploratory": False,
                "native_scope": "primary",
                "gates": dict.fromkeys(
                    ("static", "unit", "integration", "docs", "backend"), "passed"
                ),
                "native_batch": {
                    "observed_cli_launches": 2,
                    "batch_container_starts": 1,
                },
            },
        )
        _write(root, "runtime.json", RUNTIME)
        _write(
            root,
            "tests/verification.json",
            {
                "schema": 1,
                "step": "step0089",
                "source_sha": sha,
                "source_clean": True,
                "exploratory": False,
                "native_scope": "primary",
                "runtime": RUNTIME,
            },
        )
        _write(
            root,
            "tests/model-selection.json",
            {
                "collected": [node, COMMON, HOLD],
                "selected": [node, COMMON],
                "omitted": [HOLD],
                "retired": [HOLD],
            },
        )
        _xml(root, "backend.xml", [node, COMMON])
        for name in (
            "api-active.xml",
            "docs.xml",
            "integration.xml",
            "static.xml",
            "tooling.xml",
            "unit.xml",
        ):
            _xml(root, name, ["tests/test_common.py::test_common"])
        _write(
            root,
            "composition.json",
            {
                "schema": 1,
                "source_sha": sha,
                "exploratory": False,
                "native_scope": "primary",
                "require_all": True,
                "result": "passed",
                "runtimes": {},
                "cases": [
                    {
                        "id": "probe",
                        "evidence": {
                            "solidcraft": {
                                "tests": [identity],
                                "observed_tests": {identity: "passed"},
                                "checks": ["geometry"],
                            }
                        },
                    }
                ],
                "gaps": [],
            },
        )
    return before, after


def test_relocation_preserves_inventory(pair: tuple[Path, Path]) -> None:
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert report["inventory_equal"]
    assert report["runtime_equal"]
    assert report["composition"] == {
        "added": [],
        "removed": [],
        "changed": [],
        "gaps_equal": True,
        "scope_equal": True,
    }
    assert report["session_counts"]["observed_cli_launches"] == [2, 2]
    assert report["advisory_only"]


def test_reports_lost_node_and_changed_outcome(pair: tuple[Path, Path]) -> None:
    _, after = pair
    data = _read(after, "tests/model-selection.json")
    data["collected"].remove(COMMON)
    data["selected"].remove(COMMON)
    _write(after, "tests/model-selection.json", data)
    _xml(after, "backend.xml", data["selected"])
    _xml(after, "tooling.xml", ["tests/test_common.py::test_common"], "skipped")
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert not report["inventory_equal"]
    assert report["selection_deltas"]["selected"]["removed"] == [COMMON]
    assert report["suite_deltas"]["backend.xml"]["removed"] == [junit_identity(COMMON)]
    assert report["suite_deltas"]["tooling.xml"]["changed_outcomes"] == [
        {
            "id": "tests.test_common::test_common",
            "before": "passed",
            "after": "skipped",
        }
    ]


def test_stale_composition_reference_is_not_normalized_in_candidate(
    pair: tuple[Path, Path],
) -> None:
    _, after = pair
    data = _read(after, "composition.json")
    data["cases"][0]["evidence"]["solidcraft"]["tests"] = [
        junit_identity(OLD + "::test_case[one]")
    ]
    _write(after, "composition.json", data)
    report = audit_migration(*pair, SHA, OTHER, {OLD: NEW})
    assert report["inventory_equal"]
    assert report["composition"]["changed"] == ["probe"]


@pytest.mark.parametrize(
    "moves",
    [
        {},
        {OLD: OLD},
        {"tests/unknown.py": NEW},
        {OLD: "tests/../test_probe.py"},
        {OLD: NEW, "tests/other.py": NEW},
    ],
)
def test_reject_invalid_move(pair: tuple[Path, Path], moves: dict[str, str]) -> None:
    with pytest.raises(ValueError):
        audit_migration(*pair, SHA, OTHER, moves)


@pytest.mark.parametrize(
    ("name", "key", "value"),
    [
        ("manifest.json", "source_sha", SHA),
        ("tests/verification.json", "source_clean", False),
        ("manifest.json", "exploratory", True),
        ("composition.json", "source_sha", SHA),
    ],
)
def test_reject_stale_or_partial_evidence(
    pair: tuple[Path, Path], name: str, key: str, value: str | bool
) -> None:
    _, after = pair
    data = _read(after, name)
    data[key] = value
    _write(after, name, data)
    with pytest.raises(ValueError):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


def test_reject_missing_suite(pair: tuple[Path, Path]) -> None:
    _, after = pair
    (after / "tests/unit.xml").unlink()
    with pytest.raises(ValueError, match="Missing required"):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


def test_reject_duplicate_case(pair: tuple[Path, Path]) -> None:
    _, after = pair
    _xml(after, "backend.xml", [COMMON, COMMON])
    with pytest.raises(ValueError, match="Duplicate JUnit"):
        audit_migration(*pair, SHA, OTHER, {OLD: NEW})


CHECKS = {
    "lint": "static",
    "unit": "unit",
    "integration": "integration",
    "docs": "docs",
    "backend": "backend",
    "install": "setup",
}


@pytest.fixture
def receipt(pair, tmp_path):
    _, after = pair
    root = tmp_path / "receipt"
    root.mkdir()
    output = root / "step0089"
    after.rename(output)
    model = {"requested": [], "effective": [], "feedback_only": False}
    selection = _read(output, "tests/model-selection.json")
    _write(
        output,
        "tests/model-selection.json",
        {**selection, **model, "native_scope": "primary"},
    )
    record = "examples/example/session.json"
    _write(output, record, {})
    _write(
        output,
        "runtime-batch.json",
        {
            "mode": "batch",
            "runtimes": {"solidcraft": RUNTIME},
            "cleanup_errors": [],
            "preparation_errors": {},
            "incomplete_sessions": [],
            "sessions": [{"record": record}],
            "observed_cli_launches": 1,
        },
    )
    manifest = _read(output, "manifest.json")
    manifest.update(
        docs_scope="evidence",
        contract_scope="active",
        source_feedback=False,
        aggregate_tooling=True,
        model_collections=model,
        checks={name: {"status": "passed"} for name in CHECKS},
        check_plan={name: {"layer": layer} for name, layer in CHECKS.items()},
        artifacts=sorted(
            p.relative_to(output).as_posix()
            for p in output.rglob("*")
            if p.is_file() and p.name != "manifest.json"
        ),
    )
    _write(output, "manifest.json", manifest)
    _write(
        root,
        "summary.json",
        {
            "source_sha": OTHER,
            "mode": "qualification",
            "scope": "active-step",
            "result": "passed",
            "steps": [manifest],
        },
    )
    return root, output


def test_validate_complete_receipt(receipt):
    root, _ = receipt
    result = validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)
    assert result["checks"] == len(CHECKS)
    assert result["test_counts"]["backend.xml"] == 2
    assert result["composition_cases"] == result["native_sessions"] == 1
    assert result["runtime"] == RUNTIME


@pytest.mark.parametrize(
    ("name", "key", "value"),
    [
        ("summary.json", "scope", "selected"),
        ("summary.json", "mode", "focused"),
        ("manifest.json", "branch", "wrong"),
        ("manifest.json", "source_feedback", True),
        ("manifest.json", "aggregate_tooling", False),
        ("manifest.json", "exploratory", True),
        ("manifest.json", "checks", {"backend": {"status": "passed"}}),
        ("tests/model-selection.json", "requested", ["core"]),
        ("tests/model-selection.json", "native_scope", "extended"),
        ("runtime-batch.json", "cleanup_errors", ["not clean"]),
        ("runtime-batch.json", "observed_cli_launches", 2),
        ("composition.json", "require_all", False),
    ],
)
def test_receipt_rejects_non_equivalent_evidence(receipt, name, key, value):
    root, output = receipt
    owner = root if name == "summary.json" else output
    data = _read(owner, name)
    data[key] = value
    _write(owner, name, data)
    if name == "manifest.json":
        summary = _read(root, "summary.json")
        summary["steps"] = [data]
        _write(root, "summary.json", summary)
    with pytest.raises(ValueError):
        validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)


@pytest.mark.parametrize(
    "failure", ["missing", "extra", "duplicate", "nonpassing", "lost"]
)
def test_receipt_rejects_invalid_file_or_node_inventory(receipt, failure):
    root, output = receipt
    node = NEW + "::test_case[one]"
    if failure == "missing":
        (output / "tests/unit.xml").unlink()
    elif failure == "extra":
        (output / "unexpected.json").write_text("{}")
    elif failure == "duplicate":
        _xml(output, "backend.xml", [node, node])
    elif failure == "nonpassing":
        _xml(output, "unit.xml", [node], "failure")
    else:
        _xml(output, "backend.xml", [node])
    with pytest.raises((ValueError, RuntimeError)):
        validate_primary_receipt(root, "step0089", OTHER, "candidate", CHECKS)


def test_receipt_cannot_replace_a_changed_check_plan(receipt):
    root, _ = receipt
    with pytest.raises(ValueError, match="check plan"):
        validate_primary_receipt(
            root, "step0089", OTHER, "candidate", {**CHECKS, "extra": "static"}
        )
