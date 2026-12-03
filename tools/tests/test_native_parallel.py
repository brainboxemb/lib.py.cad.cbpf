"""Fail closed on missing, duplicate, non-passing or conflicting shard evidence."""

import xml.etree.ElementTree as ET

import pytest

from forge_dev_tools.native_parallel import _merge_examples, partition, verify_junit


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
