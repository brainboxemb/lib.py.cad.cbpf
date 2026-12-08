"""Stable ID deltas are distinct from execution evidence and test selection."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.evidence import qualification_document_digest
from forge_dev_tools.verification_delta import compare_verification

SHA = "a" * 40
OTHER = "b" * 40


def test_compare_reports_specific_debt_links_and_clause_changes(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    result = compare_verification(baseline, candidate, SHA)
    assert result["advisory_only"] is True
    assert result["candidate"]["full_primary"] is False
    assert result["new_verifications"] == ["VER-E", "VER-F"]
    assert result["removed_verifications"] == ["VER-D"]
    assert result["changed_verifications"] == ["VER-A"]
    assert result["changed_functional_or_backend_clauses"] == ["SPEC-A"]
    assert result["review_related_verifications"] == ["VER-A"]
    assert result["resolved_baseline_debt"] == ["VER-B"]
    assert result["new_unmapped"] == ["VER-E"]
    assert result["changed_remaining_baseline_debt"] == []
    assert result["mapped_without_passing_cases"] == ["VER-B", "VER-F"]
    assert result["lost_mapping"] == ["VER-C"]
    assert result["removed_test_ids"] == ["TEST-C"]
    assert result["removed_links"] == [
        {"test_id": "TEST-A", "verification_id": "VER-D"},
        {"test_id": "TEST-C", "verification_id": "VER-C"},
    ]
    assert result["added_links"] == [
        {"test_id": "TEST-B", "verification_id": "VER-B"},
        {"test_id": "TEST-F", "verification_id": "VER-F"},
    ]
    assert result["tests_without_passing_cases"] == ["TEST-B", "TEST-F"]
    assert result["nonpassing_cases"] == [
        {"test_id": "TEST-F", "nodeid": "test_F", "status": "omitted"}
    ]


def test_mapped_verification_has_passing_evidence_from_any_link(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    path = candidate / "tests/verification.json"
    data = json.loads(path.read_text())
    data["tests"].extend([_test("B-PASS", ["B"]), _test("A-OMIT", ["A"], "omitted")])
    path.write_text(json.dumps(data))
    result = compare_verification(baseline, candidate, SHA)
    assert result["mapped_without_passing_cases"] == ["VER-F"]
    assert result["tests_without_passing_cases"] == [
        "TEST-A-OMIT",
        "TEST-B",
        "TEST-F",
    ]


def test_changed_remaining_debt_reports_direct_and_linked_changes(
    tmp_path: Path,
) -> None:
    baseline, candidate = _pair(tmp_path)
    for folder in (baseline, candidate):
        path = folder / "docs/specifications.json"
        data = json.loads(path.read_text())
        data["verifications"].extend(
            [
                {
                    "id": "VER-G",
                    "verifies": ["api.box"],
                    "criteria": ["old" if folder == baseline else "new"],
                },
                {
                    "id": "VER-H",
                    "verifies": ["BKS-A"],
                    "criteria": ["same"],
                },
                {
                    "id": "VER-I",
                    "verifies": ["api.box"],
                    "criteria": ["same"],
                    "source": str(folder / "verification.yml"),
                },
            ]
        )
        path.write_text(json.dumps(data))
    result = compare_verification(baseline, candidate, SHA)
    assert result["remaining_baseline_debt"] == ["VER-G", "VER-H", "VER-I"]
    assert result["changed_remaining_baseline_debt"] == ["VER-G", "VER-H"]
    assert "VER-I" not in result["changed_verifications"]


def test_rename_keeps_semantic_test_identity(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    path = candidate / "tests/verification.json"
    data = json.loads(path.read_text())
    data["tests"][0]["source"] = "tests/renamed.py"
    data["tests"][0]["cases"][0]["nodeid"] = "tests/renamed.py::test_new"
    path.write_text(json.dumps(data))
    result = compare_verification(baseline, candidate, SHA)
    assert "TEST-A" not in result["removed_test_ids"]
    assert {"test_id": "TEST-A", "verification_id": "VER-A"} not in result[
        "removed_links"
    ]


def test_observed_case_loss_is_visible_without_losing_test_link(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    for folder in (baseline, candidate):
        path = folder / "tests/verification.json"
        report = json.loads(path.read_text())
        report["tests"][0]["cases"] = [
            {"test_id": "TEST-A", "nodeid": "test_A[1]", "status": "passed"}
        ]
        if folder == baseline:
            report["tests"][0]["cases"].append(
                {"test_id": "TEST-A", "nodeid": "test_A[2]", "status": "passed"}
            )
        path.write_text(json.dumps(report))
    result = compare_verification(baseline, candidate, SHA)
    assert result["observed_case_changes"] == [
        {
            "test_id": "TEST-A",
            "before_passing": 2,
            "after_passing": 1,
            "removed_nodes": ["test_A[2]"],
            "added_nodes": [],
            "changed_status": [],
        }
    ]
    assert "TEST-A" not in result["removed_test_ids"]
    assert "VER-A" not in result["mapped_without_passing_cases"]
    assert result["candidate"]["full_primary"] is False
    assert result["advisory_only"] is True


def test_observed_case_move_and_changed_outcome_are_distinct(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    for folder in (baseline, candidate):
        path = folder / "tests/verification.json"
        report = json.loads(path.read_text())
        cases = report["tests"][0]["cases"]
        cases[0]["nodeid"] = (
            "old.py::test_a" if folder == baseline else "new.py::test_a"
        )
        cases.append(
            {
                "test_id": "TEST-A",
                "nodeid": "test_A[2]",
                "status": "passed" if folder == baseline else "failed",
            }
        )
        path.write_text(json.dumps(report))
    result = compare_verification(baseline, candidate, SHA)
    assert result["observed_case_changes"] == [
        {
            "test_id": "TEST-A",
            "before_passing": 2,
            "after_passing": 1,
            "removed_nodes": ["old.py::test_a"],
            "added_nodes": ["new.py::test_a"],
            "changed_status": [
                {"nodeid": "test_A[2]", "before": "passed", "after": "failed"}
            ],
        }
    ]
    assert "TEST-A" not in result["removed_test_ids"]


def test_owner_only_change_distinct_from_criteria_change(tmp_path: Path) -> None:
    baseline, candidate = _pair(tmp_path)
    for folder in (baseline, candidate):
        path = folder / "docs/specifications.json"
        data = json.loads(path.read_text())
        for record in data["verifications"]:
            if record["id"] in {"VER-A", "VER-B"}:
                record["owner"] = "legacy" if folder == baseline else "frontend"
        path.write_text(json.dumps(data))
    result = compare_verification(baseline, candidate, SHA)
    assert result["ownership_only_verification_changes"] == ["VER-B"]
    assert result["other_verification_changes"] == ["VER-A"]
    assert result["changed_verifications"] == ["VER-A", "VER-B"]
    assert result["observed_case_changes"] == []


@pytest.mark.parametrize("reason", ["wrong-pin", "focused", "nonpermanent", "dirty"])
def test_baseline_requires_pinned_clean_full_permanent_evidence(
    tmp_path: Path, reason: str
) -> None:
    baseline, candidate = _pair(tmp_path)
    path = baseline / "manifest.json"
    data = json.loads(path.read_text())
    sha = SHA
    if reason == "wrong-pin":
        sha = OTHER
    elif reason == "focused":
        data["exploratory"] = True
    elif reason == "nonpermanent":
        data["branch"] = "issue/test"
    else:
        report = baseline / "tests/verification.json"
        value = json.loads(report.read_text())
        value["source_clean"] = False
        report.write_text(json.dumps(value))
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Baseline must|dirty"):
        compare_verification(baseline, candidate, sha)


@pytest.mark.parametrize("reason", ["missing", "stale", "dangling", "duplicate"])
def test_missing_or_invalid_candidate_is_not_zero_debt(
    tmp_path: Path, reason: str
) -> None:
    baseline, candidate = _pair(tmp_path)
    path = candidate / "tests/verification.json"
    data = json.loads(path.read_text())
    if reason == "missing":
        path.unlink()
    else:
        if reason == "stale":
            data["source_sha"] = SHA
        elif reason == "dangling":
            data["tests"][0]["verifies"].append("VER-UNKNOWN")
        else:
            data["tests"].append(data["tests"][0])
        path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="unavailable|Stale|Invalid test|Duplicate"):
        compare_verification(baseline, candidate, SHA)


def test_adopted_baseline_uses_accepted_pin_and_preserves_execution(
    tmp_path: Path,
) -> None:
    baseline, candidate = _pair(tmp_path)
    accepted = _adopt_baseline(baseline)
    result = compare_verification(baseline, candidate, accepted)
    assert result["baseline"] == {
        "step": "step0088",
        "source_sha": accepted,
        "branch": "dev",
        "full_primary": True,
        "execution_source_sha": SHA,
        "execution_branch": "issue/test",
    }
    assert result["removed_test_ids"] == ["TEST-C"]
    assert result["lost_mapping"] == ["VER-C"]
    with pytest.raises(ValueError, match="Baseline must"):
        compare_verification(baseline, candidate, SHA)


@pytest.mark.parametrize("reason", ["missing", "digest", "binding", "dirty"])
def test_adopted_baseline_rejects_incompatible_proof(
    tmp_path: Path, reason: str
) -> None:
    baseline, candidate = _pair(tmp_path)
    accepted = _adopt_baseline(baseline)
    path = baseline / "adoption.json"
    if reason == "missing":
        path.unlink()
    elif reason == "dirty":
        report_path = baseline / "tests/verification.json"
        report = json.loads(report_path.read_text())
        report["source_clean"] = False
        report_path.write_text(json.dumps(report))
    else:
        record = json.loads(path.read_text())
        if reason == "digest":
            record["verification_digest"] = "sha256:" + "0" * 64
        else:
            record["validation"]["accepted_source_sha"] = OTHER
        path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="Baseline must|adoption identity|dirty"):
        compare_verification(baseline, candidate, accepted)


def _pair(root: Path) -> tuple[Path, Path]:
    baseline, candidate = root / "baseline", root / "candidate"
    for folder, sha, full in [(baseline, SHA, True), (candidate, OTHER, False)]:
        header = {"schema": 1, "step": "step0088" if full else "step0089"}
        _write(
            folder,
            "manifest.json",
            {
                **header,
                "source_sha": sha,
                "branch": "dev" if full else "issue/test",
                "result": "passed",
                "exploratory": not full,
                "gates": dict.fromkeys(
                    ["static", "unit", "integration", "docs", "backend"], "passed"
                ),
            },
        )
        _write(
            folder,
            "docs/specifications.json",
            {
                **header,
                "families": [
                    {
                        "specifications": [
                            {"id": "SPEC-A", "statement": "old" if full else "new"}
                        ]
                    }
                ],
                "backends": [{"id": "BKS-A", "realizes": ["SPEC-A"]}],
                "verifications": [
                    {
                        "id": "VER-" + key,
                        "verifies": ["BKS-A" if key == "A" else "api.box"],
                        "criteria": ["edited" if key == "A" and not full else "same"],
                    }
                    for key in ("ABCD" if full else "ABCEF")
                ],
            },
        )
        _write(
            folder,
            "tests/verification.json",
            {
                **header,
                "source_sha": sha,
                "source_clean": True,
                "exploratory": not full,
                "native_scope": "primary",
                "tests": (
                    [_test("A", ["A", "D"]), _test("C", ["C"])]
                    if full
                    else [
                        _test("A", ["A"]),
                        _test("B", ["B"], None),
                        _test("F", ["F"], "omitted"),
                    ]
                ),
            },
        )
    return baseline, candidate


def _adopt_baseline(root: Path) -> str:
    """Build the reader contract with independent execution/acceptance IDs."""
    accepted = "c" * 40
    manifest = json.loads((root / "manifest.json").read_text())
    manifest.update(branch="issue/test", native_scope="primary")
    report = json.loads((root / "tests/verification.json").read_text())
    report["runtime"] = {"cli_version": "test-runtime"}
    _write(root, "manifest.json", manifest)
    _write(root, "tests/verification.json", report)
    digest = "sha256:" + "2" * 64
    _write(
        root,
        "adoption.json",
        {
            "schema": 1,
            "kind": "qualification-adoption",
            "test_executions": 0,
            "validation_run_id": 3,
            "binding_artifact_id": 4,
            "binding_digest": "sha256:" + "3" * 64,
            "manifest_digest": qualification_document_digest(manifest),
            "verification_digest": qualification_document_digest(report),
            "binding": {
                "accepted_sha": accepted,
                "source_sha": SHA,
                "base_ref": "dev",
                "head_ref": "issue/test",
                "base_sha": "d" * 40,
                "head_sha": "e" * 40,
                "tree": "f" * 40,
                "policy_sha": "1" * 40,
                "run_attempt": 1,
                "policy_run_attempt": 1,
                "run_id": 1,
                "artifact_id": 2,
                "policy_run_id": 3,
                "digest": digest,
            },
            "validation": {
                "execution_source_sha": SHA,
                "accepted_source_sha": accepted,
                "tree": "f" * 40,
                "run_id": 1,
                "artifact_id": 2,
                "digest": digest,
                "validated": {
                    "source_sha": SHA,
                    "step": "step0088",
                    "runtime": report["runtime"],
                },
            },
        },
    )
    return accepted


def _test(identifier: str, targets: list[str], status: str | None = "passed") -> dict:
    key = "TEST-" + identifier
    return {
        "id": key,
        "verifies": ["VER-" + target for target in targets],
        "source": "tests/test_case.py",
        "cases": (
            [{"test_id": key, "nodeid": "test_" + identifier, "status": status}]
            if status is not None
            else []
        ),
    }


def _write(root: Path, path: str, data: dict) -> None:
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data), encoding="utf-8")
