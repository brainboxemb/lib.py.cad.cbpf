"""Exploratory serial versus two-worker native benchmark; never publish."""

import json
import os
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from forge_dev_tools.composition import collect


def main() -> None:
    """Compare exact native coverage and timing on the same runner."""
    step = Path(os.environ["FORGE_STEP"])
    output = Path(os.environ["FORGE_EVIDENCE"])
    probe = output / "parallel-probe"
    probe.mkdir()
    baseline = _execute(step, output, [step / "tests/backend"])
    baseline_nodes = _nodes(output)
    baseline_results, weights = _junit(output)
    if len(baseline_nodes) != len(baseline_results):
        raise RuntimeError("Baseline collection and JUnit counts differ")
    modules = sorted((step / "tests/backend").glob("test_*.py"))
    if set(weights) != {p.stem for p in modules}:
        raise RuntimeError("Baseline module inventory mismatch")
    partitions = _partition(modules, weights)
    roots = [probe / f"worker-{i}" for i in range(len(partitions))]
    for root in roots:
        (root / "tests").mkdir(parents=True)
        shutil.copyfile(output / "runtime.json", root / "runtime.json")
    started = time.monotonic()
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [
            pool.submit(_execute, step, root, paths)
            for root, paths in zip(roots, partitions, strict=True)
        ]
        times = [future.result() for future in futures]
    parallel = time.monotonic() - started
    observed: set[str] = set()
    results: dict[str, str] = {}
    suites = ET.Element("testsuites")
    combined = probe / "combined"
    (combined / "tests").mkdir(parents=True)
    for root in roots:
        nodes = _nodes(root)
        if observed & nodes:
            raise RuntimeError("Duplicate native node across workers")
        observed.update(nodes)
        actual, _ = _junit(root)
        if results.keys() & actual.keys():
            raise RuntimeError("Duplicate JUnit identity across workers")
        results.update(actual)
        tree = ET.parse(root / "tests/backend.xml").getroot()
        suites.extend([tree] if tree.tag == "testsuite" else list(tree))
        _check_lifecycle(root)
        for name in ("runtime.json", "mitcad-runtime.json"):
            path, target = root / name, combined / name
            if not path.is_file():
                continue
            if target.is_file() and json.loads(path.read_text()) != json.loads(
                target.read_text()
            ):
                raise RuntimeError(f"Different runtime evidence: {name}")
            shutil.copyfile(path, target)
    if baseline_nodes != observed or baseline_results != results:
        raise RuntimeError("Parallel native coverage or outcomes differ from serial")
    ET.ElementTree(suites).write(combined / "tests/backend.xml", encoding="utf-8")
    _, passed = collect(
        step,
        combined,
        source_sha=os.environ["FORGE_COMPOSITION_SOURCE"],
        exploratory=True,
        require_all=True,
    )
    if not passed:
        raise RuntimeError("Parallel composition evidence did not pass")
    _check_lifecycle(output)
    report = {
        "schema": 1,
        "exploratory": True,
        "source_sha": os.environ["FORGE_COMPOSITION_SOURCE"],
        "cpu_count": os.cpu_count(),
        "available_cpus": len(os.sched_getaffinity(0)),
        "serial_seconds": baseline,
        "parallel_seconds": parallel,
        "speedup": baseline / parallel,
        "test_count": len(observed),
        "workers": [
            {
                "modules": [p.name for p in paths],
                "serial_weight_seconds": sum(weights[p.stem] for p in paths),
                "elapsed_seconds": elapsed,
            }
            for paths, elapsed in zip(partitions, times, strict=True)
        ],
        "identical_test_inventory_and_outcomes": True,
        "composition_passed": passed,
    }
    (probe / "comparison.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2), flush=True)


def _execute(step: Path, output: Path, paths: list[Path]) -> float:
    """Use a fresh pytest process and independently owned runtime batch."""
    env = {
        **os.environ,
        "FORGE_STEP": str(step),
        "FORGE_EVIDENCE": str(output),
        "FORGE_MODEL_PLAN": json.dumps(
            {"requested": [], "effective": [], "reason": "Complete native benchmark",
             "escalation": ""}
        ),
    }
    started = time.monotonic()
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.model_collections",
            *map(str, paths),
            f"--junitxml={output / 'tests/backend.xml'}",
        ],
        env=env,
        check=True,
    )
    return time.monotonic() - started


def _nodes(output: Path) -> set[str]:
    plan = json.loads((output / "tests/model-selection.json").read_text())
    nodes = plan["collected"]
    if plan["selected"] != nodes or plan["omitted"] or len(nodes) != len(set(nodes)):
        raise RuntimeError("Expected complete, unique native collection")
    return set(nodes)


def _junit(output: Path) -> tuple[dict[str, str], dict[str, float]]:
    results: dict[str, str] = {}
    weights: dict[str, float] = defaultdict(float)
    for test in ET.parse(output / "tests/backend.xml").iter("testcase"):
        classname = test.attrib["classname"]
        node = f"{classname}::{test.attrib['name']}"
        if node in results or any(test.find(tag) is not None
                                  for tag in ("error", "failure", "skipped")):
            raise RuntimeError(f"Non-passing or duplicate native test: {node}")
        results[node] = "passed"
        weights[classname.rsplit(".", 1)[-1]] += float(test.attrib["time"])
    if not results:
        raise RuntimeError("Empty native JUnit evidence")
    return results, dict(weights)


def _partition(paths: list[Path], weights: dict[str, float]) -> list[list[Path]]:
    """Greedy longest-first module scheduling using measured serial durations."""
    workers: list[list[Path]] = [[], []]
    totals = [0.0, 0.0]
    for path in sorted(paths, key=lambda p: (-weights[p.stem], p.name)):
        i = min(range(2), key=lambda index: (totals[index], index))
        workers[i].append(path)
        totals[i] += weights[path.stem]
    if any(not worker for worker in workers):
        raise RuntimeError("Cannot create two nonempty native test groups")
    return workers


def _check_lifecycle(output: Path) -> None:
    report: dict[str, Any] = json.loads((output / "runtime-batch.json").read_text())
    if (report["mode"] != "batch" or report["cleanup_errors"]
            or report["incomplete_sessions"] or report["preparation_errors"]
            or not report["observed_cli_launches"]):
        raise RuntimeError(f"Invalid native lifecycle evidence: {output}")


if __name__ == "__main__":
    main()
