"""Fail closed on missing, duplicate, non-passing or conflicting shard evidence."""

import json
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

import pytest

from forge_dev_tools import native_parallel
from forge_dev_tools.native_parallel import (
    _merge_examples,
    partition,
    primary_worker_count,
    verify_junit,
)


def test_partition_uses_measured_module_costs_without_duplication():
    modules = {name: ["test"] for name in ("a.py", "b.py", "c.py", "d.py")}
    assert partition(modules, {"a.py": 10, "b.py": 8, "c.py": 2}, 2) == [
        ["a.py", "d.py"],
        ["b.py", "c.py"],
    ]
    with pytest.raises(ValueError):
        partition(modules, {}, 5)


@pytest.mark.parametrize("bad", ["missing", "duplicate", "failed", "skipped"])
def test_junit_requires_exact_passing_nodes(bad):
    expected = {"tests/backend/test_a.py::test_a[x]", "tests/backend/test_b.py::test_b"}
    root = ET.fromstring(
        '<testsuite><testcase classname="tests.backend.test_a" name="test_a[x]"/>'
        '<testcase classname="tests.backend.test_b" name="test_b"/></testsuite>'
    )
    verify_junit(root, expected)
    if bad == "missing":
        root.remove(root[1])
    elif bad == "duplicate":
        root.append(root[0])
    else:
        ET.SubElement(root[0], "failure" if bad == "failed" else "skipped")
    with pytest.raises(RuntimeError):
        verify_junit(root, expected)


def test_merge_examples_preserves_disjoint_files_and_rejects_conflict(tmp_path):
    a, b, target = (tmp_path / name for name in ("a", "b", "target"))
    for source in (a, b):
        (source / "example").mkdir(parents=True)
    (a / "example/a.json").write_text("first")
    (b / "example/b.json").write_text("second")
    _merge_examples(a, target)
    _merge_examples(b, target)
    assert (target / "example/a.json").read_text() == "first"
    assert (target / "example/b.json").read_text() == "second"
    (a / "example").mkdir(parents=True)
    (a / "example/a.json").write_text("conflicting")
    with pytest.raises(RuntimeError, match="Conflicting"):
        _merge_examples(a, target)
    assert (target / "example/a.json").read_text() == "first"


def test_native_overlay_accepts_only_equivalent_integration_ir(tmp_path):
    source, target = (tmp_path / name for name in ("source", "target"))
    for folder in (source, target):
        (folder / "single_box").mkdir(parents=True)
    native = '{"type": "model", "objects": []}'
    (source / "single_box/ir.json").write_text(native)
    (target / "single_box/ir.json").write_text('{"objects": [], "type": "model"}\n')
    _merge_examples(source, target, native_overlay=True)
    assert (target / "single_box/ir.json").read_text() == native


@pytest.mark.parametrize(
    ("name", "native", "integration", "overlay"),
    [
        ("ir.json", '{"x": 1}', '{"x": 1}\n', False),
        ("ir.json", '{"x": 1}', '{"x": 2}', True),
        ("ir.json", '{"x": 1}', '{"x": true}', True),
        ("verification.json", '{"x": 1}', '{"x": 1}\n', True),
    ],
)
def test_overlay_never_masks_worker_or_semantic_conflicts(
    tmp_path, name, native, integration, overlay
):
    source, target = (tmp_path / name for name in ("source", "target"))
    for folder in (source, target):
        (folder / "example").mkdir(parents=True)
    (source / "example" / name).write_text(native)
    (target / "example" / name).write_text(integration)
    with pytest.raises(RuntimeError, match="Conflicting"):
        _merge_examples(source, target, native_overlay=overlay)
    assert (target / "example" / name).read_text() == integration
    assert (source / "example" / name).read_text() == native


@pytest.mark.parametrize(
    ("scope", "mode", "backend", "requested", "batch", "configured", "expected"),
    [
        ("primary", "qualification", True, False, "batch", "3", 3),
        ("primary", "focused", True, False, "batch", "3", 3),
        ("primary", "focused", False, False, "batch", "3", 0),
        ("primary", "focused", True, True, "batch", "3", 1),
        ("primary", "focused", True, False, "isolated", "3", 1),
        ("extended", "extended", True, False, "batch", "3", 1),
        ("all", "all-steps", True, False, "batch", "3", 1),
        ("legacy", "qualification", True, False, "batch", "3", 1),
        ("primary", "qualification", True, False, "batch", "1", 1),
        ("primary", "focused", True, False, "batch", "4", 4),
    ],
)
def test_primary_worker_count_depends_on_execution_not_failure_policy(
    scope, mode, backend, requested, batch, configured, expected
):
    count, reason = primary_worker_count(
        native_scope=scope,
        mode=mode,
        backend_selected=backend,
        model_requested=requested,
        batch_mode=batch,
        configured=configured,
    )
    assert count == expected
    assert reason


@pytest.mark.parametrize("configured", ["0", "5", "invalid"])
def test_invalid_parallel_worker_override_is_rejected(configured):
    with pytest.raises(ValueError):
        primary_worker_count(
            native_scope="primary",
            mode="focused",
            backend_selected=True,
            model_requested=False,
            batch_mode="batch",
            configured=configured,
        )


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
def test_worker_failure_signals_only_fail_fast(tmp_path, monkeypatch, strategy):
    calls = []

    def fail(step, output, paths, *, stop_file=None):
        calls.append(output.name)
        raise subprocess.CalledProcessError(1, ["pytest"])

    monkeypatch.setattr(native_parallel, "_pytest", fail)
    stop = tmp_path / "stop" if strategy == "fail-fast" else None
    outcome = native_parallel._worker(
        tmp_path, tmp_path / "first", ["test_a.py"], stop_file=stop
    )
    assert outcome.returncode == 1
    assert outcome.error
    peer = native_parallel._worker(
        tmp_path, tmp_path / "second", ["test_b.py"], stop_file=stop
    )
    if stop is not None:
        assert stop.is_file()
        assert peer.returncode is None
        assert calls == ["first"]
    else:
        assert peer.returncode == 1
        assert calls == ["first", "second"]


@pytest.mark.parametrize("failure", [False, True])
def test_real_pytest_stop_preserves_teardown_and_does_not_run_next_case(
    tmp_path, failure
):
    stop = tmp_path / "stop"
    test = tmp_path / "test_peer.py"
    first = (
        "    assert False, 'worker failure'\n"
        if failure
        else "    (ROOT / 'stop').touch()\n"
    )
    test.write_text(
        "from pathlib import Path\n"
        "import pytest\n"
        "ROOT = Path(__file__).parent\n"
        "@pytest.fixture(scope='session', autouse=True)\n"
        "def lifecycle():\n"
        "    yield\n"
        "    (ROOT / 'teardown').touch()\n"
        "def test_first():\n" + first + "def test_second():\n"
        "    (ROOT / 'unexpected').touch()\n"
    )
    report = tmp_path / "junit.xml"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.native_parallel",
            "-x",
            "-q",
            str(test),
            f"--junitxml={report}",
        ],
        cwd=tmp_path,
        env={
            **os.environ,
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
            "FORGE_NATIVE_STOP_FILE": str(stop),
        },
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == (1 if failure else 2), result.stdout + result.stderr
    assert stop.is_file()
    assert (tmp_path / "teardown").is_file()
    assert not (tmp_path / "unexpected").exists()
    cases = list(ET.parse(report).iter("testcase"))
    assert [case.get("name") for case in cases] == ["test_first"]
    assert (cases[0].find("failure") is not None) == failure


@pytest.mark.parametrize("strategy", ["fail-fast", "continue-on-error"])
@pytest.mark.parametrize(
    ("failure", "targeted"),
    [
        ("none", False),
        ("process", False),
        ("missing", False),
        ("duplicate", False),
        ("none", True),
        ("missing", True),
    ],
)
def test_parallel_scheduler_publishes_only_complete_passing_evidence(
    tmp_path, monkeypatch, strategy, failure, targeted
):
    step = tmp_path / "source"
    step.mkdir()
    output = tmp_path / "output"
    (output / "tests").mkdir(parents=True)
    runtime = {"pin": "test fixture"}
    (output / "runtime.json").write_text(json.dumps(runtime))
    nodes = {
        f"test_{letter}.py": f"tests/backend/test_{letter}.py::test_{letter}"
        for letter in "abc"
    }
    collected = list(nodes.values())
    monkeypatch.setattr(
        native_parallel, "load_scope", lambda _: {"primary": set(nodes)}
    )
    monkeypatch.setattr(native_parallel, "_weights", lambda _: {})
    monkeypatch.setenv("FORGE_STEP", str(step))
    monkeypatch.setenv("FORGE_EVIDENCE", str(output))
    monkeypatch.setenv("FORGE_NATIVE_SCOPE", "primary")
    monkeypatch.setenv("FORGE_NATIVE_BATCH_MODE", "batch")
    model_plan = {"requested": []}
    expected = collected
    if targeted:
        paths = ["backend/test_a.py", "backend/test_b.py"]
        model_plan = {
            "requested": paths,
            "effective": paths,
            "selection_kind": "paths",
            "feedback_only": True,
        }
        expected = [nodes["test_a.py"], nodes["test_b.py"]]
    monkeypatch.setenv("FORGE_MODEL_PLAN", json.dumps(model_plan))
    monkeypatch.delenv("FORGE_NATIVE_SHARD", raising=False)
    monkeypatch.setattr(sys, "argv", ["native_parallel", "3", "--strategy", strategy])

    def run_shard(step, root, paths, *, collect_only=False, stop_file=None):
        selected = expected if collect_only else [nodes[name] for name in paths]
        (root / "tests/model-selection.json").write_text(
            json.dumps(
                {
                    "collected": collected,
                    "selected": selected,
                    "omitted": [node for node in collected if node not in selected],
                }
            )
        )
        if collect_only:
            assert stop_file is None
            return
        assert (stop_file is not None) == (strategy == "fail-fast")
        bad = "test_a.py" in paths
        suite = ET.Element("testsuite")
        for node in selected:
            classname, name = native_parallel.junit_identity(node).split("::")
            ET.SubElement(suite, "testcase", classname=classname, name=name)
        if bad and failure == "process":
            ET.SubElement(suite[0], "failure")
        elif bad and failure == "missing":
            suite.remove(suite[0])
        elif bad and failure == "duplicate":
            suite.append(suite[0])
        ET.ElementTree(suite).write(root / "tests/backend.xml")
        record = f"examples/{root.name}/session.json"
        session = root / record
        session.parent.mkdir(parents=True)
        session.write_text("{}")
        (root / "runtime-batch.json").write_text(
            json.dumps(
                {
                    "mode": "batch",
                    "runtimes": {"solidcraft": runtime},
                    "cleanup_errors": [],
                    "preparation_errors": {},
                    "incomplete_sessions": [],
                    "observed_cli_launches": 1,
                    "sessions": [{"record": record, "duration_seconds": 0.1}],
                    "container_start_seconds": {root.name: 0.1},
                    "completed_cli_launches_by_role": {"test": 1},
                    "batch_container_starts": 1,
                }
            )
        )
        if bad and failure == "process":
            raise subprocess.CalledProcessError(1, ["pytest"])

    monkeypatch.setattr(native_parallel, "_pytest", run_shard)
    if failure == "none":
        native_parallel.main()
        verify_junit(ET.parse(output / "tests/backend.xml").getroot(), set(expected))
        assert (output / "runtime-batch.json").is_file()
    else:
        with pytest.raises(RuntimeError):
            native_parallel.main()
        assert not (output / "tests/backend.xml").exists()
        assert not (output / "runtime-batch.json").exists()
    summary = json.loads((output / "native-parallel.json").read_text())
    assert summary["workers"] == (2 if targeted else 3)
    assert summary["scope"] == ("targeted" if targeted else "primary")
    assert summary["strategy"] == strategy
    assert summary["all_passed"] == (failure == "none")
    assert summary["identical_inventory"] == (failure == "none")
    if strategy == "continue-on-error":
        # No worker is cancelled even if a different process fails.
        assert all(p["returncode"] is not None for p in summary["partitions"])
        assert len(list((output / "native-workers").glob("*/tests/backend.xml"))) == (
            2 if targeted else 3
        )


def test_library_paths_use_workers_only_for_larger_focused_selections():
    options = dict(
        native_scope="primary",
        mode="focused",
        backend_selected=True,
        model_requested=True,
        batch_mode="batch",
        configured="4",
    )
    assert primary_worker_count(**options, targeted_modules=1)[0] == 1
    assert primary_worker_count(**options, targeted_modules=2)[0] == 1
    assert primary_worker_count(**options, targeted_modules=3)[0] == 3
    assert primary_worker_count(**options, targeted_modules=8)[0] == 4
