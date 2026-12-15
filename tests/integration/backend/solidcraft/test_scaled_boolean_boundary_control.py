"""Measure disconnected material and explicit intersection recovery separately."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import ScaleIR


@pytest.mark.parametrize("operation", ["join", "intersect"])
def test_scaled_boundary_control(operation, native_case, native_session, native_query):
    """Given: Two intersecting boxes and a scaled tool.
    When: Edit the scale through loss of overlap and restore overlap.
    Then: Measure disconnected shells or explicit intersection error and recovery.
    """
    output, command = native_case(f"scaled_boundary_control_{operation}")
    design = output / "model.sc"
    factor = ParameterIR("factor_n", LiteralIR(1), "")
    stock = ShapeIR(BoxIR(20, 12, 8), anchor="bottom", name="Stock")
    tool = ShapeIR(BoxIR(6, 4, 6), position=(8, 0, 5), anchor="bottom", name="Cutter")
    tool = ShapeIR(ScaleIR(tool, (factor, 1, 1), (1, 0, 0)), name="Cutter")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, stock, tool))

    def verify(backend, f):
        lo, hi = 1 + 4 * f, 1 + 10 * f
        overlap = max(0, 10 - lo)
        common = 12 * overlap
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body, sentinel = measured["Stock"], measured["Sentinel"]
        assert body.closed and sentinel.closed
        assert sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        if operation == "join":
            assert body.volume_mm3 == pytest.approx(1920 + (hi - lo) * 24 - common)
            assert body.minimum == pytest.approx((-10, -6, 0))
            assert body.maximum == pytest.approx((max(10, hi), 6, 11))
            measurement = native_query(
                backend, "inspect.measure", {"bodies": ["Stock"]}
            )
            row = next(
                item for item in measurement["bodies"] if item["name"] == "Stock"
            )
            assert row["kernel"]["shells"] == (2 if overlap == 0 else 1)
            points = [[0, 0, 4], [(lo + hi) / 2, 0, 10], [0, 0, 10]]
            expected = ["inside", "inside", "outside"]
            if overlap == 0:
                points.append([(10 + lo) / 2, 0, 6])
                expected.append("outside")
            classes = native_query(
                backend, "inspect.classify_points", {"body": "Stock", "points": points}
            )
            assert [item["class"] for item in classes["results"]] == expected
        else:
            assert overlap > 0
            assert body.volume_mm3 == pytest.approx(common)
            assert body.minimum == pytest.approx((lo, -2, 5))
            assert body.maximum == pytest.approx((10, 2, 8))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        row = native_query(backend, "timeline.inspect", {"feature": identity})
        assert row["id"] == identity and row["name"] == name

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        response = native_query(
            backend,
            "solid.combine",
            {
                "operation": operation,
                "target": "Stock",
                "tools": ["Cutter"],
                "keep_tools": False,
            },
        )
        identity = response["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        verify(backend, 1)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 1)
        edit = native_query(
            backend, "parameters.change", {"name": "factor_n", "expression": 3}
        )
        if operation == "join":
            assert edit["errors"] == [], edit
            verify(backend, 3)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, 3)
        else:
            assert "intersection is empty" in str(edit["errors"]).lower(), edit
        for f in (1.5, 1):
            edit = native_query(
                backend, "parameters.change", {"name": "factor_n", "expression": f}
            )
            assert edit["errors"] == [], edit
            verify(backend, f)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, f)
