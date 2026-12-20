"""One-off CR 0457 comparison of real reports from the same tested checkout."""

import json
import os
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def cases(report: Path) -> dict[str, str]:
    result = {}
    for case in ET.parse(report).getroot().iter("testcase"):
        name = f"{case.attrib['classname']}::{case.attrib['name']}"
        if name in result:
            raise ValueError(f"Duplicate JUnit identity: {name}")
        result[name] = next(
            (tag for tag in ("error", "failure", "skipped") if case.find(tag) is not None),
            "passed",
        )
    return result


def main() -> None:
    parent = os.environ["PARENT_RUN"]
    source = os.environ["SOURCE"]
    owner = os.environ["MODULE"]
    if not re.fullmatch(r"[1-9][0-9]*:1", parent):
        raise ValueError("Audit uses the first attempt of the exact software parent")
    if os.environ["MODULE_MODE"] != "installed":
        raise ValueError("Audit requires isolated installed-package tests")
    actual = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if actual != source:
        raise ValueError("Audit checkout differs")
    output = Path("build/module-tests")
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        subprocess.run(
            [
                "gh", "run", "download", parent.split(":")[0],
                "--repo", os.environ["GITHUB_REPOSITORY"], "--name", "step-evidence",
                "--dir", directory,
            ],
            check=True,
        )
        summary = json.loads((root / "summary.json").read_text())
        if summary["source_sha"] != source or summary["result"] != "passed":
            raise ValueError("Aggregate report is not from this successful source")
        reports = list(root.glob("step*/tests/tooling.xml"))
        if len(reports) != 1:
            raise ValueError("Expected one actual aggregate report")
        manifest = json.loads((reports[0].parents[1] / "manifest.json").read_text())
        if manifest["source_sha"] != source or not manifest["aggregate_tooling"]:
            raise ValueError("Aggregate mode or revision differs")
        prefix = f"modules.{owner}.tests."
        legacy = {
            name: status for name, status in cases(reports[0]).items()
            if name.startswith(prefix)
        }
        installed = cases(output / f"{owner}.xml")
        if not legacy or not installed:
            raise ValueError("Empty suite inventory")
        missing = sorted(legacy.keys() - installed.keys())
        additional = sorted(installed.keys() - legacy.keys())
        changed = [
            {"id": name, "aggregate": legacy[name], "installed": installed[name]}
            for name in sorted(legacy.keys() & installed.keys())
            if legacy[name] != installed[name]
        ]
        expected_extra = (
            additional if owner == "documentation" and all(
                name.startswith("modules.documentation.tests.test_api_contracts")
                for name in additional
            ) else []
        )
        result = {
            "source": source, "parent": parent, "owner": owner,
            "aggregate": len(legacy), "installed": len(installed),
            "matched": len(legacy.keys() & installed.keys()),
            "missing": missing, "additional": additional,
            "expected_additional_api_cases": expected_extra,
            "changed_outcomes": changed,
        }
        (output / "inventory-audit.json").write_text(json.dumps(result, indent=2) + "\n")
        print("CR0457 INVENTORY " + json.dumps(result, sort_keys=True), flush=True)
        if missing or changed or additional != expected_extra:
            raise ValueError("Installed package inventory or outcomes differ")


if __name__ == "__main__":
    main()
