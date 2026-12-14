"""Measure uniform and independent-axis Scale on curved primitive solids."""

import math

import pytest

from cbpf.ir import BoxIR, ConeIR, CylinderIR, ModelIR, ShapeIR, SphereIR, TorusIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR


@pytest.mark.parametrize("kind", ["cylinder", "sphere", "frustum", "torus"])
@pytest.mark.parametrize("uniform", [True, False])
def test_curved_scale_saved_replay(
    kind, uniform, native_case, native_session, native_query
):
    """Given: A displaced curved primitive and unrelated material.
    When: Apply scale and edit size, position and factor in the saved model.
    Then: Preserve independent affine bounds, determinant volume and identity.
    """
    output, command = native_case(f"curved_scale_{kind}_{uniform}")
    design = output / "model.sc"
    size = ParameterIR("size_mm", LiteralIR(6), "mm")
    position = ParameterIR("position_mm", LiteralIR(10), "mm")
    geometry = {
        "cylinder": CylinderIR(size, 8),
        "sphere": SphereIR(size),
        "frustum": ConeIR(size, 8, 2),
        "torus": TorusIR(size, 1.5),
    }[kind]
    stock = ShapeIR(geometry, position=(0, 3, 0), name="Stock")
    moved = ShapeIR(BodyMoveIR(stock, (position, 0, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(70, 0, 1), name="Sentinel")
    model = ModelIR((witness, moved))
    values = {"size_mm": 6, "position_mm": 10, "factor_n": 1.5}
    pivot = (2, -1, 1)

    def verify(backend, scaled=True):
        size, x, f = (values[key] for key in ("size_mm", "position_mm", "factor_n"))
        if kind == "cylinder":
            half = (size / 2, size / 2, 4)
            volume = math.pi * (size / 2) ** 2 * 8
        elif kind == "sphere":
            half = (size, size, size)
            volume = 4 * math.pi * size**3 / 3
        elif kind == "frustum":
            half = (size / 2, size / 2, 4)
            volume = math.pi * 8 * ((size / 2) ** 2 + size / 2 + 1) / 3
        else:
            half = (size + 1.5, size + 1.5, 1.5)
            volume = 2 * math.pi**2 * size * 1.5**2
        factors = ((f, f, f) if uniform else (f, 0.5, 2)) if scaled else (1, 1, 1)
        center = (x, 3, 0)
        expected_min = tuple(
            o + scale * (p - extent - o)
            for o, scale, p, extent in zip(pivot, factors, center, half, strict=True)
        )
        expected_max = tuple(
            o + scale * (p + extent - o)
            for o, scale, p, extent in zip(pivot, factors, center, half, strict=True)
        )
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(expected_min, abs=1e-5)
        assert body.maximum == pytest.approx(expected_max, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume * math.prod(factors), rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((69, -1, 0))
        assert sentinel.maximum == pytest.approx((71, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        if scaled:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == "Resize"

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        verify(backend, scaled=False)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        args = {"factor": "factor_n"} if uniform else {"factors": ["factor_n", 0.5, 2]}
        reply = native_query(
            backend,
            "solid.scale",
            {"bodies": ["Stock"], "origin": list(pivot), "name": "Resize", **args},
        )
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
            ("factor_n", 2),
            ("size_mm", 8),
            ("position_mm", 15),
            ("factor_n", 0.75),
            ("size_mm", 4),
            ("factor_n", 1),
            ("size_mm", 6),
            ("position_mm", 10),
            ("factor_n", 1.5),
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
