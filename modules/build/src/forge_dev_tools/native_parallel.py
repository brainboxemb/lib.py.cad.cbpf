"""Execute an exact primary inventory in independent native worker processes."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from forge_dev_tools.junit_identity import junit_identity
from forge_dev_tools.layout import active_step_name
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.selection import STRATEGIES
from forge_dev_tools.test_layout import native_roots

_STOP_ENV = "FORGE_NATIVE_STOP_FILE"


@dataclass(frozen=True)
class WorkerOutcome:
    """Observed process completion; None means no process exit code."""

    elapsed_seconds: float
    returncode: int | None
    error: str = ""


def primary_worker_count(
    *,
    native_scope: str,
    mode: str,
    backend_selected: bool,
    model_requested: bool,
    batch_mode: str,
    configured: str,
    targeted_modules: int = 0,
) -> tuple[int, str]:
    """Resolve execution prerequisites independently of failure strategy."""
    if not backend_selected:
        return 0, "Backend not selected"
    if native_scope != "primary" or mode not in {"qualification", "focused"}:
        return 1, "Non-primary or maintenance scope"
    if model_requested and not targeted_modules:
        return 1, "Requested model collection retains ordered execution"
    if targeted_modules and mode != "focused":
        raise ValueError("Library path workers require exploratory feedback")
    if batch_mode != "batch":
        return 1, "Parallel execution requires batch runtime"
    workers = int(configured)
    if not 1 <= workers <= 4:
        raise ValueError("Expected one to four native workers")
    if targeted_modules:
        if targeted_modules < 3 or workers == 1:
            return 1, "Small or single-worker library path selection"
        return min(workers, targeted_modules), "Explicit library path selection"
    reason = "Full primary inventory" if workers > 1 else "Explicit single worker"
    return workers, reason


def _stop_path() -> Path | None:
    raw = os.environ.get(_STOP_ENV)
    return Path(raw) if raw else None


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    """Signal peer workers on actual setup, call or teardown failure."""
    if report.failed and (stop := _stop_path()) is not None:
        stop.touch()


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_protocol(
    item: pytest.Item, nextitem: pytest.Item | None
) -> bool | None:
    """Stop before starting another case, without inventing a test outcome."""
    if (stop := _stop_path()) is not None and stop.exists():
        item.session.shouldstop = "Native fail-fast: peer worker failed"
        return True
    return None


def main() -> None:
    """Collect once, partition complete modules, and prove combined evidence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int)
    parser.add_argument("--strategy", choices=STRATEGIES, default="continue-on-error")
    args = parser.parse_args()
    count, strategy = args.count, args.strategy
    step = Path(os.environ["FORGE_STEP"])
    output = Path(os.environ["FORGE_EVIDENCE"])
    requested = json.loads(os.environ["FORGE_MODEL_PLAN"])
    targeted = (
        requested.get("selection_kind") == "paths"
        and requested.get("feedback_only") is True
        and bool(requested["requested"])
    )
    if (
        not 2 <= count <= 4
        or os.environ["FORGE_NATIVE_SCOPE"] != "primary"
        or os.environ.get("FORGE_NATIVE_SHARD")
        or os.environ.get("FORGE_NATIVE_BATCH_MODE", "batch") != "batch"
        or (requested["requested"] and not targeted)
    ):
        raise ValueError(
            "Parallel execution requires primary or explicit path selection"
        )
    inventory = load_scope(step)
    if inventory is None:
        raise ValueError("Missing primary inventory")
    expected_modules = inventory["primary"]
    if targeted:
        paths = requested["effective"]
        expected_modules = frozenset(Path(path).name for path in paths)
        if (
            not expected_modules
            or len(expected_modules) != len(paths)
            or not expected_modules <= inventory["primary"]
        ):
            raise ValueError("Invalid exploratory library module inventory")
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
        set(modules) != expected_modules
        or len(nodes) != len(set(nodes))
        or set(nodes) & set(plan["omitted"])
        or set(nodes) | set(plan["omitted"]) != set(plan["collected"])
    ):
        raise RuntimeError("Collection differs from the requested inventory")
    weights = _weights(step)
    partitions = partition(modules, weights, min(count, len(modules)))
    roots = [work / f"worker-{i + 1}" for i in range(len(partitions))]
    for root in roots:
        (root / "tests").mkdir(parents=True)
        shutil.copyfile(output / "runtime.json", root / "runtime.json")
    stop_file = work / "stop" if strategy == "fail-fast" else None
    with ThreadPoolExecutor(max_workers=len(roots)) as pool:
        futures = [
            pool.submit(_worker, step, root, paths, stop_file=stop_file)
            for root, paths in zip(roots, partitions, strict=True)
        ]
        outcomes = [future.result() for future in futures]
    summary = {
        "schema": 1,
        "workers": len(roots),
        "test_count": len(nodes),
        "duration_seconds": time.monotonic() - started,
        "strategy": strategy,
        "scope": "targeted" if targeted else "primary",
        "identical_inventory": False,
        "all_passed": False,
        "partitions": [
            {
                "worker": root.name,
                "modules": paths,
                "test_count": sum(len(modules[path]) for path in paths),
                "estimated_seconds": sum(
                    weights.get(path, len(modules[path])) for path in paths
                ),
                "elapsed_seconds": outcome.elapsed_seconds,
                "returncode": outcome.returncode,
                "error": outcome.error,
            }
            for root, paths, outcome in zip(roots, partitions, outcomes, strict=True)
        ],
    }
    # Keep raw shard evidence on failure; never present a partial root report
    # as a successful combined qualification.
    _write(output / "native-parallel.json", summary)
    if any(outcome.returncode != 0 for outcome in outcomes):
        print(json.dumps(summary, indent=2), flush=True)
        raise RuntimeError("Native worker failed or stopped; inspect shard evidence")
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
    summary.update(duration_seconds=elapsed, identical_inventory=True, all_passed=True)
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


def _pytest(
    step: Path,
    output: Path,
    paths: list[str] | None,
    *,
    collect_only: bool = False,
    stop_file: Path | None = None,
) -> None:
    env = {**os.environ, "FORGE_EVIDENCE": str(output), "PYTHONUNBUFFERED": "1"}
    env.pop(_STOP_ENV, None)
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
    if stop_file is not None:
        if collect_only or paths is None:
            raise ValueError("Stop marker is only valid for a running shard")
        env[_STOP_ENV] = str(stop_file)
        args.extend(("-x", "-p", "forge_dev_tools.native_parallel"))
    subprocess.run(args, env=env, check=True)


def _worker(
    step: Path, output: Path, paths: list[str], *, stop_file: Path | None = None
) -> WorkerOutcome:
    started = time.monotonic()
    if stop_file is not None and stop_file.exists():
        return WorkerOutcome(0.0, None, "Stopped before launch by peer failure")
    print(f"Starting {output.name}: {len(paths)} modules", flush=True)
    try:
        _pytest(step, output, paths, stop_file=stop_file)
    except (OSError, subprocess.CalledProcessError) as error:
        if stop_file is not None:
            stop_file.touch()
        code = (
            error.returncode
            if isinstance(error, subprocess.CalledProcessError)
            else None
        )
        return WorkerOutcome(time.monotonic() - started, code, str(error))
    return WorkerOutcome(time.monotonic() - started, 0)


def _plan(output: Path) -> dict[str, Any]:
    return json.loads((output / "tests/model-selection.json").read_text())


def _weights(step: Path) -> dict[str, float]:
    root = step if active_step_name(step) is not None else step.parent
    path = root / "modules/build/native-test-weights.json"
    if not path.is_file():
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
