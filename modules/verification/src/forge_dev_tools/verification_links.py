"""Stable verification declarations and revision-bound pytest/JUnit evidence."""

import ast
import json
import re
import xml.etree.ElementTree as ET
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from forge_dev_tools.junit_identity import junit_identity
from forge_dev_tools.layout import runtime_config, runtime_digest_matches, step_name
from forge_dev_tools.verification_artifacts import retained_case_artifacts


def marker_links(
    args: tuple[Any, ...], kwargs: Mapping[str, Any]
) -> tuple[str, list[str]]:
    """Validate the one explicit logical identity and its verification targets."""
    identifier = kwargs.get("id")
    if (
        set(kwargs) != {"id"}
        or not isinstance(identifier, str)
        or not re.fullmatch(r"TEST-[A-Z0-9]+(?:-[A-Z0-9]+)*", identifier)
        or not args
        or not all(
            isinstance(ref, str) and re.fullmatch(r"VER-[A-Z0-9]+(?:-[A-Z0-9]+)*", ref)
            for ref in args
        )
        or len(set(args)) != len(args)
    ):
        raise ValueError("Invalid verifies marker: expected VER IDs and one TEST ID")
    return identifier, list(args)


def declarations(step: Path, verification_ids: set[str]) -> list[dict[str, Any]]:
    """Index literal module-level declarations without importing test modules."""
    rows: list[dict[str, Any]] = []
    identifiers: set[str] = set()
    for path in sorted((step / "tests").rglob("test_*.py")):
        tree = ast.parse(path.read_bytes(), filename=str(path))
        functions = {
            node
            for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        }
        for node in ast.walk(tree):
            if not isinstance(
                node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
            ):
                continue
            marks = [
                decorator
                for decorator in node.decorator_list
                if ast.unparse(
                    decorator.func if isinstance(decorator, ast.Call) else decorator
                )
                == "pytest.mark.verifies"
            ]
            if not marks:
                continue
            if (
                node not in functions
                or len(marks) != 1
                or not isinstance(marks[0], ast.Call)
            ):
                raise ValueError(f"Expected one module-level verifies marker: {path}")
            mark = marks[0]
            try:
                args = tuple(ast.literal_eval(arg) for arg in mark.args)
                kwargs = {
                    kw.arg: ast.literal_eval(kw.value)
                    for kw in mark.keywords
                    if kw.arg is not None
                }
                if len(kwargs) != len(mark.keywords):
                    raise ValueError("Invalid marker keywords")
                identifier, refs = marker_links(args, kwargs)
            except (ValueError, TypeError) as error:
                raise ValueError(
                    f"Invalid verifies marker: {path}:{node.lineno}"
                ) from error
            if identifier in identifiers:
                raise ValueError(f"Duplicate logical test ID: {identifier}")
            if missing := set(refs) - verification_ids:
                raise ValueError(f"Unknown verification targets: {sorted(missing)}")
            identifiers.add(identifier)
            rows.append(
                {
                    "id": identifier,
                    "verifies": refs,
                    "source": path.relative_to(step).as_posix(),
                    "function": node.name,
                    "line": node.lineno,
                }
            )
    return rows


def collect_results(
    step: Path,
    output: Path,
    tests: list[dict[str, Any]],
    *,
    source_sha: str,
    exploratory: bool,
    source_clean: bool,
    native_scope: str,
) -> dict[str, Any]:
    """Join observed exact collection and JUnit; never infer a pass from a marker."""
    indexed = {f"{row['source']}::{row['function']}": row for row in tests}
    if len(indexed) != len(tests) or len({row["id"] for row in tests}) != len(tests):
        raise ValueError("Ambiguous logical test declaration")
    cases: dict[str, dict[str, Any]] = {}
    diagnostics: dict[str, dict[str, Any]] = {}
    identities: set[tuple[str, str]] = set()
    runtime = _runtime(step, output)
    scope = step_name(step)
    sidecars = sorted((output / "tests").glob("*.verification-collection.json"))
    workers = sorted(
        (output / "native-workers").glob(
            "worker-*/tests/*.verification-collection.json"
        )
    )
    if workers and any(path.name.startswith("backend.") for path in sidecars):
        raise ValueError("Duplicate serial and parallel verification evidence")
    for path in sidecars + workers:
        data = json.loads(path.read_text(encoding="utf-8"))
        if (
            data.get("schema") != 1
            or data.get("source_sha") != source_sha
            or data.get("step") != scope
        ):
            raise ValueError(f"Stale verification collection: {path}")
        report = path.with_name(
            path.name.replace(".verification-collection.json", ".xml")
        )
        native = report.name == "backend.xml"
        artifacts = (
            retained_case_artifacts(
                report,
                output,
                source_sha=source_sha,
                step=scope,
                native_scope=native_scope,
            )
            if native
            else {}
        )
        nodes = {item["nodeid"] for item in data["nodes"]} | artifacts.keys()
        wanted = {junit_identity(node) for node in nodes}
        if len(wanted) != len(nodes):
            raise ValueError("Ambiguous native artifact or collection identity")
        outcomes = _junit_results(report, wanted)
        if native and data.get("native_scope") != native_scope:
            raise ValueError("Verification native scope mismatch")
        if native and path in workers:
            worker_runtime = path.parent.parent / "runtime.json"
            if (
                not worker_runtime.is_file()
                or json.loads(worker_runtime.read_text(encoding="utf-8")) != runtime
            ):
                raise ValueError("Verification worker runtime mismatch")
        for item in data["nodes"]:
            node = item["nodeid"]
            function = node.partition("[")[0]
            row = indexed.get(function)
            if (
                row is None
                or item["id"] != row["id"]
                or item["verifies"] != row["verifies"]
            ):
                raise ValueError(f"Collected marker differs from declaration: {node}")
            identity = junit_identity(node)
            key = (report.name, identity)
            if node in cases or key in identities:
                raise ValueError(f"Duplicate or ambiguous collected case: {node}")
            identities.add(key)
            status = outcomes.get(identity, "not_run")
            if status == "passed" and native and runtime is None:
                status = "runtime_unverified"
            cases[node] = {
                "nodeid": node,
                "test_id": row["id"],
                "status": status,
                "report": report.relative_to(output).as_posix(),
                "native": native,
            }
            if node in artifacts and identity in outcomes:
                cases[node]["artifacts"] = artifacts[node]
        for node, links in artifacts.items():
            if node.partition("[")[0] in indexed:
                continue
            identity = junit_identity(node)
            if identity not in outcomes:
                continue
            if node in diagnostics:
                raise ValueError(f"Duplicate diagnostic case: {node}")
            status = outcomes[identity]
            if status == "passed" and runtime is None:
                status = "runtime_unverified"
            diagnostics[node] = {
                "nodeid": node,
                "status": status,
                "report": report.relative_to(output).as_posix(),
                "native": True,
                "artifacts": links,
            }

    selection = output / "tests/model-selection.json"
    if selection.is_file():
        plan = json.loads(selection.read_text(encoding="utf-8"))
        if plan.get("native_scope") not in {None, native_scope}:
            raise ValueError("Verification selection scope mismatch")
        native_report = output / "tests/backend.xml"
        selected_marked = {
            node
            for node in plan.get("selected", [])
            if node.partition("[")[0] in indexed
        }
        if native_report.is_file() and selected_marked - cases.keys():
            raise ValueError(
                "Selected native verification cases lack collection evidence"
            )
        for node in plan.get("omitted", []):
            row = indexed.get(node.partition("[")[0])
            if row is not None and node not in cases:
                cases[node] = {
                    "nodeid": node,
                    "test_id": row["id"],
                    "status": "omitted",
                    "native": True,
                }
    return {
        "schema": 1,
        "step": scope,
        "source_sha": source_sha,
        "source_clean": source_clean,
        "exploratory": exploratory,
        "native_scope": native_scope,
        "runtime": runtime,
        **({"diagnostic_cases": list(diagnostics.values())} if diagnostics else {}),
        "tests": [
            {
                **row,
                "cases": sorted(
                    (case for case in cases.values() if case["test_id"] == row["id"]),
                    key=lambda case: case["nodeid"],
                ),
            }
            for row in tests
        ],
    }


def _junit_results(path: Path, wanted: set[str]) -> dict[str, str]:
    if not path.is_file():
        return {}
    document = ET.parse(path)
    suites = {
        case: suite
        for suite in document.iter("testsuite")
        for case in suite.findall("testcase")
    }
    outcomes: dict[str, str] = {}
    failed_in: dict[str, ET.Element] = {}
    for case in document.iter("testcase"):
        if "classname" not in case.attrib or "name" not in case.attrib:
            continue
        identity = f"{case.attrib['classname']}::{case.attrib['name']}"
        if identity not in wanted:
            continue
        if identity in outcomes:
            # Pytest writes a second xunit2 record if a failed call is followed
            # by a teardown error. Keep both causes in the original XML.
            error = case.find("error")
            if (
                outcomes[identity] == "failed"
                and identity in failed_in
                and failed_in[identity] is suites.get(case)
                and error is not None
                and error.get("message", "").startswith("failed on teardown with ")
                and len(case.findall("error")) == 1
                and case.find("failure") is None
                and case.find("skipped") is None
            ):
                outcomes[identity] = "error"
                continue
            raise ValueError(f"Ambiguous JUnit outcome: {identity}")
        status = "passed"
        for tag, outcome in (
            ("error", "error"),
            ("failure", "failed"),
            ("skipped", "skipped"),
        ):
            if case.find(tag) is not None:
                status = outcome
                break
        outcomes[identity] = status
        if (
            status == "failed"
            and case in suites
            and len(case.findall("failure")) == 1
            and case.find("skipped") is None
        ):
            failed_in[identity] = suites[case]
    return outcomes


def _runtime(step: Path, output: Path) -> dict[str, Any] | None:
    evidence = output / "runtime.json"
    if not evidence.is_file():
        return None
    try:
        expected = runtime_config(step)["solidcraft"]
    except FileNotFoundError:
        return None
    observed = json.loads(evidence.read_text(encoding="utf-8"))
    if (
        observed.get("image") != expected.get("image")
        or observed.get("cli_version") != f"solidcraft-cli {expected.get('version')}"
        or not observed.get("image_id")
        or not observed.get("repo_digests")
        or not runtime_digest_matches(expected, observed)
    ):
        return None
    return observed
