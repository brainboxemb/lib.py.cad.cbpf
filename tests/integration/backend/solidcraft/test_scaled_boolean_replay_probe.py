"""Research scalar Scale as an exact consuming Boolean operand."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, ScaleIR


@pytest.mark.parametrize("scale_tool", [False, True])
def test_scaled_cut_operand_replay(
    scale_tool, native_case, native_session, native_query
):
    """Given: A scaled target or tool, an ordinary cutting box and a witness.
    When: Bind a consuming native cut and vary the intersection and scale.
    Then: Preserve material geometry, exact ownership and saved feature identities.
    """
    output, command = native_case(f"scaled_cut_{scale_tool}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(8), "mm")
    position = ParameterIR("position_mm", LiteralIR(8), "mm")
    factor = ParameterIR("factor_n", LiteralIR(1), "")
    stock = ShapeIR(BoxIR(20, 12, height), anchor="bottom", name="Stock")
    tool = ShapeIR(BoxIR(6, 4, 6), position=(0, 0, 5), anchor="bottom", name="Cutter")
    tool = ShapeIR(BodyMoveIR(tool, (position, 0, 0)), name="Cutter")
    if scale_tool:
        tool = ShapeIR(ScaleIR(tool, (factor, 1, 1), (1, 0, 0)), name="Cutter")
    else:
        stock = ShapeIR(ScaleIR(stock, (factor, 1, 1), (1, 0, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, stock, tool))
    values = {"height_mm": 8, "position_mm": 8, "factor_n": 1}

    def verify(backend):
        h, x, f = (values[key] for key in ("height_mm", "position_mm", "factor_n"))
        stock_lo, stock_hi = (-10, 10) if scale_tool else (1 - 11 * f, 1 + 9 * f)
        tool_lo, tool_hi = (
            (1 + (x - 4) * f, 1 + (x + 2) * f) if scale_tool else (x - 3, x + 3)
        )
        overlap = min(stock_hi, tool_hi) - max(stock_lo, tool_lo)
        assert overlap > 0
        expected = (stock_hi - stock_lo) * 12 * h - overlap * 4 * (h - 5)
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx((stock_lo, -6, 0), abs=1e-5)
        assert body.maximum == pytest.approx((stock_hi, 6, h), abs=1e-5)
        assert body.volume_mm3 == pytest.approx(expected, rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert set(result.created_bodies) == {"Stock", "Cutter", "Sentinel"}
        response = native_query(
            backend,
            "solid.combine",
            {
                "operation": "cut",
                "target": "Stock",
                "tools": ["Cutter"],
                "keep_tools": False,
            },
        )
        cut = response["feature"]
        assert type(cut) is int and cut not in result.created_features
        assert response["removed_bodies"] == ["Cutter"]
        assert not response["created_bodies"]
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in (*result.created_features, cut)
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("factor_n", 0.75),
            ("height_mm", 9),
            ("position_mm", 7),
            ("factor_n", 2),
            ("position_mm", 8),
            ("factor_n", 1.5),
            ("height_mm", 8),
            ("factor_n", 1),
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


@pytest.mark.parametrize("operation", ["join", "intersect"])
@pytest.mark.parametrize("scale_tool", [False, True])
def test_scaled_overlap_operand_replay(
    operation, scale_tool, native_case, native_session, native_query
):
    """Given: Two intersecting boxes, one scaled about a fixed point.
    When: Apply a consuming join or intersection and edit the operands.
    Then: Preserve the connected result, exact geometry and unrelated witness.
    """
    output, command = native_case(f"scaled_{operation}_{scale_tool}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(8), "mm")
    position = ParameterIR("position_mm", LiteralIR(8), "mm")
    factor = ParameterIR("factor_n", LiteralIR(1), "")
    stock = ShapeIR(BoxIR(20, 12, height), anchor="bottom", name="Stock")
    tool = ShapeIR(BoxIR(6, 4, 6), position=(0, 0, 5), anchor="bottom", name="Cutter")
    tool = ShapeIR(BodyMoveIR(tool, (position, 0, 0)), name="Cutter")
    if scale_tool:
        tool = ShapeIR(ScaleIR(tool, (factor, 1, 1), (1, 0, 0)), name="Cutter")
    else:
        stock = ShapeIR(ScaleIR(stock, (factor, 1, 1), (1, 0, 0)), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, stock, tool))
    values = {"height_mm": 8, "position_mm": 8, "factor_n": 1}

    def verify(backend):
        h, x, f = (values[key] for key in ("height_mm", "position_mm", "factor_n"))
        stock_lo, stock_hi = (-10, 10) if scale_tool else (1 - 11 * f, 1 + 9 * f)
        tool_lo, tool_hi = (
            (1 + (x - 4) * f, 1 + (x + 2) * f) if scale_tool else (x - 3, x + 3)
        )
        overlap_lo, overlap_hi = max(stock_lo, tool_lo), min(stock_hi, tool_hi)
        assert overlap_hi > overlap_lo and 5 < h < 11
        common = (overlap_hi - overlap_lo) * 4 * (h - 5)
        if operation == "join":
            lo, hi = (
                (min(stock_lo, tool_lo), -6, 0),
                (max(stock_hi, tool_hi), 6, 11),
            )
            volume = (stock_hi - stock_lo) * 12 * h + (tool_hi - tool_lo) * 24 - common
        else:
            lo, hi = (overlap_lo, -2, 5), (overlap_hi, 2, h)
            volume = common
        measured = {body.name: body for body in backend.measure()}
        assert set(measured) == {"Stock", "Sentinel"}
        body = measured["Stock"]
        assert body.closed
        assert body.minimum == pytest.approx(lo, abs=1e-5)
        assert body.maximum == pytest.approx(hi, abs=1e-5)
        assert body.volume_mm3 == pytest.approx(volume, rel=1e-6)
        sentinel = measured["Sentinel"]
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1 and set(nodes[0]["bodies"]) == set(measured)
        for feature, name in features:
            row = native_query(backend, "timeline.inspect", {"feature": feature})
            assert row["id"] == feature and row["name"] == name

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        assert set(result.created_bodies) == {"Stock", "Cutter", "Sentinel"}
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
        assert type(identity) is int and identity not in result.created_features
        assert response["removed_bodies"] == ["Cutter"]
        assert not response["created_bodies"]
        features = [
            (
                feature,
                native_query(backend, "timeline.inspect", {"feature": feature})["name"],
            )
            for feature in (*result.created_features, identity)
        ]
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("factor_n", 0.75),
            ("height_mm", 9),
            ("position_mm", 7),
            ("factor_n", 2),
            ("position_mm", 8),
            ("factor_n", 1.5),
            ("height_mm", 8),
            ("factor_n", 1),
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


@pytest.mark.parametrize("operation", ["cut", "intersect", "join"])
def test_scaled_operand_disjoint_membership(
    operation, native_case, native_session, native_query
):
    """Given: A stock and scaled cutter with initially overlapping material.
    When: Increase scale until the cutter no longer intersects the stock.
    Then: Test the geometric set result and restoration, not a fixed body count.
    """
    output, command = native_case(f"scaled_disjoint_{operation}")
    design = output / "model.sc"
    factor = ParameterIR("factor_n", LiteralIR(1), "")
    stock = ShapeIR(BoxIR(20, 12, 8), anchor="bottom", name="Stock")
    tool = ShapeIR(BoxIR(6, 4, 6), position=(8, 0, 5), anchor="bottom", name="Cutter")
    tool = ShapeIR(ScaleIR(tool, (factor, 1, 1), (1, 0, 0)), name="Cutter")
    witness = ShapeIR(BoxIR(2, 2, 2), position=(50, 0, 1), name="Sentinel")
    model = ModelIR((witness, stock, tool))

    def verify(backend, f):
        tool_lo, tool_hi = 1 + 4 * f, 1 + 10 * f
        overlap = max(0, min(10, tool_hi) - max(-10, tool_lo))
        common = overlap * 4 * 3
        expected = []
        if operation == "cut":
            expected = [((-10, -6, 0), (10, 6, 8), 1920 - common)]
        elif operation == "join":
            if overlap:
                expected = [
                    (
                        (-10, -6, 0),
                        (max(10, tool_hi), 6, 11),
                        1920 + (tool_hi - tool_lo) * 24 - common,
                    )
                ]
            else:
                expected = [
                    ((-10, -6, 0), (10, 6, 8), 1920),
                    ((tool_lo, -2, 5), (tool_hi, 2, 11), (tool_hi - tool_lo) * 24),
                ]
        elif overlap:
            expected = [((tool_lo, -2, 5), (10, 2, 8), common)]
        measured = {body.name: body for body in backend.measure()}
        sentinel = measured.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(8)
        assert sentinel.minimum == pytest.approx((49, -1, 0))
        assert sentinel.maximum == pytest.approx((51, 1, 2))
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(
            sorted(measured.values(), key=lambda item: item.minimum),
            sorted(expected),
            strict=True,
        ):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        nodes = native_query(backend, "component.list", {})["components"]
        assert len(nodes) == 1
        assert set(nodes[0]["bodies"]) == {*measured, "Sentinel"}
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
        for factor_value in (3, 1):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "factor_n", "expression": factor_value},
            )
            assert edit["errors"] == [], (operation, edit)
            verify(backend, factor_value)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, factor_value)
