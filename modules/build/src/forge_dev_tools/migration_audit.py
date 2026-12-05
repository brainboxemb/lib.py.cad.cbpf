"""Read-only comparison of exact full-primary evidence for native test moves."""

import argparse
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path, PurePosixPath
from typing import Any

from forge_dev_tools.native_parallel import verify_junit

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


def _suites(root: Path, moves: dict[str, str]) -> dict[str, dict[str, str]]:
    result = {}
    for report in sorted((root / "tests").glob("*.xml")):
        if report.name == "coverage.xml":
            continue
        cases = {}
        for case in ET.parse(report).iter("testcase"):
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
    if not _REQUIRED_REPORTS <= result.keys():
        raise ValueError("Missing required full-primary JUnit report")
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
