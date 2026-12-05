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
        _verify_bodies(forge, 80)
        assert not any(
            item.to_dict()["command"].startswith("joint.")
            for item in backend.last_commands
        )
        bodies = forge.measure()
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
from forge import Box, component, assembly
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
    bodies = sorted(forge.measure(), key=lambda body: body.minimum[0])
    assert len(bodies) == 2
    for body, x in zip(bodies, (offset, offset + spacing), strict=True):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        assert body.minimum == pytest.approx((x - 30, -20, -5))
        assert body.maximum == pytest.approx((x + 30, 20, 5))
