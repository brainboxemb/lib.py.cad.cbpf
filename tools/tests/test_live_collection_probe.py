"""Temporary T01 diagnostic: collect the actual S85 test corpus, no CAD."""

import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

from forge_dev_tools.test_layout import native_roots


def test_live_collection_probe(capsys):
    root = Path(__file__).resolve().parents[2]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "tests"
    expected = json.loads(
        Path(__file__).with_name("s85-collection-probe.json").read_text()
    )
    native = [str(path.relative_to(root)) for path in native_roots(root)]
    scopes = {
        "unit": ["tests/unit"],
        "source": [
            "tests/integration",
            *[f"--ignore={path}" for path in native],
            "--ignore=tests/integration/test_docs.py",
            "--ignore=tests/integration/test_docs_contract.py",
        ],
        "native": native,
        "static": ["tests/static"],
        "docs": ["tests/integration/test_docs.py"],
    }
    env = {**os.environ, "PYTHONPATH": str(root / "src")}
    env.pop("FORGE_MODEL_PLAN", None)
    env.pop("FORGE_NATIVE_SCOPE", None)
    summary = {}
    for scope, args in scopes.items():
        target = output / f"collection-{scope}.json"
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-p",
                "forge_dev_tools.test_collection",
                "--collect-only",
                "--rootdir=.",
                f"--inventory-output={target}",
                "-q",
                *args,
            ],
            cwd=root,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        report = json.loads(target.read_text())
        nodes = report["nodes"]
        if scope == "native":
            assert {node["nodeid"] for node in nodes} == set(expected["native"])
        else:
            assert len(nodes) == expected["counts"][scope]
        fixtures = Counter(
            fixture for node in nodes for fixture in node["fixture_closure"]
        )
        candidates = {
            path: module["cross_test_import_candidates"]
            for path, module in report["modules"].items()
            if module["cross_test_import_candidates"]
        }
        summary[scope] = {
            "nodes": len(nodes),
            "modules": len(report["modules"]),
            "fixture_closure": dict(fixtures.most_common(30)),
            "cross_test_import_modules": len(candidates),
            "cross_test_import_examples": dict(list(candidates.items())[:8]),
        }
    with capsys.disabled():
        print("T01_COLLECTION_SUMMARY " + json.dumps(summary), flush=True)
