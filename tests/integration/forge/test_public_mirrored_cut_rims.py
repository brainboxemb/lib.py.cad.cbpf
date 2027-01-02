"""Measure original and mirrored patterned blind cut entrance fillets."""

from math import pi

import pytest


@pytest.mark.parametrize("historical", [False, True])
@pytest.mark.verifies("VER-REPEATED-RIM-GEOMETRY", id="TEST-REPEATED-RIM-GEOMETRY")
def test_mirrored_patterned_blind_rims(
    historical, native_case, forge_session, native_query
):
    """Given: Four patterned blind openings and their feature mirror.
    When: Fillet their entrances, reopen and edit dimensions.
    Then: Measure all eight rims and unchanged floors and unrelated bore.
    """
    output, command = native_case(f"mirrored_patterned_blind_rims_{historical}")
    source = """
from cbpf import Box, Circle2D, Direction, Edges, Faces, Hole, Plane, Sketch, feature

diameter_mm = 8
depth_mm = 3
pitch_mm = 24
radius_mm = 0.5
plate = Box(100, 80, 20, name="Plate")
plate = plate + Hole(d=4).on(plate.top)
with Sketch("Opening profiles", plane=plate.face(Faces.TOP)) as openings:
    seed = Circle2D(d=diameter_mm).move(-12, -12)
    openings.rectangular_pattern(seed, count=(2, 2), spacing=pitch_mm)
tool = openings.extrude(depth_mm, dir=Direction.NEGATIVE)
with feature("Openings"):
    cut = plate - tool
body = cut.mirror(Plane.XY, source=tool)
model = body.fillet(radius_mm, edges=Edges.from_operation(
    "Openings", faces=(Faces.TOP, Faces.BOTTOM), include_repeated=True))
"""
    if historical:
        source = source.replace(
            "plate = Box(100, 80, 20, name=\"Plate\")",
            "from cbpf import Rectangle2D\n"
            "with Sketch(\"Base\", plane=Plane.XY) as base_sketch:\n"
            "    Rectangle2D(100, 80)\n"
            "base = base_sketch.extrude(20, dir=Direction.BOTH, name=\"Plate\")\n"
            "plate = base",
        ).replace("plane=plate.face(Faces.TOP)", "plane=base.top")
    design = output / "model.sc"

    def check(forge, backend, diameter, depth, pitch):
        radius = diameter / 2
        blend = 0.5
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-50, -40, -10))
        assert body.maximum == pytest.approx((50, 40, 10))
        area = blend**2 * (1 - pi / 4)
        moment = blend**3 * (5 / 6 - pi / 4)
        removal = 2 * pi * (radius * area + moment)
        expected = 160000 - pi * 4 * 20 - 8 * (pi * radius**2 * depth + removal)
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        cylinders = [face for face in faces if face.get("cylinder")]
        bores = [
            face
            for face in cylinders
            if face["cylinder"]["radius"] == pytest.approx(radius)
        ]
        assert len(bores) == 8
        expected_stations = {
            (x, y, side)
            for x in (-12, -12 + pitch)
            for y in (-12, -12 + pitch)
            for side in (-1, 1)
        }
        assert {
            (
                round(face["cylinder"]["origin"][0], 6),
                round(face["cylinder"]["origin"][1], 6),
                1 if face["centroid"][2] > 0 else -1,
            )
            for face in bores
        } == expected_stations
        assert all(
            face["area"] == pytest.approx(2 * pi * radius * (depth - blend))
            for face in bores
        )
        (unrelated,) = [
            face for face in cylinders if face["cylinder"]["radius"] == pytest.approx(2)
        ]
        assert unrelated["area"] == pytest.approx(2 * pi * 2 * 20)
        floors = [
            face
            for face in faces
            if abs(abs(face["centroid"][2]) - (10 - depth)) < 1e-6
            and face.get("plane_normal")
        ]
        assert len(floors) == 8
        assert all(face["area"] == pytest.approx(pi * radius**2) for face in floors)

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="mirrored_rims.py"))
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (fillet,) = [item for item in commands if item["command"] == "solid.fillet"]
        assert len(fillet["params"]["edges"]) == 8
        check(forge, backend, 8, 3, 24)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 8, 3, 24)
        for key, value, diameter, depth, pitch in (
            ("diameter_mm", 10, 10, 3, 24),
            ("depth_mm", 4, 10, 4, 24),
            ("pitch_mm", 28, 10, 4, 28),
            ("pitch_mm", 24, 10, 4, 24),
            ("depth_mm", 3, 10, 3, 24),
            ("diameter_mm", 8, 8, 3, 24),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(forge, backend, diameter, depth, pitch)
