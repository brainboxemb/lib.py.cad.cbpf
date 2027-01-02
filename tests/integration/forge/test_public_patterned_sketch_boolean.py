"""Verify a complete patterned sketch applied to one existing body."""

from math import pi

import pytest

from cbpf import Axis, Box, Circle2D, Direction, Parameter, Plane, Sketch
from cbpf.ir import ModelIR


@pytest.mark.verifies(
    "VER-EXTRUDE-PATTERNED-GEOMETRY", id="TEST-EXTRUDE-PATTERNED-GEOMETRY"
)
@pytest.mark.parametrize("operation", ["join", "cut"])
def test_patterned_symmetric_extrusion(
    operation, native_case, forge_session, native_query
):
    """Given: A half-embedded circle and its two linked sketch copies.
    When: Apply one symmetric extrusion and edit the saved dimensions.
    Then: All three regions follow the diameter, pitch and length.
    """
    diameter = Parameter("diameter_mm", 4)
    length = Parameter("length_mm", 40)
    pitch = Parameter("pitch_mm", 8)
    stock = Box(40, 60, 40, name="Stock")
    with Sketch("Ribs", plane=Plane.XZ) as sketch:
        seed = Circle2D(d=diameter).move(x=-20, y=-pitch)
        sketch.linear_pattern(seed, count=3, spacing=pitch, direction=Axis.Y)
    tool = sketch.extrude(length, dir=Direction.BOTH)
    body = stock + tool if operation == "join" else stock - tool
    output, command = native_case(f"patterned_symmetric_{operation}")
    design = output / "model.sc"

    def check(forge, backend, d, length, pitch):
        (body,) = forge.measure()
        r = d / 2
        sign = 1 if operation == "join" else -1
        left = -20 - r if operation == "join" else -20
        assert body.name == "Stock" and body.closed
        assert body.minimum == pytest.approx((left, -30, -20), abs=1e-6)
        assert body.maximum == pytest.approx((20, 30, 20), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(
            96000 + sign * 3 * pi * r * r * length / 2, abs=1e-5, rel=0
        )
        faces = native_query(backend, "model.faces", {"body": "Stock"})["faces"]
        cylinders = [face for face in faces if face.get("cylinder")]
        # The cut may split a half-cylinder at its surface seam.
        # Check the three geometric walls, not the number of face records.
        groups = {-pitch: [], 0: [], pitch: []}
        for face in cylinders:
            axis = face["cylinder"]
            assert axis["radius"] == pytest.approx(r)
            assert axis["origin"][0] == pytest.approx(-20)
            assert abs(axis["axis"][1]) == pytest.approx(1)
            assert face["centroid"][1] == pytest.approx(0, abs=1e-4)
            (station,) = [z for z in groups if axis["origin"][2] == pytest.approx(z)]
            groups[station].append(face)
        for faces_at_station in groups.values():
            assert faces_at_station
            assert sum(face["area"] for face in faces_at_station) == pytest.approx(
                pi * r * length, abs=1e-5
            )

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert result.created_bodies == ("Stock",)
        commands = [c.to_dict() for c in backend.last_commands]
        (extrusion,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        assert extrusion["operation"] == operation
        assert extrusion["targets"] == ["Stock"]
        assert extrusion["direction"] == "symmetric"
        assert extrusion["profiles"] == "all"
        assert not any(c["command"] == "solid.combine" for c in commands)
        check(forge, backend, 4, 40, 8)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 4, 40, 8)
        for key, value, d, length, pitch in (
            ("diameter_mm", 6, 6, 40, 8),
            ("length_mm", 48, 6, 48, 8),
            ("pitch_mm", 10, 6, 48, 10),
            ("pitch_mm", 8, 6, 48, 8),
            ("length_mm", 40, 6, 40, 8),
            ("diameter_mm", 4, 4, 40, 8),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(forge, backend, d, length, pitch)
