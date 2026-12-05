"""Compact native definition reuse, independent placement and saved edits."""

import json

import pytest


@pytest.mark.verifies(
    "VER-OCCURRENCE-INSTANCE-NATIVE", id="TEST-OCCURRENCE-INSTANCE-NATIVE"
)
def test_fresh_mirrored_instances_and_variants(
    native_case, forge_session, native_query
):
    """Given: A mirrored definition, fresh instances, a copy and a variant.
    When: Author after a rotated placement, save, reopen and edit shared height.
    Then: Preserve shared native ownership, independent poses and presentation.
    """
    source = """
from forge import Box, Material, Parameter, Plane, component

height = Parameter("height_mm", 4)

@component
class Part:
    def __init__(self, height_mm=4):
        self.height_mm = height_mm

    def build(self):
        return Box(10, 6, self.height_mm).move(x=8).mirror(Plane.YZ)

petg = Material("Instance PETG", density_g_cm3=1.27)
RedPart = Part.with_material(petg).with_appearance("Red")
BluePart = RedPart.with_appearance("Blue")
left = RedPart.instance(height, name="Left").at(x=-40, rotation=(0, 0, 90))
right = RedPart.instance(height, name="Right").at(x=40)
linked = left.copy(name="Linked").move(y=25)
other = BluePart.instance(5, name="Other").at(y=-30)
"""
    output, command = native_case("fresh_mirrored_instances")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="instances.py")
        result = forge.execute(model)
        red, blue = result.created_components
        right, linked = result.created_occurrences
        assert right.component == linked.component == red.component
        assert blue.component != red.component
        assert right.name == "Right" and linked.name == "Linked"
        assert len(result.placements) == 4
        _verify_variants(forge, backend, native_query, red, blue, right, linked, 4)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_variants(fresh, backend, native_query, red, blue, right, linked, 4)
        for height in (6, 4):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "height_mm", "expression": height},
            )
            assert edit["errors"] == []
            _verify_variants(
                fresh, backend, native_query, red, blue, right, linked, height
            )


@pytest.mark.verifies(
    "VER-OCCURRENCE-INSTANCE-EDITABLE", id="TEST-OCCURRENCE-INSTANCE-EDITABLE"
)
def test_fresh_instances_after_editable_pose_and_atomic_edits(
    native_case, forge_session, native_query, capsys
):
    """Given: A shared editable box and independent occurrence spacing.
    When: Instantiate after an editable first pose; edit geometry and placement.
    Then: Preserve exact poses and saved geometry independently of telemetry.
    """
    source = """
from forge import Box, Parameter, component

height = Parameter("height_mm", 4)
spacing = Parameter("spacing_mm", 40)

@component
class Part:
    def __init__(self, height_mm):
        self.height_mm = height_mm

    def build(self):
        return Box(10, 6, self.height_mm)

first = Part.instance(height).at(x=-spacing)
second = Part.instance(height).at(x=spacing)
third = Part.instance(height).at(y=20)
"""
    output, command = native_case("fresh_editable_instances")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="editable.py"))
        (part,) = result.created_components
        copies = result.created_occurrences
        assert len(copies) == 2
        _verify_editable(forge, backend, native_query, part, copies, 4, 40)
        forge.save(design)

    telemetry = []
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_editable(fresh, backend, native_query, part, copies, 4, 40)
        for stage, arguments, height, spacing in (
            ("single-height", {"name": "height_mm", "expression": 6}, 6, 40),
            ("atomic", {"changes": {"height_mm": 4, "spacing_mm": 60}}, 4, 60),
            ("reverse", {"changes": {"height_mm": 6, "spacing_mm": 40}}, 6, 40),
            ("restore", {"name": "height_mm", "expression": 4}, 4, 40),
        ):
            edit = native_query(backend, "parameters.change", arguments)
            assert edit["errors"] == []
            _verify_editable(
                fresh, backend, native_query, part, copies, height, spacing
            )
            telemetry.append({"stage": stage, "request": arguments, "response": edit})
            saved = output / f"{stage}.sc"
            fresh.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            _verify_editable(
                fresh, backend, native_query, part, copies, height, spacing
            )
    (output / "parameter-change-telemetry.json").write_text(
        json.dumps(telemetry, indent=2)
    )
    with capsys.disabled():
        print("INSTANCE PARAMETER CHANGE TELEMETRY " + json.dumps(telemetry))


def _verify_variants(forge, backend, query, red, blue, right, linked, height):
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    assert nodes[red.component]["bodies"] == list(red.bodies)
    assert nodes[blue.component]["bodies"] == list(blue.bodies)
    assert len(red.bodies) == len(blue.bodies) == 1
    assert {item["id"] for item in nodes[red.component]["occurrences"]} == {
        red.occurrence,
        right.occurrence,
        linked.occurrence,
    }
    assert {item["id"] for item in nodes[blue.component]["occurrences"]} == {
        blue.occurrence
    }
    for component, color in ((red, "#FF0000"), (blue, "#0000FF")):
        look = query(backend, "appearance.list", {"body": component.bodies[0]})
        assert look["body"]["appearance"]["color"].upper() == color
    measured = sorted(forge.measure(), key=lambda item: item.minimum)
    assert len(measured) == 4
    for body, minimum, maximum, h in zip(
        measured,
        [
            (-43, -13, -height / 2),
            (-43, 12, -height / 2),
            (-13, -33, -2.5),
            (27, -3, -height / 2),
        ],
        [
            (-37, -3, height / 2),
            (-37, 22, height / 2),
            (-3, -27, 2.5),
            (37, 3, height / 2),
        ],
        (height, height, 5, height),
        strict=True,
    ):
        assert body.closed
        assert body.minimum == pytest.approx(minimum)
        assert body.maximum == pytest.approx(maximum)
        assert body.volume_mm3 == pytest.approx(60 * h)
    mass = query(backend, "assembly.mass_properties", {"every_placement": True})
    bodies = [
        body for occurrence in mass["occurrences"] for body in occurrence["bodies"]
    ]
    assert len(bodies) == 4
    for body in bodies:
        assert body["material"] == "Instance PETG"
        assert body["density_g_cm3"] == pytest.approx(1.27)
        assert body["mass_kg"] == pytest.approx(body["volume_mm3"] * 1.27 / 1e6)


def _verify_editable(forge, backend, query, part, copies, height, spacing):
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    values = {row["name"]: row for row in table["parameters"]}
    assert set(values) == {"height_mm", "spacing_mm"}
    assert values["height_mm"]["value"] == pytest.approx(height)
    assert values["spacing_mm"]["value"] == pytest.approx(spacing)
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    definition = nodes[part.component]
    assert definition["bodies"] == list(part.bodies)
    actual = {item["id"]: item["transform"] for item in definition["occurrences"]}
    assert set(actual) == {part.occurrence, *(copy.occurrence for copy in copies)}
    for identity, x, y in (
        (part.occurrence, -spacing, 0),
        (copies[0].occurrence, spacing, 0),
        (copies[1].occurrence, 0, 20),
    ):
        expected = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [x, y, 0, 1]]
        for column, wanted in zip(actual[identity], expected, strict=True):
            assert column == pytest.approx(wanted)
    measured = sorted(forge.measure(), key=lambda body: body.minimum)
    assert len(measured) == 3
    for body, x, y in zip(measured, (-spacing, 0, spacing), (0, 20, 0), strict=True):
        assert body.closed
        assert body.minimum == pytest.approx((x - 5, y - 3, -height / 2))
        assert body.maximum == pytest.approx((x + 5, y + 3, height / 2))
        assert body.volume_mm3 == pytest.approx(60 * height)


def test_path_cut_and_linked_placement_parameter_telemetry(
    native_case, forge_session, native_query, capsys
):
    """Given: One scalar driving a detached path pocket and linked detail poses.
    When: Edit and restore that scalar using native parameter changes.
    Then: Prove actual pocket geometry and occurrence transforms independently.
    """
    source = """
from forge import (
    Anchor, Assembly, Box, Close, Component, Direction, LineTo, Parameter,
    Path2D, Plane, Sketch, Start, component,
)

rail = Parameter("rail_mm", 5)

@component
class Detail:
    def build(self):
        return Box(2, 2, 2)

with Assembly("Fixture"):
    with Component("Housing"):
        body = Box(40, 30, 8, anchor=Anchor.BOTTOM, name="Housing")
        with Sketch("Pocket", plane=Plane.XY, offset=8) as pocket:
            half = 20 - rail
            Path2D([
                Start(-half, -5), LineTo(half, -5),
                LineTo(half, 5), LineTo(-half, 5), Close(),
            ])
        body = body - pocket.extrude(4, dir=Direction.NEGATIVE)
    Detail.instance().at(x=16-rail, y=-20, z=4)
    Detail.instance().at(x=16-rail, y=20, z=4)
"""
    output, command = native_case("path_cut_placement_telemetry")
    telemetry = []
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="rail.py"))
        parts = {item.name: item for item in result.created_components}
        (linked,) = result.created_occurrences
        _verify_rail(forge, backend, native_query, parts, linked, 5)
        for rail in (6, 5):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "rail_mm", "expression": rail},
            )
            assert edit["errors"] == []
            _verify_rail(forge, backend, native_query, parts, linked, rail)
            telemetry.append({"rail_mm": rail, "response": edit})
            forge.save(output / f"rail-{rail}.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(output / "rail-6.sc")})
        _verify_rail(fresh, backend, native_query, parts, linked, 6)
    (output / "parameter-change-telemetry.json").write_text(
        json.dumps(telemetry, indent=2)
    )
    with capsys.disabled():
        print("PATH CUT PLACEMENT TELEMETRY " + json.dumps(telemetry))


def _verify_rail(forge, backend, query, parts, linked, rail):
    table = query(backend, "parameters.list", {"filter": "user"})
    (row,) = table["parameters"]
    assert row["name"] == "rail_mm" and row["value"] == pytest.approx(rail)
    assert table["cycles"] == []
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    group, housing, detail = (parts[name] for name in ("Fixture", "Housing", "Detail"))
    assert nodes[group.component]["bodies"] == []
    assert nodes[housing.component]["bodies"] == list(housing.bodies)
    definition = nodes[detail.component]
    assert definition["bodies"] == list(detail.bodies)
    actual = {item["id"]: item["transform"][3] for item in definition["occurrences"]}
    assert set(actual) == {detail.occurrence, linked.occurrence}
    assert actual[detail.occurrence] == pytest.approx((16 - rail, -20, 4, 1))
    assert actual[linked.occurrence] == pytest.approx((16 - rail, 20, 4, 1))
    measured = sorted(forge.measure(), key=lambda item: item.volume_mm3)
    assert len(measured) == 3 and all(body.closed for body in measured)
    assert [body.volume_mm3 for body in measured] == pytest.approx(
        [8, 8, 40 * 30 * 8 - 2 * (20 - rail) * 10 * 4]
    )
    for body, y in zip(
        sorted(measured[:2], key=lambda item: item.minimum[1]), (-20, 20), strict=True
    ):
        assert body.minimum == pytest.approx((15 - rail, y - 1, 3))
        assert body.maximum == pytest.approx((17 - rail, y + 1, 5))
    assert measured[-1].minimum == pytest.approx((-20, -15, 0))
    assert measured[-1].maximum == pytest.approx((20, 15, 8))
    hits = query(
        backend,
        "view.pick",
        {
            "bodies": [housing.bodies[0]],
            "clouds": False,
            "rays": [
                {"origin": [x, 0, 20], "dir": [0, 0, -1]} for x in (0, 14.5, 19)
            ],
        },
    )["hits"]
    assert [hit["point"][2] for hit in hits] == pytest.approx(
        [4, 4 if rail == 5 else 8, 8]
    )
