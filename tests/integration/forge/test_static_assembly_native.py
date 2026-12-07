"""Minimal native assembly fixtures, independent of consumer models."""

import json
from dataclasses import asdict

import pytest


@pytest.mark.parametrize("case", ["assembly_context", "assembly_decorator"])
def test_documented_assembly(
    case, native_case, forge_session, native_query, snapshot_examples
):
    """Given: A documented named assembly with two linked plates.
    When: Execute the example, save and reopen the native design.
    Then: The shared definition and independent positions remain intact.
    """
    output, command = native_case(case)
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(snapshot_examples / case / "model.py")
        result = forge.execute(model)
        group = next(c for c in result.created_components if c.name == "Frame")
        (part,) = [c for c in result.created_components if c.parent == group.component]
        (linked,) = result.created_occurrences
        assert linked.parent == group.component
        assert linked.component == part.component
        assert group.bodies == ()
        assert group.grounded is False
        tree = native_query(backend, "component.list", {})
        nodes = {node["id"]: node for node in tree["components"]}
        assert nodes[part.component]["parent"] == group.component
        assert nodes[group.component]["parent"] == 0
        assert all(
            occurrence["grounded"] is False
            for occurrence in nodes[group.component]["occurrences"]
        )
        assert len(nodes[part.component]["bodies"]) == 1
        assert len(nodes[part.component]["occurrences"]) == 2
        bodies = _verify_bodies(forge, 80)
        assert not any(
            item.to_dict()["command"].startswith("joint.")
            for item in backend.last_commands
        )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
        (output / "execution.json").write_text(
            json.dumps({**asdict(result), "status": "passed"}, indent=2)
        )
        (output / "verification.json").write_text(
            json.dumps(
                {
                    "result": "passed",
                    "execution_id": result.execution_id,
                    "bodies": [asdict(body) for body in bodies],
                },
                indent=2,
            )
        )
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_bodies(fresh, 80)


def test_nested_assembly_saved_placement(native_case, forge_session, native_query):
    """Given: A nested group with linked plates and an editable parent position.
    When: Save, reopen and change the parent position parameter.
    Then: Both plates move together and retain their local positions.
    """
    source = """
from cbpf import Box, component, assembly
@component
class Plate:
    def build(self):
        return Box(60, 40, 10)

@assembly
class Pair:
    def build(self):
        first = Plate()
        second = first.copy()
        second.at(x=80)
        return first + second

@assembly
class Fixture:
    spacing_mm = 120

    def build(self):
        pair = Pair()
        pair.at(x=self.spacing_mm)
        return pair

model = Fixture()
"""
    output, command = native_case("nested_assembly_saved_placement")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="nested_assembly.py")
        result = forge.execute(model)
        by_name = {part.name: part for part in result.created_components}
        assert by_name["Pair"].parent == by_name["Fixture"].component
        assert by_name["Pair"].grounded is False
        assert by_name["Fixture"].grounded is False
        assert by_name["Plate"].parent == by_name["Pair"].component
        assert result.created_occurrences[0].component == by_name["Plate"].component
        _verify_bodies(forge, 80, offset=120)
        forge.save(output / "model.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_bodies(fresh, 80, offset=120)
        edit = native_query(
            backend, "parameters.change", {"name": "spacing_mm", "expression": 140}
        )
        assert edit["errors"] == []
        _verify_bodies(fresh, 80, offset=140)


def _verify_bodies(forge, spacing, offset=0):
    bodies = forge.measure()
    ordered = sorted(bodies, key=lambda body: body.minimum[0])
    assert len(bodies) == 2
    for body, x in zip(ordered, (offset, offset + spacing), strict=True):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        assert body.minimum == pytest.approx((x - 30, -20, -5))
        assert body.maximum == pytest.approx((x + 30, 20, 5))
    return bodies


def test_documented_relative_assembly(
    native_case, forge_session, native_query, snapshot_examples
):
    """Given: A nested group and a pair of linked plates placed by datums.
    When: Execute the documented example and save/reopen the native model.
    Then: The exact local offsets and independent linked placements survive.
    """
    output, command = native_case("assembly_alignment")
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(
            snapshot_examples / "assembly_alignment" / "model.py"
        )
        result = forge.execute(model)
        bodies = _verify_relative_example(forge)
        assert not any(
            item.to_dict()["command"].startswith("joint.")
            for item in backend.last_commands
        )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
        (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
        (output / "execution.json").write_text(
            json.dumps({**asdict(result), "status": "passed"}, indent=2)
        )
        (output / "verification.json").write_text(
            json.dumps(
                {
                    "result": "passed",
                    "execution_id": result.execution_id,
                    "bodies": [asdict(body) for body in bodies],
                },
                indent=2,
            )
        )
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify_relative_example(fresh)


def _verify_relative_example(forge):
    bodies = forge.measure()
    lower, base, upper = sorted(bodies, key=lambda body: body.minimum[2])
    for body, minimum, maximum, volume in (
        (lower, (-2, -1, -11), (18, 9, -5), 1200),
        (base, (-30, -20, -5), (30, 20, 5), 24000),
        (upper, (-2, -1, 5), (18, 9, 11), 1200),
    ):
        assert body.closed
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
        assert body.volume_mm3 == pytest.approx(volume)
    return bodies


@pytest.mark.parametrize("kind", ["align", "on_linked", "on_side"])
def test_editable_relative_placement(native_case, forge_session, native_query, kind):
    """Given: A variable-size support and an independently placed occurrence.
    When: Place by exact authored datums, then save, reopen and edit the support.
    Then: Native expression dependencies update the receiver without a joint.
    """
    source = """
from cbpf import Anchor, Box, Component, Parameter
size = Parameter("size_mm", 60)
with Component("Base") as base:
    Box(size, 40, 10)
with Component("Part") as part:
    Box(20, 10, 6)
"""
    source += {
        "align": """
part.align(base.datum(Anchor.RIGHT), part.datum(Anchor.LEFT))
model = base + part
""",
        "on_linked": """
linked = part.copy()
part.at(x=-100)
linked.on(base.datum(Anchor.RIGHT), x=8, y=4)
model = base + part + linked
""",
        "on_side": """
part.on(base.datum(Anchor.RIGHT), x=8, y=4)
model = base + part
""",
    }[kind]
    output, command = native_case(f"editable_relative_{kind}")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="relative.py"))
        assert result.placements
        placements = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "occurrence.move"
        ]
        assert "size_mm" in str(placements[-1]["matrix"])
        _verify_editable_relative(forge, kind, 60)
        forge.save(output / "model.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        for size in (60, 80, 60):
            edit = native_query(
                backend, "parameters.change", {"name": "size_mm", "expression": size}
            )
            assert edit["errors"] == []
            _verify_editable_relative(fresh, kind, size)


def _verify_editable_relative(forge, kind, size):
    bodies = sorted(forge.measure(), key=lambda body: body.minimum[0])
    assert len(bodies) == (3 if kind == "on_linked" else 2)
    base, child = bodies[-2:]
    assert base.closed and child.closed
    assert base.volume_mm3 == pytest.approx(size * 400)
    assert child.volume_mm3 == pytest.approx(1200)
    if kind == "align":
        assert child.minimum == pytest.approx((size / 2, -5, -3))
        assert child.maximum == pytest.approx((size / 2 + 20, 5, 3))
    else:
        assert child.minimum == pytest.approx((size / 2, -2, -1))
        assert child.maximum == pytest.approx((size / 2 + 6, 18, 9))
