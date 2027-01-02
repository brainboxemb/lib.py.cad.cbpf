"""Measure positioned applied extrusion mirrors and saved parameter edits."""

from math import pi

import pytest

from cbpf import Box, Circle2D, Parameter, Plane, Sketch
from cbpf.ir import ModelIR


@pytest.mark.verifies(
    "VER-EXTRUDE-POSITIONED-REPEAT-GEOMETRY",
    id="TEST-EXTRUDE-POSITIONED-REPEAT-GEOMETRY",
)
@pytest.mark.parametrize("operation", ["join", "cut"])
@pytest.mark.parametrize("positioned_sketch", [False, True])
def test_positioned_applied_extrusion_mirror(
    operation, positioned_sketch, native_case, forge_session, native_query
):
    """Given: A half-embedded circle with a finite offset and length.
    When: Apply and mirror it, then edit its saved parameters.
    Then: Both cylindrical walls follow the offset, length and diameter.
    """
    diameter = Parameter("diameter_mm", 4)
    offset = Parameter("offset_mm", 12)
    length = Parameter("length_mm", 5)
    stock = Box(40, 60, 40, name="Stock")
    with Sketch(
        "Detail", plane=Plane.XZ, offset=offset if positioned_sketch else 0
    ) as sketch:
        Circle2D(d=diameter).move(x=-20)
    tool = sketch.extrude(length, start_offset=0 if positioned_sketch else offset)
    body = stock + tool if operation == "join" else stock - tool
    model = body.mirror(Plane.XZ, source=tool)
    output, command = native_case(f"positioned_repeat_{operation}_{positioned_sketch}")
    design = output / "model.sc"

    def check(forge, backend, d, offset, length):
        (body,) = forge.measure()
        radius = d / 2
        sign = 1 if operation == "join" else -1
        left = -20 - radius if operation == "join" else -20
        assert body.name == "Stock" and body.closed
        assert body.minimum == pytest.approx((left, -30, -20), abs=1e-6)
        assert body.maximum == pytest.approx((20, 30, 20), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(
            96000 + sign * pi * radius**2 * length, abs=1e-5, rel=0
        )
        faces = native_query(backend, "model.faces", {"body": "Stock"})["faces"]
        cylinders = [face for face in faces if face.get("cylinder")]
        groups = {-1: [], 1: []}
        for face in cylinders:
            axis = face["cylinder"]
            assert axis["radius"] == pytest.approx(radius)
            assert axis["origin"][0] == pytest.approx(-20)
            assert axis["origin"][2] == pytest.approx(0)
            assert abs(axis["axis"][1]) == pytest.approx(1)
            station = 1 if face["centroid"][1] > 0 else -1
            assert face["centroid"][1] == pytest.approx(
                station * (offset + length / 2), abs=1e-5
            )
            groups[station].append(face)
        for group in groups.values():
            assert group
            assert sum(face["area"] for face in group) == pytest.approx(
                pi * radius * length, abs=1e-5
            )

    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((model.to_ir(),)))
        assert result.created_bodies == ("Stock",)
        commands = [c.to_dict() for c in backend.last_commands]
        (extrusion,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        assert extrusion["operation"] == operation
        assert extrusion["targets"] == ["Stock"]
        assert not any(c["command"] == "solid.combine" for c in commands)
        if not positioned_sketch:
            assert extrusion["start_offset"] == "offset_mm"
        check(forge, backend, 4, 12, 5)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        check(forge, backend, 4, 12, 5)
        for key, value, d, offset, length in (
            ("offset_mm", 15, 4, 15, 5),
            ("length_mm", 7, 4, 15, 7),
            ("diameter_mm", 6, 6, 15, 7),
            ("diameter_mm", 4, 4, 15, 7),
            ("length_mm", 5, 4, 15, 5),
            ("offset_mm", 12, 4, 12, 5),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == []
            check(forge, backend, d, offset, length)
