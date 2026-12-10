"""Exercise the documented developer route in a disposable source worktree."""

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import uuid
import venv
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

from forge_dev_tools.layout import step_name

_GUIDE = Path("docs/dhf/architecture/development.md")
_VALIDATOR = Path("src/cbpf/ir/dimensions.py")


def main() -> None:
    """Run the opt-in source-only workflow pilot, never accepted qualification."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(run_pilot(args.root.resolve(), args.out.resolve()), indent=2))


def run_pilot(root: Path, output: Path) -> dict[str, Any]:
    """Exercise exact guide commands and retain baseline/failure/repair evidence."""
    if _git(root, "status", "--porcelain"):
        raise ValueError("Pilot requires a clean source checkout")
    if output.exists():
        raise ValueError("Pilot output must not already exist")
    if output.is_relative_to(root) and not output.is_relative_to(root / "build"):
        raise ValueError("Pilot output must be outside source or under build/")
    source = _git(root, "rev-parse", "HEAD")
    output.mkdir(parents=True)
    summary: dict[str, Any] = {
        "source_sha": source,
        "exploratory": True,
        "kind": "scripted-workflow-pilot",
        "result": "failed",
        "stages": {},
    }
    start = time.monotonic()
    try:
        with tempfile.TemporaryDirectory(prefix="forge-dev-pilot-") as directory:
            scratch = Path(directory)
            checkout = scratch / "source"
            branch = "pilot/developer-" + uuid.uuid4().hex
            _git(root, "worktree", "add", "-b", branch, str(checkout), source)
            try:
                environment = scratch / "venv"
                venv.EnvBuilder(with_pip=True).create(environment)
                python = environment / (
                    "Scripts/python.exe" if sys.platform == "win32" else "bin/python"
                )
                guide = (checkout / _GUIDE).read_text(encoding="utf-8")
                _run_route(checkout, output, python, guide, summary["stages"])
                if _git(checkout, "status", "--porcelain"):
                    raise RuntimeError("Pilot did not restore its disposable source")
            finally:
                _git(root, "worktree", "remove", "--force", str(checkout))
                _git(root, "branch", "-D", branch)
        if _git(root, "rev-parse", "HEAD") != source or _git(
            root, "status", "--porcelain"
        ):
            raise RuntimeError("Original source changed during pilot")
        summary["result"] = "passed"
    finally:
        summary["duration_seconds"] = round(time.monotonic() - start, 3)
        (output / "summary.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8"
        )
    return summary


def _run_route(
    checkout: Path,
    output: Path,
    python: Path,
    guide: str,
    stages: dict[str, Any],
) -> None:
    setup = _command(guide, "Setup")
    targeted = _command(guide, "Targeted feedback")
    cheap = _command(guide, "Cheap layer checks")
    docs = _command(guide, "Source-only documentation check")
    _execute(checkout, output, python, "setup", setup, stages)
    model = _command(guide, "Experiment and inspect a model without CAD")
    _execute(checkout, output, python, "model", model, stages)
    intent = json.loads((output / "model.log").read_text())
    expected = json.loads(
        (checkout / "examples/parametric_bottom_box/expected-ir.yml").read_text()
    )
    if intent != expected:
        raise RuntimeError("Model CLI intent differs from the authored example oracle")
    stages["model"]["matches_expected_ir"] = True
    baseline = _run_test(checkout, output, python, targeted, "baseline", stages)
    validator = checkout / _VALIDATOR
    original = validator.read_bytes()
    try:
        validator.write_bytes(_seed_zero_regression(original))
        failed = _run_test(
            checkout, output, python, targeted, "seeded-regression", stages, expected=1
        )
        if (
            failed["tests"] != baseline["tests"]
            or set(failed["failure_cases"]) != _expected_zero_failures()
            or failed["failures"] != len(_expected_zero_failures())
            or failed["errors"]
            or any("DID NOT RAISE" not in text for text in failed["failure_messages"])
        ):
            raise RuntimeError(
                f"Seeded regression failed unexpected cases: {failed['failure_cases']}"
            )
    finally:
        validator.write_bytes(original)
    repaired = _run_test(checkout, output, python, targeted, "restored", stages)
    if (
        repaired["tests"] != baseline["tests"]
        or repaired["failures"]
        or repaired["errors"]
    ):
        raise RuntimeError("Restored source did not reproduce baseline")
    _execute(checkout, output, python, "cheap", cheap, stages)
    _retain_manifest(checkout, output, "cheap", {"static", "unit"})
    _execute(checkout, output, python, "docs", docs, stages)
    _retain_manifest(checkout, output, "docs", {"docs"})


def _command(guide: str, heading: str) -> list[str]:
    """Extract one executable command from its authored workflow section."""
    pattern = rf"(?m)^#{{2,3}} {re.escape(heading)}\s*$"
    match = re.search(pattern, guide)
    if not match:
        raise ValueError(f"Missing workflow heading: {heading}")
    section = re.split(r"(?m)^#{1,6} ", guide[match.end() :], maxsplit=1)[0]
    blocks = re.findall(r"(?m)^```sh\n([^\n]+)\n```$", section)
    if len(blocks) != 1:
        raise ValueError(f"Expected one executable command under {heading}")
    command = shlex.split(blocks[0])
    if command[:2] != ["python", "-m"]:
        raise ValueError("Workflow pilot requires a Python module command")
    return command


def _seed_zero_regression(original: bytes) -> bytes:
    boundary = b"dimension <= 0"
    if original.count(boundary) != 1:
        raise ValueError("The exact seeded-regression boundary changed")
    return original.replace(boundary, b"dimension < 0")


def _expected_zero_failures() -> set[str]:
    """Require every literal and symbolic zero case, for both Box owners."""
    return {
        f"{module}::test_invalid_dimensions[{bad}-{index}]"
        for bad in ("0", "symbolic-zero")
        for index in range(3)
        for module in (
            "tests.unit.frontend.test_box",
            "tests.unit.ir.test_box_dimensions",
        )
    }


def _execute(
    checkout: Path,
    output: Path,
    python: Path,
    name: str,
    command: list[str],
    stages: dict[str, Any],
    expected: int = 0,
) -> None:
    started = time.monotonic()
    # The disposable environment must resolve the installed guide route.
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    env.pop("PYTHONHOME", None)
    with (output / f"{name}.log").open("w", encoding="utf-8") as log:
        process = subprocess.run(
            [str(python), *command[1:]],
            cwd=checkout,
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    stages[name] = {
        "command": command,
        "returncode": process.returncode,
        "expected_returncode": expected,
        "duration_seconds": round(time.monotonic() - started, 3),
    }
    print(f"{name}: {stages[name]}", flush=True)
    if process.returncode != expected:
        raise RuntimeError(f"{name}: inspect {output / (name + '.log')}")


def _run_test(
    checkout: Path,
    output: Path,
    python: Path,
    command: list[str],
    name: str,
    stages: dict[str, Any],
    expected: int = 0,
) -> dict[str, Any]:
    report = output / f"{name}.xml"
    _execute(
        checkout,
        output,
        python,
        name,
        [*command, f"--junitxml={report}"],
        stages,
        expected,
    )
    tree = ET.parse(report)
    cases = list(tree.iter("testcase"))
    failures = [failure for case in cases for failure in case.findall("failure")]
    result = {
        "tests": len(cases),
        "failures": len(failures),
        "errors": sum(len(case.findall("error")) for case in cases),
        "failure_messages": [failure.get("message", "") for failure in failures],
        "failure_cases": [
            f"{case.get('classname', '')}::{case.get('name', '')}"
            for case in cases
            if case.findall("failure")
        ],
    }
    if not cases or (expected == 0 and (failures or result["errors"])):
        raise RuntimeError("Invalid targeted test report")
    stages[name].update(result)
    return result


def _retain_manifest(checkout: Path, output: Path, name: str, gates: set[str]) -> None:
    step = step_name(checkout)
    path = checkout / "build" / step / "manifest.json"
    manifest = json.loads(path.read_text())
    if (
        manifest["source_sha"] != _git(checkout, "rev-parse", "HEAD")
        or manifest["exploratory"] is not True
        or manifest["result"] != "passed"
        or manifest["gates"] != dict.fromkeys(gates, "passed")
    ):
        raise RuntimeError(f"Invalid exploratory {name} manifest")
    shutil.copyfile(path, output / f"{name}-manifest.json")


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


if __name__ == "__main__":
    main()
