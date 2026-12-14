"""Research associative scale pivots separately from dynamic body selection."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("pivot_kind", ["centre", "vertex"])
def test_fixed_scale_follows_associative_pivot(
    pivot_kind, native_case, native_session, native_query
):
    """Given: Two stable bodies with unequal sizes and an independent witness.
    When: Scale about their bounding-box centre or an original top vertex.
    Then: Recompute the exact pivot and material bounds after saved edits.
    """
    output, command = native_case(f"scale_pivot_{pivot_kind}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    width = ParameterIR("width_mm", LiteralIR(4), "mm")
    a = ShapeIR(BoxIR(6, 4, height), position=(10, 5, 0), anchor="bottom", name="A")
    b = ShapeIR(
        BoxIR(width, 2, height), position=(30, -5, 0), anchor="bottom", name="B"
    )
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 100, 1), name="Sentinel")
    model = ModelIR((a, b, witness))
    values = {"height_mm": 6, "width_mm": 4, "factor_n": 1.5}
    feature = None

    def verify(backend):
        h, w, factor = (values[key] for key in ("height_mm", "width_mm", "factor_n"))
        pivot = (
            ((7 + 30 + w / 2) / 2, 0.5, h / 2)
            if pivot_kind == "centre"
            else (13, 7, h)
        )

        def transform(point):
            return tuple(
                base + factor * (coord - base)
                for coord, base in zip(point, pivot, strict=True)
            )

        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"A", "B", "Sentinel"}
        for name, lo, hi, volume in (
            ("A", (7, 3, 0), (13, 7, h), 24 * h),
            ("B", (30 - w / 2, -6, 0), (30 + w / 2, -4, h), 2 * w * h),
        ):
            body = measured[name]
            assert body.closed
            assert body.minimum == pytest.approx(transform(lo), abs=1e-5)
            assert body.maximum == pytest.approx(transform(hi), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume * factor**3)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((99, 99, 0))
        assert sentinel.maximum == pytest.approx((101, 101, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == set(measured)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "Resize"
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        native_query(
            backend,
            "parameters.add",
            {"name": "factor_n", "expression": 1.5, "unit": ""},
        )
        reply = native_query(
            backend,
            "solid.scale",
            {
                "bodies": ["A", "B"],
                "factor": "factor_n",
                "about": "centre" if pivot_kind == "centre" else {"vertex": [13, 7, 6]},
                "name": "Resize",
            },
        )
        feature = reply["feature"]
        assert type(feature) is int
        assert set(reply["changed_bodies"]) == {"A", "B"}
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
            ("height_mm", 9),
            ("width_mm", 8),
            ("factor_n", 0.5),
            ("width_mm", 4),
            ("height_mm", 6),
            ("factor_n", 1.5),
        ):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": key, "expression": value},
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
