"""Read-only comparison of exact full-primary evidence for native test moves."""

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from typing import Any

from forge_dev_tools.evidence_archive import MAX_BYTES, extract_evidence
from forge_dev_tools.native_parallel import verify_junit
from forge_dev_tools.qualification_environment import validate_squash_environment

_GATES = {"static", "unit", "integration", "docs", "backend"}
_SELECTION = ("collected", "selected", "omitted", "retired")
_REQUIRED_REPORTS = {
    "api-active.xml",
    "backend.xml",
    "docs.xml",
    "integration.xml",
    "static.xml",
    "tooling.xml",
    "unit.xml",
}


def audit_migration(
    baseline: Path,
    candidate: Path,
    baseline_sha: str,
    candidate_sha: str,
    moves: dict[str, str],
) -> dict[str, Any]:
    """Compare exact inventories and evidence after explicit module relocation."""
    before = _manifest(baseline, baseline_sha)
    after = _manifest(candidate, candidate_sha)
    if before["branch"] not in {"main", "dev"} or before["step"] != after["step"]:
        raise ValueError("Expected permanent baseline and same milestone")
    old_selection = _selection(baseline)
    new_selection = _selection(candidate)
    _validate_moves(moves, old_selection["collected"], new_selection["collected"])

    selection = {
        key: _set_delta(
            {_node(node, moves) for node in old_selection[key]}, new_selection[key]
        )
        for key in _SELECTION
    }
    old_suites = _suites(baseline, moves)
    new_suites = _suites(candidate, {})
    suites: dict[str, dict[str, Any]] = {}
    for name in sorted(old_suites.keys() | new_suites.keys()):
        old, new = old_suites.get(name, {}), new_suites.get(name, {})
        suites[name] = {
            **_set_delta(set(old), set(new)),
            "changed_outcomes": [
                {"id": key, "before": old[key], "after": new[key]}
                for key in sorted(old.keys() & new.keys())
                if old[key] != new[key]
            ],
            "report_present": [name in old_suites, name in new_suites],
        }
    for root, selected in (
        (baseline, old_selection["selected"]),
        (candidate, new_selection["selected"]),
    ):
        verify_junit(ET.parse(root / "tests/backend.xml").getroot(), selected)
    old_composition = _composition(baseline, baseline_sha, moves)
    new_composition = _composition(candidate, candidate_sha, {})
    old_cases, new_cases = old_composition["cases"], new_composition["cases"]
    composition = {
        **_set_delta(set(old_cases), set(new_cases)),
        "changed": sorted(
            key
            for key in old_cases.keys() & new_cases.keys()
            if old_cases[key] != new_cases[key]
        ),
        "gaps_equal": old_composition["gaps"] == new_composition["gaps"],
        "scope_equal": old_composition["scope"] == new_composition["scope"],
    }
    return {
        "schema": 1,
        "advisory_only": True,
        "step": before["step"],
        "baseline_sha": baseline_sha,
        "candidate_sha": candidate_sha,
        "moves": dict(sorted(moves.items())),
        "selection_deltas": selection,
        "suite_deltas": suites,
        "composition": composition,
        "runtime_equal": _read(baseline / "runtime.json")
        == _read(candidate / "runtime.json"),
        "session_counts": {
            key: [before["native_batch"][key], after["native_batch"][key]]
            for key in ("observed_cli_launches", "batch_container_starts")
        },
        "inventory_equal": all(
            not delta["added"] and not delta["removed"] for delta in selection.values()
        )
        and all(
            not delta["added"]
            and not delta["removed"]
            and not delta["changed_outcomes"]
            and all(delta["report_present"])
            for delta in suites.values()
        ),
        "limitations": [
            "The explicit moves describe identity, not equivalent assertions.",
            "Passing inventory does not establish CAD byte or geometry equality.",
            "No CI gate, test selection or acceptance decision is applied.",
        ],
    }


def validate_primary_receipt(
    root: Path,
    step: str,
    source_sha: str,
    branch: str,
    expected_checks: dict[str, str],
    *,
    expected_plan: dict[str, dict[str, Any]] | None = None,
    separate_modules: bool = False,
) -> dict[str, Any]:
    """Validate retained full active-step evidence, without accepting or rerunning it.

    The caller owns service provenance, archive integrity, tested tree and
    environment equivalence. Expected check layers come from the current plan.
    """
    if not re.fullmatch(r"step[0-9]{4}", step):
        raise ValueError("Invalid active step")
    output = root / step
    summary = _read(root / "summary.json")
    manifest = _manifest(output, source_sha)
    if (
        summary.get("source_sha") != source_sha
        or summary.get("mode") != "qualification"
        or summary.get("scope") != "active-step"
        or summary.get("result") != "passed"
        or summary.get("steps") != [manifest]
        or manifest["step"] != step
        or manifest["branch"] != branch
        or manifest.get("docs_scope") != "evidence"
        or manifest.get("contract_scope") != "active"
        or manifest.get("source_feedback") is not False
        or manifest.get("aggregate_tooling") is not (not separate_modules)
        or manifest.get("separate_modules", False) is not separate_modules
    ):
        raise ValueError("Expected exact complete active-step summary")
    checks = manifest["checks"]
    plan = manifest["check_plan"]
    if (
        not expected_checks
        or set(plan) != set(expected_checks)
        or set(checks) != set(expected_checks)
        or {name: item["layer"] for name, item in plan.items()} != expected_checks
        or any(item["status"] != "passed" for item in checks.values())
        or set(expected_checks.values()) != _GATES | {"setup"}
    ):
        raise ValueError("Required check plan or outcome differs")
    if expected_plan is not None and (
        list(plan) != list(expected_plan)
        or list(checks) != list(expected_plan)
        or plan != expected_plan
    ):
        raise ValueError("Ordered check plan or prerequisites differ")
    files = manifest["artifacts"]
    actual = {
        path.relative_to(output).as_posix()
        for path in output.rglob("*")
        if path.is_file()
    }
    if (
        len(files) != len(set(files))
        or actual != set(files) | {"manifest.json"}
        or "manifest.json" in files
        or any(path.is_symlink() for path in root.rglob("*"))
        or {path.name for path in root.iterdir()} != {"summary.json", step}
    ):
        raise ValueError("Retained artifact inventory differs")
    selected = _selection(output)
    model = manifest["model_collections"]
    selection = _read(output / "tests/model-selection.json")
    if (
        model["requested"]
        or model["effective"]
        or model["feedback_only"]
        or selection["requested"]
        or selection["effective"]
        or selection["feedback_only"]
        or selection["native_scope"] != "primary"
        or not selected["selected"]
    ):
        raise ValueError("Expected full native selection")
    suites = _suites(output, {}, require_counts=True, separate_modules=separate_modules)
    if "api_contract" in expected_checks and "docs-contract.xml" not in suites:
        raise ValueError("Missing source documentation contract report")
    if any(
        not cases
        or any(
            status != "passed" and not (name == "tooling.xml" and status == "skipped")
            for status in cases.values()
        )
        for name, cases in suites.items()
    ):
        raise ValueError("Incomplete or nonpassing test outcomes")
    verify_junit(ET.parse(output / "tests/backend.xml").getroot(), selected["selected"])
    composition = _composition(output, source_sha, {})
    if not composition["cases"]:
        raise ValueError("Missing composition evidence")
    runtime = _read(output / "runtime.json")
    batch = _read(output / "runtime-batch.json")
    sessions = batch["sessions"]
    records = [session["record"] for session in sessions]
    if (
        batch["mode"] != "batch"
        or batch["runtimes"] != {"solidcraft": runtime}
        or batch["cleanup_errors"]
        or batch["preparation_errors"]
        or batch["incomplete_sessions"]
        or not records
        or len(records) != len(set(records))
        or len(records) != batch["observed_cli_launches"]
        or any(
            record not in files or not record.startswith("examples/")
            for record in records
        )
    ):
        raise ValueError("Incomplete native lifecycle evidence")
    return {
        "step": step,
        "source_sha": source_sha,
        "checks": len(checks),
        "test_counts": {name: len(cases) for name, cases in suites.items()},
        "composition_cases": len(composition["cases"]),
        "native_sessions": len(records),
        "runtime": runtime,
    }


def validate_adoption_receipt(
    retained: Path,
    archive: bytes,
    step: str,
    *,
    binding: dict[str, Any],
    tested_commit: dict[str, Any],
    accepted_commit: dict[str, Any],
    expected_checks: dict[str, str],
    expected_strategy: str,
    current_environment: dict[str, Any],
    current_runtime: dict[str, Any],
    expected_plan: dict[str, dict[str, Any]] | None = None,
    separate_modules: bool = False,
) -> dict[str, Any]:
    """Validate original evidence against an independently trusted binding.

    The caller owns service authentication, current lane/HEAD freshness,
    ordinary integration intent, current environment capture and a disposable
    empty extraction directory. This does not publish or authorize adoption.
    Original execution records are never rewritten to the accepted SHA.
    """
    if (
        type(binding.get("schema")) is not int
        or binding["schema"] != 1
        or binding.get("base_ref") != "dev"
        or not isinstance(binding.get("head_ref"), str)
        or not binding["head_ref"].startswith("issue/")
        or type(binding.get("run_attempt")) is not int
        or binding["run_attempt"] != 1
        or binding.get("source_sha") != tested_commit.get("sha")
        or binding.get("accepted_sha") != accepted_commit.get("sha")
        or binding.get("tree") != tested_commit.get("tree", {}).get("sha")
        or any(
            type(binding.get(key)) is not int or binding[key] < 1
            for key in ("run_id", "artifact_id", "job_id", "workflow_id", "pr")
        )
        or not 0 < len(archive) <= MAX_BYTES
        or len(archive) != binding.get("size_in_bytes")
        or binding.get("digest") != "sha256:" + hashlib.sha256(archive).hexdigest()
    ):
        raise ValueError("Invalid trusted adoption binding or artifact digest")
    if not retained.is_dir() or any(retained.iterdir()):
        raise ValueError("Adoption extraction directory must be empty")
    source = binding["source_sha"]
    extract_evidence(archive, retained, source)
    output = retained / step
    summary = _read(retained / "summary.json")
    manifest = _read(output / "manifest.json")
    if (
        summary.get("run_strategy") != expected_strategy
        or manifest.get("run_strategy") != expected_strategy
    ):
        raise ValueError("Qualification strategy differs")
    validated = validate_primary_receipt(
        retained,
        step,
        source,
        binding["head_ref"],
        expected_checks,
        expected_plan=expected_plan,
        separate_modules=separate_modules,
    )
    validate_squash_environment(
        _read(output / "qualification-environment.json"),
        current_environment,
        tested_commit=tested_commit,
        accepted_commit=accepted_commit,
        base_sha=binding["base_sha"],
        head_sha=binding["head_sha"],
    )
    if not current_runtime or validated["runtime"] != current_runtime:
        raise ValueError("Current native runtime differs")
    # Keep every original source-bound metadata object at the execution SHA.
    # This includes worker and collection records, not just the manifest.
    for path in retained.rglob("*.json"):
        record = json.loads(path.read_text(encoding="utf-8"))
        if (
            isinstance(record, dict)
            and "source_sha" in record
            and record["source_sha"] != source
        ):
            raise ValueError("Mixed source-bound qualification records")
    return {
        "execution_source_sha": source,
        "accepted_source_sha": binding["accepted_sha"],
        "tree": binding["tree"],
        "run_id": binding["run_id"],
        "artifact_id": binding["artifact_id"],
        "digest": binding["digest"],
        "validated": validated,
    }


def main() -> None:
    """Print an advisory audit; inputs are retained evidence, not live CAD."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--baseline-sha", required=True)
    parser.add_argument("--candidate-sha", required=True)
    parser.add_argument("--move", action="append", required=True)
    args = parser.parse_args()
    pairs = [value.split("=", 1) for value in args.move]
    if any(len(pair) != 2 for pair in pairs):
        parser.error("--move requires OLD=NEW")
    moves = {pair[0]: pair[1] for pair in pairs}
    if len(moves) != len(pairs):
        parser.error("Duplicate source path")
    print(
        json.dumps(
            audit_migration(
                args.baseline,
                args.candidate,
                args.baseline_sha,
                args.candidate_sha,
                moves,
            ),
            indent=2,
        )
    )


def _manifest(root: Path, sha: str) -> dict[str, Any]:
    manifest = _read(root / "manifest.json")
    report = _read(root / "tests/verification.json")
    gates = manifest.get("gates", {})
    if (
        not re.fullmatch(r"[a-f0-9]{40}", sha)
        or not re.fullmatch(r"step[0-9]{4}", str(manifest.get("step")))
        or manifest.get("source_sha") != sha
        or report.get("source_sha") != sha
        or report.get("step") != manifest.get("step")
        or report.get("schema") != 1
        or report.get("source_clean") is not True
        or report.get("runtime") != _read(root / "runtime.json")
        or manifest.get("exploratory") is not False
        or report.get("exploratory") is not False
        or manifest.get("native_scope") != "primary"
        or report.get("native_scope") != "primary"
        or manifest.get("result") != "passed"
        or set(gates) != _GATES
        or any(value != "passed" for value in gates.values())
    ):
        raise ValueError("Expected exact clean full-primary passing evidence")
    return manifest


def _selection(root: Path) -> dict[str, set[str]]:
    data = _read(root / "tests/model-selection.json")
    result = {}
    for key in _SELECTION:
        values = data[key]
        if len(values) != len(set(values)):
            raise ValueError(f"Duplicate selection identity: {key}")
        result[key] = set(values)
    selected, omitted = result["selected"], result["omitted"]
    if (
        selected & omitted
        or selected | omitted != result["collected"]
        or not result["retired"] <= omitted
    ):
        raise ValueError("Invalid native selection partition")
    return result


def _validate_moves(moves: dict[str, str], before: set[str], after: set[str]) -> None:
    old_paths = {node.split("::", 1)[0] for node in before}
    new_paths = {node.split("::", 1)[0] for node in after}
    if not moves or len(set(moves.values())) != len(moves):
        raise ValueError("Expected one-to-one module moves")
    for old, new in moves.items():
        for value in (old, new):
            path = PurePosixPath(value)
            if (
                not value.startswith("tests/")
                or path.suffix != ".py"
                or path.as_posix() != value
                or ".." in path.parts
                or "\\" in value
            ):
                raise ValueError(f"Invalid test module path: {value}")
        if (
            old == new
            or old not in old_paths
            or new not in new_paths
            or old in new_paths
            or new in old_paths
        ):
            raise ValueError(f"Move does not match exact collection: {old} -> {new}")


def _node(node: str, moves: dict[str, str]) -> str:
    path, sep, member = node.partition("::")
    if not sep:
        raise ValueError(f"Invalid pytest node: {node}")
    return moves.get(path, path) + sep + member


def _junit_name(name: str, moves: dict[str, str]) -> str:
    owner, sep, member = name.partition("::")
    if not sep:
        raise ValueError(f"Invalid JUnit identity: {name}")
    for old, new in moves.items():
        old_module = old.removesuffix(".py").replace("/", ".")
        new_module = new.removesuffix(".py").replace("/", ".")
        if owner == old_module or owner.startswith(old_module + "."):
            owner = new_module + owner[len(old_module) :]
            break
    return owner + sep + member


def _suites(
    root: Path,
    moves: dict[str, str],
    *,
    require_counts: bool = False,
    separate_modules: bool = False,
) -> dict[str, dict[str, str]]:
    result = {}
    for report in sorted((root / "tests").glob("*.xml")):
        if report.name == "coverage.xml":
            continue
        cases = {}
        document = ET.parse(report).getroot()
        if require_counts:
            groups = list(document.iter("testsuite"))
            if not groups or sum(
                len(list(group.iter("testcase"))) for group in groups
            ) != len(list(document.iter("testcase"))):
                raise ValueError("Invalid JUnit suite inventory")
            for group in groups:
                nodes = list(group.iter("testcase"))
                totals = {"tests": len(nodes)}
                for attribute, tag in (
                    ("failures", "failure"),
                    ("errors", "error"),
                    ("skipped", "skipped"),
                ):
                    totals[attribute] = sum(
                        node.find(tag) is not None for node in nodes
                    )
                if any(group.get(key) != str(value) for key, value in totals.items()):
                    raise ValueError("JUnit declared totals differ from observed cases")
        for case in document.iter("testcase"):
            name = _junit_name(
                f"{case.attrib['classname']}::{case.attrib['name']}", moves
            )
            if name in cases:
                raise ValueError(f"Duplicate JUnit identity: {name}")
            cases[name] = next(
                (
                    tag
                    for tag in ("error", "failure", "skipped")
                    if case.find(tag) is not None
                ),
                "passed",
            )
        result[report.name] = cases
    required = (
        _REQUIRED_REPORTS - {"tooling.xml"} if separate_modules else _REQUIRED_REPORTS
    )
    if not required <= result.keys():
        raise ValueError("Missing required full-primary JUnit report")
    if separate_modules and "tooling.xml" in result:
        raise ValueError("Unexpected aggregate tooling report in product-only evidence")
    return result


def _composition(root: Path, sha: str, moves: dict[str, str]) -> dict[str, Any]:
    data = _read(root / "composition.json")
    if (
        data.get("schema") != 1
        or data.get("source_sha") != sha
        or data.get("exploratory") is not False
        or data.get("native_scope") != "primary"
        or data.get("require_all") is not True
        or data.get("result") != "passed"
    ):
        raise ValueError("Expected exact complete composition evidence")
    cases = {}
    for case in data["cases"]:
        key = case["id"]
        if key in cases:
            raise ValueError(f"Duplicate composition identity: {key}")
        for evidence in case["evidence"].values():
            if "tests" in evidence:
                evidence["tests"] = [
                    _junit_name(name, moves) for name in evidence["tests"]
                ]
            if "observed_tests" in evidence:
                evidence["observed_tests"] = {
                    _junit_name(name, moves): status
                    for name, status in evidence["observed_tests"].items()
                }
        cases[key] = case
    return {
        "cases": cases,
        "gaps": data["gaps"],
        "scope": {
            key: data.get(key)
            for key in ("schema", "require_all", "native_scope", "result", "runtimes")
        },
    }


def _set_delta(old: set[str], new: set[str]) -> dict[str, list[str]]:
    return {"added": sorted(new - old), "removed": sorted(old - new)}


def _read(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise ValueError(f"Missing evidence: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Invalid evidence document: {path}")
    return data


if __name__ == "__main__":
    main()
