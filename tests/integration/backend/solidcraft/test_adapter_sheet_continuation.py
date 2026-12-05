"""Native sheet history from neutral intent with independent saved-edit geometry."""

import math

import pytest

from forge.ir import ModelIR, ShapeIR
from forge.ir.parameter import ParameterIR
from forge.ir.primitives2d.contour import LineSegmentIR
from forge.ir.primitives2d.open_chain import OpenChainIR
from forge.ir.scalar import LiteralIR, scale_scalar
from forge.ir.sheet_metal import (
    SheetBaseIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetRuleIR,
)
from forge.ir.sketch import Rectangle2DIR, SketchIR
from forge.shared.geometry import Plane


@pytest.mark.parametrize("line_kind", ["fixed", "sketch"])
@pytest.mark.verifies("VER-SC-SHEET-FOLD-EDIT", id="TEST-SC-SHEET-FOLD-EDIT")
def test_adapter_fold_saved_edits(line_kind, native_case, native_session, native_query):
    """Given: A rectangular sheet, a fixed left side and an exact fold line.
    When: Fold, reopen, edit angle and (for the sketch) line location and depth.
    Then: The formed body and independent flat and bend geometry follow the edits.
    """
    output, command = native_case(f"sheet_fold_{line_kind}_saved_edit")
    depth = ParameterIR("depth_mm", LiteralIR(40), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(90), "deg")
    x = ParameterIR("fold_x_mm", LiteralIR(20), "mm")
    source = _blank(depth if line_kind == "sketch" else 40)
    line = ((20, -20, 0), (20, 20, 0))
    if line_kind == "sketch":
        line = SketchIR(
            "Fold line",
            Plane.XY,
            (),
            open_chain=OpenChainIR(
                ((x, scale_scalar(depth, -0.5)), (x, scale_scalar(depth, 0.5))),
                (LineSegmentIR("fold_line"),),
            ),
        )
    model = ModelIR(
        (ShapeIR(SheetFoldIR(source, line, angle, (-30, 0, 0)), name="Sheet"),)
    )
    design = output / "model.sc"
    with native_session(output, command) as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "sheet.manage_rules" for c in commands) == 1
        assert not any(c["command"] == "solid.extrude" for c in commands)
        (fold,) = [c["params"] for c in commands if c["command"] == "sheet.fold"]
        assert fold["body"] == "Sheet"
        assert fold["angle"] == "angle_deg"
        if line_kind == "fixed":
            assert fold["points"] == [[20, -20, 0], [20, 20, 0]]
        else:
            assert isinstance(fold["sketch"], int) and fold["curve"]
            assert "points" not in fold
        _verify_fold(backend, native_query, 40, 20, 90)
        backend.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_fold(backend, native_query, 40, 20, 90)
        _edit(backend, native_query, "angle_deg", 75)
        _verify_fold(backend, native_query, 40, 20, 75)
        _edit(backend, native_query, "angle_deg", 90)
        if line_kind == "sketch":
            _edit(backend, native_query, "fold_x_mm", 15)
            _verify_fold(backend, native_query, 40, 15, 90)
            _edit(backend, native_query, "depth_mm", 60)
            _verify_fold(backend, native_query, 60, 15, 90)
            _edit(backend, native_query, "fold_x_mm", 20)
            _edit(backend, native_query, "depth_mm", 40)
        _verify_fold(backend, native_query, 40, 20, 90)
        backend.save(output / "edited.sc")


@pytest.mark.verifies("VER-SC-SHEET-EDGE-EDIT", id="TEST-SC-SHEET-EDGE-EDIT")
def test_adapter_edge_flange_saved_edits(native_case, native_session, native_query):
    """Given: A rectangular sheet and its full-width right edge.
    When: Add an edge flange, save, reopen, and edit height and angle.
    Then: Independent developed length, volume, formed bounds and bend agree.
    """
    output, command = native_case("sheet_edge_flange_saved_edit")
    height = ParameterIR("height_mm", LiteralIR(20), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(90), "deg")
    model = ModelIR(
        (
            ShapeIR(
                SheetEdgeFlangeIR(_blank(40), ((40, 0, 2),), height, angle),
                name="Sheet",
            ),
        )
    )
    design = output / "model.sc"
    with native_session(output, command) as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "sheet.manage_rules" for c in commands) == 1
        assert not any(c["command"] == "solid.extrude" for c in commands)
        base, edge = [c["params"] for c in commands if c["command"] == "sheet.flange"]
        assert base["rule"] == "Sheet Rule"
        assert edge == {
            "type": "edge",
            "edges": [[40, 0, 2]],
            "height": "height_mm",
            "angle": "angle_deg",
            "body": "Sheet",
        }
        _verify_edge(backend, native_query, 20, 90)
        backend.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_edge(backend, native_query, 20, 90)
        for parameter, value, h, a in (
            ("height_mm", 25, 25, 90),
            ("angle_deg", 75, 25, 75),
            ("angle_deg", 90, 25, 90),
            ("height_mm", 20, 20, 90),
        ):
            _edit(backend, native_query, parameter, value)
            _verify_edge(backend, native_query, h, a)
        backend.save(output / "edited.sc")


def _blank(depth):
    return ShapeIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, depth),)),
            SheetRuleIR("Sheet Rule", 2, 2),
        ),
        name="Sheet",
    )


def _edit(backend, query, name, value):
    unit = "deg" if name.endswith("_deg") else "mm"
    response = query(
        backend, "parameters.change", {"name": name, "expression": f"{value} {unit}"}
    )
    assert response["errors"] == [], name


def _verify_fold(backend, query, depth, x, angle):
    # The neutral arc replaces its developed length centered on the fold line.
    theta = math.radians(angle)
    allowance = 3 * theta
    tangent = x - allowance / 2
    leg = 40 - x - allowance / 2
    # The outer leg endpoint maximizes x; the inner endpoint is higher
    # by the vertical projection of the 2 mm thickness at an acute angle.
    maximum = (
        tangent + 4 * math.sin(theta) + leg * math.cos(theta),
        depth / 2,
        4 * (1 - math.cos(theta)) + leg * math.sin(theta) + 2 * math.cos(theta),
    )
    _verify(
        backend,
        query,
        depth,
        80,
        angle,
        (-40, -depth / 2, 0),
        maximum,
    )


def _verify_edge(backend, query, height, angle):
    # Inside position and outer height use the virtual outside sharp.
    theta = math.radians(angle)
    setback = 4 * math.tan(theta / 2)
    developed = 80 + height - 2 * setback + 3 * theta
    _verify(
        backend,
        query,
        40,
        developed,
        angle,
        (-40, -20, 0),
        (
            40 + height * math.cos(theta),
            20,
            height * math.sin(theta) + 2 * math.cos(theta),
        ),
    )


def _verify(backend, query, depth, developed, angle, minimum, maximum):
    (body,) = backend.measure()
    assert body.name == "Sheet" and body.closed
    assert body.volume_mm3 == pytest.approx(2 * depth * developed, rel=1e-6)
    assert body.minimum == pytest.approx(minimum, abs=1e-4)
    assert body.maximum == pytest.approx(maximum, abs=1e-4)
    measured = query(backend, "sheet.measure_body", {"body": "Sheet"})
    assert measured["thickness_mm"] == pytest.approx(2)
    assert measured["bend_radii_mm"] == pytest.approx([2])
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert flat["k_factor"] == pytest.approx(0.5)
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(
        sorted([depth, developed]), abs=1e-4
    )
    assert flat["flat_size_mm"][2] == pytest.approx(2)
    (bend,) = flat["bends"]
    assert abs(bend["angle_deg"]) == pytest.approx(angle)
    assert bend["radius"] == pytest.approx(2)
    assert bend["length"] == pytest.approx(depth)
    assert bend["allowance"] == pytest.approx(3 * math.radians(angle))
