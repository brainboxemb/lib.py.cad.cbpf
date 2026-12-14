"""Research associative scale pivots on a previously rotated material source."""

import itertools
import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("vertex", [False, True])
@pytest.mark.parametrize("expression", [False, True])
def test_scale_associative_or_expression_pivot_capability(
    vertex, expression, native_case, native_session, native_query
):
    """Given: A displaced, rotated and dimensioned box.
    When: Scale about its centre or top vertex using an associative reference
    or explicit geometric expressions, then edit the source and reopen.
    Then: Associate the selected reference, or explicitly refuse unsupported
    coordinate expressions without changing the material.
    """
    output, command = native_case(f"scale_associative_{vertex}_{expression}")
    design = output / "model.sc"
    length = ParameterIR("length_mm", LiteralIR(6), "mm")
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(30), "deg")
    stock = ShapeIR(
        BoxIR(length, 4, height),
        position=(0, 3, 0),
        anchor="bottom",
        name="Stock",
    )
    moved = ShapeIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    rotated = ShapeIR(BodyRotateIR(moved, (0, 0, angle)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, rotated))
    values = {
        "length_mm": 6,
        "height_mm": 6,
        "position_mm": 10,
        "angle_deg": 30,
        "factor_n": 1.5,
    }

    def source_point(point):
        x, y, z = point
        angle = math.radians(values["angle_deg"])
        c, s = math.cos(angle), math.sin(angle)
        return (
            values["position_mm"] + c * x - s * y,
            3 + s * x + c * y,
            z,
        )

    def pivot():
        length, height = (values[key] for key in ("length_mm", "height_mm"))
        return (
            source_point((length / 2, 2, height))
            if vertex
            else source_point((0, 0, height / 2))
        )

    def verify(backend):
        length, height, factor = (
            values[key] for key in ("length_mm", "height_mm", "factor_n")
        )
        origin = pivot()
        factors = (factor, 0.5, 2)
        corners = [
            tuple(
                o + f * (p - o)
                for o, f, p in zip(origin, factors, source_point(point), strict=True)
            )
            for point in itertools.product(
                (-length / 2, length / 2), (-2, 2), (0, height)
            )
        ]
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(
            tuple(min(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.maximum == pytest.approx(
            tuple(max(p[i] for p in corners) for i in range(3)), abs=1e-5
        )
        assert body.volume_mm3 == pytest.approx(length * 4 * height * factor)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        row = native_query(backend, "timeline.inspect", {"feature": feature})
        assert row["id"] == feature and row["name"] == "Resize"

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        if expression:
            point = (
                [
                    "(position_mm + cos(angle_deg) * length_mm / 2 - sin(angle_deg) * 2 mm)",
                    "(3 mm + sin(angle_deg) * length_mm / 2 + cos(angle_deg) * 2 mm)",
                    "height_mm",
                ]
                if vertex
                else ["position_mm", 3, "height_mm / 2"]
            )
            args = {"origin": point}
        else:
            args = {"about": {"vertex": list(pivot())} if vertex else "centre"}
        params = {
            "bodies": ["Stock"],
            "factors": ["factor_n", 0.5, 2],
            "name": "Resize",
            **args,
        }
        if expression:
            # Measured capability gap in pinned 0.61.0, not a successful scale.
            before = backend.measure()
            owner_before = native_query(backend, "component.list", {})
            with pytest.raises(ForgeError, match="origin.*must be a point") as caught:
                native_query(backend, "solid.scale", params)
            assert caught.value.code == "BACKEND_COMMAND_FAILED"
            assert backend.measure() == before
            assert native_query(backend, "component.list", {}) == owner_before
            return
        reply = native_query(backend, "solid.scale", params)
        feature = reply["feature"]
        assert reply["changed_bodies"] == ["Stock"]
        assert not reply.get("created_bodies") and not reply.get("removed_bodies")
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("angle_deg", 65),
            ("length_mm", 9),
            ("height_mm", 8),
            ("position_mm", 15),
            ("factor_n", 0.75),
            ("angle_deg", -35),
            ("length_mm", 6),
            ("height_mm", 6),
            ("position_mm", 10),
            ("factor_n", 1.5),
            ("angle_deg", 30),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
