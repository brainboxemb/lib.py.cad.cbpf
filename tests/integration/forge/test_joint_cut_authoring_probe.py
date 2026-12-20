"""Exercise the public joint-cut authoring candidate through Forge."""

import json
from dataclasses import asdict
from textwrap import indent

import pytest

from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.shape import JointCutIR, Shape3DIR


@pytest.mark.parametrize("linked", [False, True])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-AUTHORING", id="TEST-JOINT-CUT-PUBLIC")
def test_joint_cut_authoring_replay(linked, native_case, forge_session, native_query):
    """Given: A compiled joint cut with an independent intersecting witness.
    When: Save and edit both target height and cutting depth.
    Then: Preserve the exact participants, ownership and restored material.
    """
    output, command = native_case(f"joint_cut_authoring_{linked}")
    design = output / "model.sc"
    prefix = """\
from cbpf import Anchor, Box, Component, Parameter, Rectangle2D, Sketch, cut

witness = Box(2, 2, 2, anchor=Anchor.BOTTOM, name="Sentinel")
"""
    body = """\
height = Parameter("height_mm", 10)
depth = Parameter("depth_mm", 2)
a = Box(5, 5, height, anchor=Anchor.BOTTOM, name="A").move(x=-10)
b = Box(5, 5, height, anchor=Anchor.BOTTOM, name="B").move(x=10)
with Sketch("Cutters") as sketch:
    Rectangle2D(30, 7)
tool = sketch.extrude(depth)
joint = cut(targets=(b, a), tool=tool)
"""
    source = prefix + body
    if linked:
        source = (
            prefix
            + 'with Component("Part") as part:\n'
            + indent(body, "    ")
            + '\ncopy = part.copy(name="Linked").move(x=60)\n'
        )
    values = {"height_mm": 10, "depth_mm": 2}
    component_id = None
    occurrence_ids = set()
    feature = feature_name = None

    def verify(backend):
        h, d = (values[key] for key in ("height_mm", "depth_mm"))
        expected = [((-1, -1, 0), (1, 1, 2), 8)]
        if d < h:
            expected.extend(
                ((x - 2.5, -2.5, d), (x + 2.5, 2.5, h), 25 * (h - d))
                for offset in ((0, 60) if linked else (0,))
                for x in (offset - 10, offset + 10)
            )
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for actual, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert actual.closed
            assert actual.minimum == pytest.approx(lo, abs=1e-5)
            assert actual.maximum == pytest.approx(hi, abs=1e-5)
            assert actual.volume_mm3 == pytest.approx(volume)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        local = {"A", "B"} if d < h else set()
        if linked:
            assert set(nodes) == {0, component_id}
            assert nodes[0]["bodies"] == ["Sentinel"]
            definition = nodes[component_id]
            assert definition["parent"] == 0
            assert set(definition["bodies"]) == local
            assert len(definition["bodies"]) == len(local)
            actual = {
                entry["id"]: tuple(entry["transform"][3][:3])
                for entry in definition["occurrences"]
            }
            assert set(actual) == occurrence_ids
            assert set(actual.values()) == {(0, 0, 0), (60, 0, 0)}
            assert {entry["id"] for entry in nodes[0]["children"]} == occurrence_ids
        else:
            assert set(nodes) == {0}
            assert set(nodes[0]["bodies"]) == local | {"Sentinel"}
            assert len(nodes[0]["bodies"]) == len(local) + 1
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="joint.py")
        assert {parameter.name for parameter in model.parameters} == set(values)
        if linked:
            sentinel, part, occurrence, placement = model.objects
            assert isinstance(part, ComponentIR)
            assert isinstance(occurrence, OccurrenceIR) and occurrence.source is part
            assert isinstance(placement, PlacementIR) and placement.target is occurrence
            (root,) = part.objects
        else:
            sentinel, root = model.objects
        assert isinstance(sentinel, Shape3DIR) and sentinel.name == "Sentinel"
        assert isinstance(root, Shape3DIR)
        assert isinstance(root.geometry, JointCutIR)
        assert [target.name for target in root.geometry.targets] == ["B", "A"]
        authored = model.to_dict()
        result = forge.execute(model)
        assert model.to_dict() == authored
        assert set(result.created_bodies) == {"A", "B", "Sentinel"}
        if linked:
            (definition,) = result.created_components
            (copy,) = result.created_occurrences
            component_id = definition.component
            occurrence_ids = {definition.occurrence, copy.occurrence}
            assert len(occurrence_ids) == 2 and copy.component == component_id
            assert set(definition.bodies) == {"A", "B"}
        commands = [item.to_dict() for item in backend.last_commands]
        (wire,) = [
            row["params"] for row in commands if row["command"] == "solid.extrude"
        ]
        assert wire["targets"] == ["B", "A"]
        assert wire["distance"] == "depth_mm"
        assert wire["operation"] == "cut"
        assert "profiles" not in wire
        assert not any(row["command"] == "solid.combine" for row in commands)
        assert len(result.created_features) == len(set(result.created_features))
        feature = result.created_features[-1]
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name
        verify(backend)
        forge.save(design)

    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("depth_mm", 10),
            ("depth_mm", 3),
            ("height_mm", 6),
            ("depth_mm", 6),
            ("height_mm", 8),
            ("depth_mm", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            forge.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-EXAMPLE", id="TEST-JOINT-CUT-EXAMPLE")
def test_joint_cut_documented_example(native_case, forge_session, snapshot_examples):
    """Given: The public example of two bottom-anchored 5 by 5 by 10 mm blocks.
    When: Apply the documented 2 mm cut in SolidCraft.
    Then: Measure two 200 mm³ bodies and retain the actual example evidence.
    """
    output, command = native_case("joint_cut")
    folder = snapshot_examples / "joint_cut"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == 2
        assert set(result.created_bodies) == {body.name for body in measured}
        for body, x in zip(measured, (-10, 10), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx((x - 2.5, -2.5, 2))
            assert body.maximum == pytest.approx((x + 2.5, 2.5, 10))
            assert body.volume_mm3 == pytest.approx(200)
        wire = [item.to_dict() for item in backend.last_commands]
        (cut,) = [row["params"] for row in wire if row["command"] == "solid.extrude"]
        assert cut["operation"] == "cut"
        assert set(cut["targets"]) == {body.name for body in measured}
        assert not any(row["command"] == "solid.combine" for row in wire)
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body) for body in measured],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))
