"""Reproduce one exact native pytest node without touching qualification output."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import pytest

from forge_dev_tools.junit_identity import junit_identity
from forge_dev_tools.layout import step_name
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import native_modules
from forge_dev_tools.verification_artifacts import retained_case_artifacts

_NODE = "FORGE_DEV_NATIVE_NODE"


def main() -> None:
    """Run one native case in a new exploratory evidence directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("node", help="Exact repository-relative pytest node ID")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = reproduce(Path.cwd().resolve(), args.node, args.out.resolve())
    print(json.dumps(result, indent=2))
    if result["result"] != "passed":
        raise SystemExit(1)


def reproduce(root: Path, node: str, output: Path) -> dict[str, Any]:
    """Collect first, then execute only the selected case with the pinned runtime."""
    root, output = root.resolve(), output.resolve()
    if Path(_git(root, "rev-parse", "--show-toplevel")).resolve() != root:
        raise ValueError("Use the active source checkout root")
    scope = _scope(root, node)
    _validate_output(root, output)
    identity = _identity(root)
    source = identity["sha"]
    step = step_name(root)
    output.mkdir(parents=True)
    (output / "tests").mkdir()
    result: dict[str, Any] = {
        "schema": 1,
        "kind": "native-reproduction",
        "exploratory": True,
        "source_sha": source,
        "source_clean": not identity["status"],
        "source_status": identity["status"],
        "tracked_diff_sha256": identity["diff"],
        "step": step,
        "nodeid": node,
        "native_scope": scope,
        "result": "failed",
    }
    started = time.monotonic()
    env = _environment(root, output, node, source, scope)
    report = output / "tests/backend.xml"
    try:
        command = [
            "-m",
            "pytest",
            "-q",
            "-p",
            "forge_dev_tools.native_case",
            "-p",
            "forge_dev_tools.verification_collection",
            node,
        ]
        if _run(root, output, env, "collection", [*command, "--collect-only"]):
            result["result"] = "collection_failed"
        elif _run(
            root,
            output,
            env,
            "runtime",
            ["-m", "forge_dev_tools.runtime", str(root), str(output)],
        ):
            result["result"] = "runtime_failed"
        else:
            code = _run(
                root,
                output,
                env,
                "case",
                [*command, f"--junitxml={report}"],
            )
            result["pytest_returncode"] = code
            result.update(_outcome(report, code, node))
            result["runtime"] = json.loads((output / "runtime.json").read_text())
            result["artifacts"] = retained_case_artifacts(
                report, output, source_sha=source, step=step, native_scope=scope
            ).get(node, [])
            batch_path = output / "runtime-batch.json"
            batch = json.loads(batch_path.read_text()) if batch_path.is_file() else {}
            result["observed_cli_launches"] = batch.get("observed_cli_launches", 0)
            if result["result"] == "passed" and not result["observed_cli_launches"]:
                result["result"] = "runtime_unverified"
            if report.is_file():
                result["report"] = report.relative_to(output).as_posix()
        if _identity(root) != identity:
            result["source_clean"] = False
            result["result"] = "source_changed"
    finally:
        result["duration_seconds"] = round(time.monotonic() - started, 3)
        (output / "reproduction.json").write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8"
        )
    return result


def pytest_collection_finish(session: pytest.Session) -> None:
    """Guard both collection and execution against an expanded node selection."""
    if expected := os.environ.get(_NODE):
        actual = [item.nodeid for item in session.items]
        if actual != [expected]:
            raise pytest.UsageError(
                f"Expected exactly one native node {expected!r}; collected {actual!r}"
            )


def _scope(root: Path, node: str) -> str:
    relative, separator, member = node.partition("::")
    path = root / relative
    if (
        not separator
        or not member
        or Path(relative).is_absolute()
        or not path.resolve().is_relative_to(root)
        or path.resolve().relative_to(root).as_posix() != relative
    ):
        raise ValueError("Use an exact repository-relative native pytest node ID")
    inventory = load_scope(root)
    modules = native_modules(root)
    if inventory is None or modules.get(path.name) != path:
        raise ValueError("Node is not in the active native test inventory")
    for scope in ("primary", "extended"):
        if path.name in inventory[scope]:
            return scope
    raise ValueError("Retired native tests cannot use this reproduction route")


def _validate_output(root: Path, output: Path) -> None:
    if output.exists():
        raise ValueError("Reproduction output must not already exist")
    if output.is_relative_to(root) and not output.is_relative_to(
        root / "build/developer"
    ):
        raise ValueError("Use build/developer/ or an external evidence directory")


def _identity(root: Path) -> dict[str, str]:
    return {
        "sha": _git(root, "rev-parse", "HEAD"),
        "status": _git(root, "status", "--porcelain"),
        "diff": hashlib.sha256(
            subprocess.check_output(["git", "diff", "--binary", "HEAD"], cwd=root)
        ).hexdigest(),
    }


def _environment(
    root: Path, output: Path, node: str, source: str, scope: str
) -> dict[str, str]:
    env = {
        **os.environ,
        "PYTHONPATH": os.pathsep.join(
            [str(root / "src")]
            + [
                str(root / "modules" / name / "src")
                for name in ("common", "documentation", "verification", "build")
            ]
        ),
        _NODE: node,
        "FORGE_STEP": str(root),
        "FORGE_EVIDENCE": str(output),
        "FORGE_VERIFICATION_SOURCE": source,
        "FORGE_NATIVE_SCOPE": scope,
        "FORGE_NATIVE_BATCH_MODE": "batch",
        "FORGE_COMPOSITION_SOURCE": source,
        "FORGE_COMPOSITION_EXPLORATORY": "1",
        "FORGE_COMPOSITION_REQUIRE_ALL": "0",
    }
    for key in ("FORGE_MODEL_PLAN", "FORGE_NATIVE_SHARD", "PYTEST_ADDOPTS"):
        env.pop(key, None)
    return env


def _run(
    root: Path, output: Path, env: dict[str, str], label: str, args: list[str]
) -> int:
    with (output / f"{label}.log").open("w", encoding="utf-8") as log:
        process = subprocess.run(
            [sys.executable, *args],
            cwd=root,
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    return process.returncode


def _outcome(report: Path, code: int, node: str) -> dict[str, Any]:
    if not report.is_file():
        return {"result": "report_missing"}
    cases = list(ET.parse(report).iter("testcase"))
    if len(cases) != 1:
        return {"result": "case_count_mismatch", "case_count": len(cases)}
    case = cases[0]
    identity = f"{case.get('classname', '')}::{case.get('name', '')}"
    if identity != junit_identity(node):
        return {"result": "case_identity_mismatch", "observed_identity": identity}
    status = "passed" if code == 0 else "failed"
    for tag in ("error", "failure", "skipped"):
        if case.find(tag) is not None:
            status = {"error": "error", "failure": "failed", "skipped": "skipped"}[tag]
            break
    return {"result": status, "case_count": 1, "case_seconds": case.get("time")}


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


if __name__ == "__main__":
    main()
