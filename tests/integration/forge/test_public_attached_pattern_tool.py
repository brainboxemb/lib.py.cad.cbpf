"""Verify ordinary attached annular tools and later exact face cuts."""

import math

import pytest

from cbpf.ir.component import ComponentIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, ShapeIR


@pytest.mark.verifies(
    "VER-SHAPE-ATTACHED-PATTERN-PUBLIC", id="TEST-SHAPE-ATTACHED-PATTERN-PUBLIC"
)
def test_ordinary_annular_grid_followup_ports(
    native_case, forge_session, native_query
):
    """Given: A rounded shell, attached annular mounting posts and three ports.
    When: Edit the ordinary tool grid, wall and height with the later face cut present.
    Then: The exact floor and front wall remain valid through saved reopening.
    """
    output, command = native_case("ordinary_annular_followup_ports")
    design = output / "model.sc"
    source = """
from cbpf import Anchor, Box, Circle2D, Component, Edges, Faces, Rectangle2D, Sketch

height_mm = 4
pitch_x_mm = 58
pitch_y_mm = 49
count_x_count = 2
wall_mm = 2
with Component("Owner") as owner:
    plate = Box(95, 66, 24, anchor=Anchor.BOTTOM, name="Tray")
    plate = plate.fillet(5, edges=Edges.VERTICAL)
    plate = plate.shell(wall_mm, open=Faces.TOP)
    with Sketch("Seed", plane=plate.face(Faces.INNER_BOTTOM)) as sketch:
        Circle2D(d=6).move(-39, -24.5)
        Circle2D(d=2.5).move(-39, -24.5)
    post = sketch.extrude(height_mm)
    posts = post.rectangular_pattern(
        count=(count_x_count, 2), spacing=(pitch_x_mm, pitch_y_mm)
    )
    plate = plate + posts
    with Sketch("Pi ports", plane=plate.face(Faces.OUTER_FRONT)) as ports:
        Rectangle2D(10, 4).move(-31.3, 9.5)
        Rectangle2D(8, 4).move(-16.5, 9.5)
        Rectangle2D(8, 4).move(-3, 9.5)
    plate = plate - ports.extrude(-wall_mm)
model = owner
"""
    values = {"height_mm": 4, "pitch_x_mm": 58, "count_x_count": 2, "wall_mm": 2}

    owner_id = None

    def verify(forge, backend):
        tree = native_query(backend, "component.list", {})
        (owner,) = [item for item in tree["components"] if item["id"] == owner_id]
        assert owner["bodies"] == ["Tray"]
        count = values["count_x_count"]
        pitch = values["pitch_x_mm"]
        height = values["height_mm"]
        wall = values["wall_mm"]
        (body,) = forge.measure()
        assert body.name == "Tray" and body.closed
        assert body.minimum == pytest.approx((-47.5, -33, 0), abs=1e-5)
        assert body.maximum == pytest.approx((47.5, 33, 24), abs=1e-5)
        outer = 95 * 66 - (4 - math.pi) * 25
        inner = (95 - 2 * wall) * (66 - 2 * wall) - (4 - math.pi) * (5 - wall) ** 2
        expected = 24 * outer - (24 - wall) * inner
        expected += count * 2 * math.pi * (9 - 1.25**2) * height
        expected -= (10 + 8 + 8) * 4 * wall
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        points = [
            (-39 + i * pitch + offset, -24.5 + j * 49)
            for i in range(count)
            for j in range(2)
            for offset in (0, 2, 4)
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Tray"],
                "clouds": False,
                "rays": [
                    {"origin": [x, y, 34], "dir": [0, 0, -1]}
                    for x, y in points
                ],
            },
        )["hits"]
        assert len(hits) == len(points)
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [wall, wall + height, wall] * (count * 2), abs=1e-5
        )
        front = [
            (-31.3, 9.5, 33 - wall),
            (-16.5, 9.5, 33 - wall),
            (-3, 9.5, 33 - wall),
            (10, 9.5, -33),
            (-31.3, 13, -33),
            (-16.5, 13, -33),
            (-3, 13, -33),
        ]
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": ["Tray"],
                "clouds": False,
                "rays": [
                    {"origin": [x, -40, z], "dir": [0, 1, 0]}
                    for x, z, _ in front
                ],
            },
        )["hits"]
        assert len(hits) == len(front)
        for hit, (x, z, expected_y) in zip(hits, front, strict=True):
            assert hit["point"] == pytest.approx((x, expected_y, z), abs=1e-5)

    with forge_session(output, command, "initial-session.json") as (forge, backend):
        model = forge.load_model(source, filename="annular_followup_probe.py")
        (definition,) = model.objects
        assert isinstance(definition, ComponentIR)
        (body,) = definition.objects
        assert isinstance(body, ShapeIR)
        assert isinstance(body.geometry, BooleanIR)
        joined = body.geometry.left
        assert isinstance(joined.geometry, BooleanIR)
        pattern = joined.geometry.right.geometry
        assert isinstance(pattern, BodyPatternIR)
        assert not pattern.has_feature_source
        assert pattern.source.geometry.source.plane.owner is joined.geometry.left
        assert body.geometry.right.geometry.source.plane.owner is joined
        result = forge.execute(model)
        (owner,) = result.created_components
        assert owner.name == "Owner" and owner.bodies == ("Tray",)
        owner_id = owner.component
        commands = [item.to_dict() for item in backend.last_commands]
        join, cut = [item for item in commands if item["command"] == "solid.extrude"]
        assert join["params"]["operation"] == "join"
        assert cut["params"]["operation"] == "cut"
        assert join["params"]["targets"] == cut["params"]["targets"] == ["Tray"]
        assert not any(item["command"] == "solid.combine" for item in commands)
        verify(forge, backend)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        verify(fresh, backend)
        for name, value in (
            ("pitch_x_mm", 29),
            ("count_x_count", 3),
            ("height_mm", 5),
            ("wall_mm", 3),
            ("count_x_count", 1),
            ("count_x_count", 3),
            ("count_x_count", 2),
            ("pitch_x_mm", 58),
            ("wall_mm", 2),
            ("height_mm", 4),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, edit)
            values[name] = value
            verify(fresh, backend)
            fresh.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(fresh, backend)
