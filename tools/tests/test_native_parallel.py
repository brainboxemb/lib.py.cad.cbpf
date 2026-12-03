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


def test_native_overlay_accepts_only_equivalent_integration_ir(tmp_path):
    source, target = (tmp_path / name for name in ("source", "target"))
    for folder in (source, target):
        (folder / "single_box").mkdir(parents=True)
    native = '{"type": "model", "objects": []}'
    (source / "single_box/ir.json").write_text(native)
    (target / "single_box/ir.json").write_text(
        '{"objects": [], "type": "model"}\n'
    )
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
