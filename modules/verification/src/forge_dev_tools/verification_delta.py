"""Advisory comparison of explicit verification links against a pinned baseline."""

import argparse
import json
import re
from pathlib import Path
from typing import Any

from forge_dev_tools.evidence import adopted_qualification

_GATES = {"static", "unit", "integration", "docs", "backend"}


def compare_verification(
    baseline: Path, candidate: Path, baseline_sha: str
) -> dict[str, Any]:
    """Report semantic debt and link changes; do not make a CI decision."""
    before = _load(baseline)
    after = _load(candidate)
    if (
        before["source_sha"] != baseline_sha
        or before["branch"] not in {"main", "dev"}
        or not before["full_primary"]
    ):
        raise ValueError("Baseline must be pinned clean passing permanent evidence")
    old, new = before["verifications"], after["verifications"]
    old_tests, new_tests = before["tests"], after["tests"]
    old_links, new_links = _links(old_tests), _links(new_tests)
    old_debt = set(old) - {target for _, target in old_links}
    new_debt = set(new) - {target for _, target in new_links}
    shared = old.keys() & new.keys()
    old_clauses, new_clauses = before["clauses"], after["clauses"]
    changed_clauses = {
        key
        for key in old_clauses.keys() | new_clauses.keys()
        if old_clauses.get(key) != new_clauses.get(key)
    }
    # An edited functional clause also affects a backend realization that
    # references it; this is a review hint, not an inferred proof.
    affected = changed_clauses | {
        key
        for key, record in new_clauses.items()
        if changed_clauses.intersection(record.get("realizes", []))
    }
    changed_verifications = {key for key in shared if old[key] != new[key]}
    ownership_only = {
        key
        for key in changed_verifications
        if {k: v for k, v in old[key].items() if k != "owner"}
        == {k: v for k, v in new[key].items() if k != "owner"}
    }
    related_changes = {
        key for key, record in new.items() if affected.intersection(record["verifies"])
    }
    passing_targets = {
        target
        for test in new_tests.values()
        if any(case["status"] == "passed" for case in test["cases"])
        for target in test["verifies"]
    }
    return {
        "schema": 1,
        "advisory_only": True,
        "baseline": _summary(before),
        "candidate": _summary(after),
        "candidate_older_step": after["step"] < before["step"],
        "new_verifications": sorted(new.keys() - old.keys()),
        "removed_verifications": sorted(old.keys() - new.keys()),
        "changed_verifications": sorted(changed_verifications),
        "ownership_only_verification_changes": sorted(ownership_only),
        "other_verification_changes": sorted(changed_verifications - ownership_only),
        "observed_case_changes": _case_changes(old_tests, new_tests),
        "changed_functional_or_backend_clauses": sorted(changed_clauses),
        "review_related_verifications": sorted(related_changes),
        "remaining_baseline_debt": sorted(old_debt & new_debt),
        "changed_remaining_baseline_debt": sorted(
            old_debt & new_debt & (changed_verifications | related_changes)
        ),
        "mapped_without_passing_cases": sorted((set(new) - new_debt) - passing_targets),
        "new_unmapped": sorted(new_debt - old.keys()),
        "lost_mapping": sorted((shared - old_debt) & new_debt),
        "resolved_baseline_debt": sorted((old_debt & new.keys()) - new_debt),
        "removed_test_ids": sorted(old_tests.keys() - new_tests.keys()),
        "removed_links": _rows(old_links - new_links),
        "added_links": _rows(new_links - old_links),
        "tests_without_passing_cases": sorted(
            key
            for key, test in new_tests.items()
            if not any(case["status"] == "passed" for case in test["cases"])
        ),
        "nonpassing_cases": [
            {"test_id": key, "nodeid": case["nodeid"], "status": case["status"]}
            for key, test in sorted(new_tests.items())
            for case in test["cases"]
            if case["status"] != "passed"
        ],
        "limitations": [
            "The caller selects the retained accepted baseline; no publication is inferred.",
            "A declared link or passing case does not prove assertion adequacy.",
            "Missing passing cases in focused evidence are diagnostic only.",
            "Observed node changes are review hints, not lost TEST identities.",
            "Equal case outcomes do not prove unchanged assertions or inputs.",
            "API content, dependency closure and unmapped legacy tests are not compared.",
            "No gate, exception policy or test selection is applied.",
        ],
    }


def main() -> None:
    """Compare two retained step evidence directories without executing tests."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--baseline-sha", required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    args = parser.parse_args()
    print(
        json.dumps(
            compare_verification(args.baseline, args.candidate, args.baseline_sha),
            indent=2,
        )
    )


def _load(root: Path) -> dict[str, Any]:
    manifest = _read(root / "manifest.json")
    specs = _read(root / "docs/specifications.json")
    report = _read(root / "tests/verification.json")
    step, source = manifest.get("step"), manifest.get("source_sha")
    if (
        not isinstance(step, str)
        or not re.fullmatch(r"step[0-9]{4}", step)
        or not isinstance(source, str)
        or not re.fullmatch(r"[a-f0-9]{40}", source)
        or any(
            item.get("schema") != 1 or item.get("step") != step
            for item in (specs, report)
        )
        or report.get("source_sha") != source
        or report.get("source_clean") is not True
    ):
        raise ValueError("Stale, incompatible or dirty verification evidence")
    verifications = _index(specs["verifications"], "VER")
    tests = _index(report["tests"], "TEST", keep_source=True)
    clauses = {
        **_index(
            [
                clause
                for family in specs["families"]
                for clause in family["specifications"]
            ],
            "SPEC",
        ),
        **_index(specs["backends"], "BKS"),
    }
    for identifier, record in clauses.items():
        for target in record.get("realizes", []):
            if target not in clauses or not target.startswith("SPEC-"):
                raise ValueError(f"Unknown functional target: {identifier} -> {target}")
    for identifier, record in verifications.items():
        for target in record["verifies"]:
            if target.startswith(("SPEC-", "BKS-")) and target not in clauses:
                raise ValueError(f"Unknown clause target: {identifier} -> {target}")
    observed_nodes: set[str] = set()
    for identifier, test in tests.items():
        targets = test.get("verifies")
        if (
            not isinstance(targets, list)
            or not targets
            or len(targets) != len(set(targets))
            or set(targets) - verifications.keys()
            or not isinstance(test.get("cases"), list)
        ):
            raise ValueError(f"Invalid test links or cases: {identifier}")
        for case in test["cases"]:
            nodeid = case.get("nodeid")
            if (
                not isinstance(nodeid, str)
                or nodeid in observed_nodes
                or case.get("test_id") != identifier
                or not isinstance(case.get("status"), str)
            ):
                raise ValueError(f"Invalid or duplicate case: {identifier}")
            observed_nodes.add(nodeid)
    gates = manifest.get("gates", {})
    identity: dict[str, Any] = {"source_sha": source, "branch": manifest.get("branch")}
    adoption = root / "adoption.json"
    if adoption.exists():
        identity = adopted_qualification(manifest, report, _read(adoption))
    return {
        "step": step,
        **identity,
        "full_primary": (
            manifest.get("result") == "passed"
            and manifest.get("exploratory") is False
            and report.get("exploratory") is False
            and report.get("native_scope") == "primary"
            and set(gates) == _GATES
            and all(value == "passed" for value in gates.values())
        ),
        "verifications": verifications,
        "tests": tests,
        "clauses": clauses,
    }


def _index(
    records: list[dict[str, Any]], prefix: str, *, keep_source: bool = False
) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for record in records:
        identifier = record.get("id")
        if (
            not isinstance(identifier, str)
            or not re.fullmatch(rf"{prefix}-[A-Z0-9]+(?:-[A-Z0-9]+)*", identifier)
            or identifier in result
        ):
            raise ValueError(f"Duplicate or invalid {prefix} identity: {identifier}")
        result[identifier] = {
            key: value
            for key, value in record.items()
            if keep_source or key != "source"
        }
    return result


def _case_changes(
    before: dict[str, dict[str, Any]], after: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    """Compare exact observed nodes within each retained logical TEST."""
    changes = []
    for identifier in sorted(before.keys() & after.keys()):
        old = {case["nodeid"]: case["status"] for case in before[identifier]["cases"]}
        new = {case["nodeid"]: case["status"] for case in after[identifier]["cases"]}
        if old == new:
            continue
        changes.append(
            {
                "test_id": identifier,
                "before_passing": sum(status == "passed" for status in old.values()),
                "after_passing": sum(status == "passed" for status in new.values()),
                "removed_nodes": sorted(old.keys() - new.keys()),
                "added_nodes": sorted(new.keys() - old.keys()),
                "changed_status": [
                    {"nodeid": node, "before": old[node], "after": new[node]}
                    for node in sorted(old.keys() & new.keys())
                    if old[node] != new[node]
                ],
            }
        )
    return changes


def _links(tests: dict[str, dict[str, Any]]) -> set[tuple[str, str]]:
    return {
        (identifier, target)
        for identifier, test in tests.items()
        for target in test["verifies"]
    }


def _rows(links: set[tuple[str, str]]) -> list[dict[str, str]]:
    return [
        {"test_id": test, "verification_id": target} for test, target in sorted(links)
    ]


def _summary(data: dict[str, Any]) -> dict[str, Any]:
    keys = ("step", "source_sha", "branch", "full_primary")
    provenance = ("execution_source_sha", "execution_branch")
    return {key: data[key] for key in (*keys, *provenance) if key in data}


def _read(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ValueError(f"Revision-bound evidence unavailable: {path}")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Invalid evidence document: {path}")
    return value


if __name__ == "__main__":
    main()
