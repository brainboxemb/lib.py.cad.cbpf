"""Verify the complete detached sketch joins to one existing body."""

from math import pi

import pytest

from cbpf.ir import BoxIR, ExtrudeIR, ModelIR, Shape3DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sketch import Circle2DIR
from cbpf.shared.geometry import Direction, Plane


@pytest.mark.verifies(
    "VER-EXTRUDE-DETACHED-JOIN-GEOMETRY", id="TEST-EXTRUDE-DETACHED-JOIN-GEOMETRY"
)
def test_symmetric_rib_join(native_case, native_session, native_query):
    """Given: Three half-embedded circles on the central XZ plane.
    When: Join the complete sketch once, save, reopen and edit.
    Then: One closed receiver keeps all three ribs and independent dimensions.
    """
    output, command = native_case("detached_symmetric_rib_join")
    diameter = ParameterIR("diameter_mm", LiteralIR(4), "mm")
    length = ParameterIR("length_mm", LiteralIR(40), "mm")
    stock = Shape3DIR(BoxIR(40, 60, 30), name="Stock")
    sketch = SketchIR(
        "Ribs", Plane.XZ, tuple(Circle2DIR(diameter, (-20, z)) for z in (-8, 0, 8))
    )
    tool = Shape3DIR(ExtrudeIR(sketch, length, Direction.BOTH))
    model = ModelIR((Shape3DIR(BooleanIR(stock, tool, "join")),))

    def verify(backend, d, length):
        (body,) = backend.measure()
        r = d / 2
        assert body.name == "Stock" and body.closed
        assert body.minimum == pytest.approx((-20 - r, -30, -15), abs=1e-6)
        assert body.maximum == pytest.approx((20, 30, 15), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(
            72000 + 3 * pi * r * r * length / 2, abs=1e-5, rel=0
        )
        faces = native_query(backend, "model.faces", {"body": "Stock"})["faces"]
        cylinders = [f for f in faces if f.get("cylinder")]
        assert len(cylinders) == 3
        assert sorted(f["cylinder"]["origin"][2] for f in cylinders) == [-8, 0, 8]
        for face in cylinders:
            assert face["cylinder"]["radius"] == pytest.approx(r)
            assert face["cylinder"]["origin"][0] == pytest.approx(-20)
            assert face["area"] == pytest.approx(pi * r * length, abs=1e-5)
            assert face["centroid"][1] == pytest.approx(0, abs=1e-4)

    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        assert backend.execute(model).created_bodies == ("Stock",)
        commands = [c.to_dict() for c in backend.last_commands]
        (extrusion,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        assert extrusion["operation"] == "join"
        assert extrusion["direction"] == "symmetric"
        assert extrusion["targets"] == ["Stock"]
        assert extrusion["distance"] == "length_mm"
        assert not any(c["command"] == "solid.combine" for c in commands)
        verify(backend, 4, 40)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 4, 40)
        for name, value, d, length in (
            ("diameter_mm", 6, 6, 40),
            ("length_mm", 48, 6, 48),
            ("diameter_mm", 4, 4, 48),
            ("length_mm", 40, 4, 40),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            verify(backend, d, length)
