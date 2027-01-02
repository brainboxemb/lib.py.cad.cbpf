"""Verify the exposed rims of named pad and patterned rib joins."""

from math import pi

import pytest


@pytest.mark.verifies("VER-JOINED-RIM-GEOMETRY", id="TEST-JOINED-RIM-GEOMETRY")
def test_named_joined_extrusion_rims(native_case, forge_session, native_query):
    """Given: A plate with a named pad and three named patterned ribs.
    When: Round the exposed ends, reopen and edit the rib dimensions.
    Then: Keep the attachment boundary and receiver unchanged.
    """
    output, command = native_case("named_joined_extrusion_rims")
    source = """
from cbpf import Axis, Box, Circle2D, Direction, Edges, Faces, Plane, Sketch, feature

diameter_mm = 6
pitch_mm = 8
length_mm = 30
plate = Box(60, 50, 40, name="Plate")
with Sketch("Pad profile", plane=Plane.XY, offset=20) as pad:
    Circle2D(d=12)
pad_tool = pad.extrude(4)
with feature("Pad"):
    body = plate + pad_tool
with Sketch("Rib profiles", plane=Plane.XZ) as ribs:
    seed = Circle2D(d=diameter_mm).move(x=-30, y=-8)
    ribs.linear_pattern(seed, count=3, spacing=pitch_mm, direction=Axis.Y)
rib_tool = ribs.extrude(length_mm, dir=Direction.BOTH)
with feature("Ribs"):
    body = body + rib_tool
body = body.fillet(0.5, edges=Edges.from_operation("Pad", faces=(Faces.TOP,)))
model = body.fillet(
    0.5,
    edges=Edges.from_operation("Ribs", faces=(Faces.FRONT, Faces.BACK)),
    tangent_chain=False,
)
"""
    design = output / "model.sc"

    def check(forge, backend, diameter, pitch, length):
        radius = diameter / 2
        blend = 0.5
        area = blend**2 * (1 - pi / 4)
        moment = blend**3 * (5 / 6 - pi / 4)
        pad_loss = 2 * pi * (6 * area - moment)
        rib_loss = 6 * pi * (radius * area - moment)
        expected = 120000 + pi * 36 * 4 + 3 * pi * radius**2 * length / 2
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-30 - radius, -25, -20))
        assert body.maximum == pytest.approx((30, 25, 24))
        assert body.volume_mm3 == pytest.approx(
            expected - pad_loss - rib_loss, abs=1e-4, rel=0
        )
        faces = native_query(backend, "model.faces", {"body": "Plate"})["faces"]
        cylinders = [
            face
            for face in faces
            if face.get("cylinder")
            and face["cylinder"]["radius"] == pytest.approx(radius)
        ]
        assert len(cylinders) == 3
        assert sorted(
            round(face["cylinder"]["origin"][2], 6) for face in cylinders
        ) == pytest.approx([-8, -8 + pitch, -8 + 2 * pitch])
        assert all(
            face["area"] == pytest.approx(pi * radius * (length - 2 * blend))
            for face in cylinders
        )
        caps = [
            face
            for face in faces
            if face.get("plane_normal")
            and abs(abs(face["centroid"][1]) - length / 2) < 1e-6
        ]
        assert len(caps) == 6
        assert all(
            face["area"] == pytest.approx(pi * (radius - blend) ** 2 / 2)
            for face in caps
        )

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="joined_rims.py"))
        assert result.created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        fillets = [item for item in commands if item["command"] == "solid.fillet"]
        assert [len(item["params"]["edges"]) for item in fillets] == [1, 6]
        check(forge, backend, 6, 8, 30)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 6, 8, 30)
        for key, value, diameter, pitch, length in (
            ("diameter_mm", 7, 7, 8, 30),
            ("pitch_mm", 9, 7, 9, 30),
            ("length_mm", 34, 7, 9, 34),
            ("length_mm", 30, 7, 9, 30),
            ("pitch_mm", 8, 7, 8, 30),
            ("diameter_mm", 6, 6, 8, 30),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(forge, backend, diameter, pitch, length)
