"""Execute an exact primary inventory in independent native worker processes."""

import json
import os
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import native_roots


def main() -> None:
    """Collect once, partition complete modules, and prove combined evidence."""
    count = int(sys.argv[1])
    step = Path(os.environ["FORGE_STEP"])
    output = Path(os.environ["FORGE_EVIDENCE"])
    if (
        not 2 <= count <= 4
        or os.environ["FORGE_NATIVE_SCOPE"] != "primary"
        or os.environ.get("FORGE_NATIVE_SHARD")
    ):
        raise ValueError("Parallel execution requires full primary qualification")
    inventory = load_scope(step)
    if inventory is None:
        raise ValueError("Missing primary inventory")
    started = time.monotonic()
    work = output / "native-workers"
    work.mkdir()
    _pytest(step, output, None, collect_only=True)
    plan = _plan(output)
    nodes = plan["selected"]
    modules: dict[str, list[str]] = defaultdict(list)
    for node in nodes:
        modules[Path(node.split("::", 1)[0]).name].append(node)
    if (
        set(modules) != inventory["primary"]
        or len(nodes) != len(set(nodes))
        or set(nodes) & set(plan["omitted"])
        or set(nodes) | set(plan["omitted"]) != set(plan["collected"])
    ):
        raise RuntimeError("Primary collection differs from declared inventory")
    weights = _weights(step)
    partitions = partition(modules, weights, min(count, len(modules)))
    roots = [work / f"worker-{i + 1}" for i in range(len(partitions))]
    for root in roots:
        (root / "tests").mkdir(parents=True)
        shutil.copyfile(output / "runtime.json", root / "runtime.json")
    with ThreadPoolExecutor(max_workers=len(roots)) as pool:
        futures = [
            pool.submit(_worker, step, root, paths)
            for root, paths in zip(roots, partitions, strict=True)
        ]
        times = [future.result() for future in futures]
    suites = ET.Element("testsuites")
    observed: set[str] = set()
    reports = []
    for root, paths in zip(roots, partitions, strict=True):
        shard = _plan(root)
        expected = {node for path in paths for node in modules[path]}
        selected = shard["selected"]
        if (
            shard["collected"] != plan["collected"]
            or set(selected) != expected
            or len(selected) != len(expected)
            or observed.intersection(selected)
        ):
            raise RuntimeError(f"Native shard collection mismatch: {root.name}")
        observed.update(selected)
        suite = ET.parse(root / "tests/backend.xml").getroot()
        verify_junit(suite, expected)
        suites.extend([suite] if suite.tag == "testsuite" else list(suite))
        report = json.loads((root / "runtime-batch.json").read_text())
        _verify_runtime(output, root, report)
        reports.append(report)
    if observed != set(nodes):
        raise RuntimeError("Incomplete combined native qualification")
    verify_junit(suites, set(nodes))
    combined = work / "combined-examples"
    for root in roots:
        _merge_examples(root / "examples", combined)
    _merge_examples(combined, output / "examples", native_overlay=True)
    elapsed = time.monotonic() - started
    batch = _combined_batch(reports, elapsed)
    _write(output / "runtime-batch.json", batch)
    ET.ElementTree(suites).write(output / "tests/backend.xml", encoding="utf-8")
    summary = {
        "schema": 1,
        "workers": len(roots),
        "test_count": len(nodes),
        "duration_seconds": elapsed,
        "identical_inventory": True,
        "all_passed": True,
        "partitions": [
            {
                "worker": root.name,
                "modules": paths,
                "test_count": sum(len(modules[path]) for path in paths),
                "estimated_seconds": sum(
                    weights.get(path, len(modules[path])) for path in paths
                ),
                "elapsed_seconds": duration,
            }
            for root, paths, duration in zip(roots, partitions, times, strict=True)
        ],
    }
    _write(output / "native-parallel.json", summary)
    print(json.dumps(summary, indent=2), flush=True)


def partition(
    modules: dict[str, list[str]], weights: dict[str, float], count: int
) -> list[list[str]]:
    """Schedule whole modules longest-first; new modules use their test count."""
    if not 1 <= count <= len(modules):
        raise ValueError("Invalid native worker count")
    workers: list[list[str]] = [[] for _ in range(count)]
    totals = [0.0] * count
    for name in sorted(
        modules, key=lambda key: (-weights.get(key, len(modules[key])), key)
    ):
        i = min(range(count), key=lambda index: (totals[index], index))
        workers[i].append(name)
        totals[i] += weights.get(name, len(modules[name]))
    if any(not worker for worker in workers):
        raise RuntimeError("Empty native worker")
    return workers


def verify_junit(root: ET.Element, expected: set[str]) -> None:
    """Require one passing JUnit outcome for every exact collected node."""
    actual = []
    for case in root.iter("testcase"):
        if any(case.find(tag) is not None for tag in ("error", "failure", "skipped")):
            raise RuntimeError("Native worker has a non-passing test outcome")
        actual.append(f"{case.attrib['classname']}::{case.attrib['name']}")
    wanted = [junit_identity(node) for node in expected]
    if Counter(actual) != Counter(wanted) or len(set(wanted)) != len(wanted):
        raise RuntimeError("Native JUnit inventory mismatch")


def junit_identity(node: str) -> str:
    """Normalize a pytest node ID to its exact xunit2 identity."""
    path, name = node.split("::", 1)
    member, bracket, params = name.partition("[")
    parts = member.split("::")
    classname = path.removesuffix(".py").replace("/", ".")
    if len(parts) > 1:
        classname += "." + ".".join(parts[:-1])
    return f"{classname}::{parts[-1]}{bracket}{params}"


def _pytest(
    step: Path, output: Path, paths: list[str] | None, *, collect_only: bool = False
) -> None:
    env = {**os.environ, "FORGE_EVIDENCE": str(output), "PYTHONUNBUFFERED": "1"}
    if paths is not None:
        env["FORGE_NATIVE_SHARD"] = json.dumps(paths)
    args = [
        sys.executable,
        "-m",
        "pytest",
        "-p",
        "forge_dev_tools.model_collections",
        "-p",
        "forge_dev_tools.verification_collection",
        *map(str, native_roots(step)),
    ]
    args += (
        ["--collect-only", "-q"]
        if collect_only
        else ["-v", f"--junitxml={output / 'tests/backend.xml'}"]
    )
    subprocess.run(args, env=env, check=True)


def _worker(step: Path, output: Path, paths: list[str]) -> float:
    started = time.monotonic()
    print(f"Starting {output.name}: {len(paths)} modules", flush=True)
    _pytest(step, output, paths)
    return time.monotonic() - started


def _plan(output: Path) -> dict[str, Any]:
    return json.loads((output / "tests/model-selection.json").read_text())


def _weights(step: Path) -> dict[str, float]:
    root = step if (step / "step.txt").is_file() else step.parent
    path = root / "tools/native-test-weights.json"
    if not path.is_file():
        return {}
    raw = json.loads(path.read_text())
    weights = raw["module_seconds"]
    if any(
        not isinstance(value, (int, float)) or not 0 < value < 3600
        for value in weights.values()
    ):
        raise ValueError("Invalid measured native test weights")
    return weights


def _verify_runtime(output: Path, worker: Path, report: dict[str, Any]) -> None:
    expected = json.loads((output / "runtime.json").read_text())
    if (
        report["mode"] != "batch"
        or report["cleanup_errors"]
        or report["preparation_errors"]
        or report["incomplete_sessions"]
        or report["runtimes"] != {"solidcraft": expected}
        or report["observed_cli_launches"] != len(report["sessions"])
        or not report["sessions"]
        or json.loads((worker / "runtime.json").read_text()) != expected
    ):
        raise RuntimeError(f"Invalid native lifecycle evidence: {worker.name}")
    for session in report["sessions"]:
        record = worker / session["record"]
        if not record.is_relative_to(worker / "examples") or not record.is_file():
            raise RuntimeError("Missing worker native session record")


def _merge_examples(
    source: Path, target: Path, *, native_overlay: bool = False
) -> None:
    """Merge worker evidence strictly, then reproduce serial native IR ownership."""
    for path in sorted(source.rglob("*")):
        if path.is_file():
            destination = target / path.relative_to(source)
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                if destination.read_bytes() == path.read_bytes():
                    path.unlink()
                elif (
                    native_overlay
                    and path.name == "ir.json"
                    and _equivalent_ir(path, destination)
                ):
                    # Integration CLI adds a newline; native writes the same IR
                    # directly. Preserve the native bytes as in serial execution.
                    shutil.move(path, destination)
                else:
                    raise RuntimeError(f"Conflicting native evidence: {destination}")
            else:
                shutil.move(path, destination)
    shutil.rmtree(source)


def _equivalent_ir(left: Path, right: Path) -> bool:
    """Ignore JSON formatting and key order, not changes to authored intent."""
    return json.dumps(json.loads(left.read_text()), sort_keys=True) == json.dumps(
        json.loads(right.read_text()), sort_keys=True
    )


def _combined_batch(reports: list[dict[str, Any]], elapsed: float) -> dict[str, Any]:
    sessions = [session for report in reports for session in report["sessions"]]
    if len({s["record"] for s in sessions}) != len(sessions):
        raise RuntimeError("Duplicate native process evidence")
    starts: Counter[str] = Counter()
    launches: Counter[str] = Counter()
    for report in reports:
        starts.update(report["container_start_seconds"])
        launches.update(report["completed_cli_launches_by_role"])
    return {
        "schema": 1,
        "mode": "batch",
        "runtimes": reports[0]["runtimes"],
        "batch_container_starts": sum(r["batch_container_starts"] for r in reports),
        "container_start_seconds": dict(starts),
        "observed_cli_launches": len(sessions),
        "completed_cli_launches_by_role": dict(launches),
        "completed_cli_seconds": sum(s["duration_seconds"] for s in sessions),
        "isolated_session_container_starts": 0,
        "sessions": sessions,
        "incomplete_sessions": [],
        "cleanup_errors": [],
        "preparation_errors": {},
        "duration_seconds": elapsed,
    }


def _write(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
