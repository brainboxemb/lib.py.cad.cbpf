"""Native sheet history from neutral intent with independent saved-edit geometry."""

import json
import math

import pytest

from cbpf.ir import ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.configuration import ConfigurationIR, SuppressionSwitchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives2d.path import (
    LineSegmentIR,
    PathIR,
    PathVertexIR,
    TangentArcSegmentIR,
)
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.primitives3d.hole import CounterboreIR, Depth, HoleIR
from cbpf.ir.scalar import LiteralIR, scale_scalar
from cbpf.ir.shape import BodyPatternIR, BodyRotateIR, BooleanIR, Move3DIR
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    SheetRuleIR,
)
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR, StraightSlot2DIR
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.geometry import Anchor, Axis, Edges, Plane


@pytest.mark.verifies(
    "VER-CONFIG-SC-SHEET-PATTERN-SWITCH", id="TEST-CONFIG-SC-SHEET-PATTERN-SWITCH"
)
def test_adapter_sheet_pattern_suppression_saved_edits(
    native_case, native_session, native_query
):
    """Given: A folded sheet with a physical cut and its dependent pattern.
    When: Switch both via ordinary length edits, save absent and reopen.
    Then: The entire group disappears and returns with the same native IDs.
    """
    output, command = native_case("sheet_pattern_suppression_saved_edits")
    depth = ParameterIR("depth_mm", LiteralIR(120), "mm")
    openings = SketchIR(
        "Optional openings",
        Plane.XY,
        (Circle2DIR(4, (-15, 35)), Circle2DIR(4, (-5, 35))),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(_blank(depth), Shape3DIR(ExtrudeIR(openings, -4)), "cut"))
    repeated = Shape3DIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (1, 2),
            (10, 10),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    line = SketchIR(
        "Fold line",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((20, scale_scalar(depth, -0.5))),
                    PathVertexIR((20, scale_scalar(depth, 0.5))),
                ),
                (LineSegmentIR("fold_line"),),
                closed=False,
            ),
        ),
    )
    folded = Shape3DIR(SheetFoldIR(repeated, line, 90, (-30, 0, 0)), name="Sheet")
    design = output / "absent.sc"
    query = native_query
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((folded,)))
        commands = [c.to_dict() for c in backend.last_commands]
        (pattern,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        (seed_name,) = pattern["features"]
        seed = query(backend, "timeline.inspect", {"feature": seed_name})["id"]
        # The final two physical operations are the pattern and the fold.
        pattern_id = executed.created_features[-2]
        pattern_name = query(backend, "timeline.inspect", {"feature": pattern_id})[
            "name"
        ]
        assert pattern_id != seed and pattern_name != seed_name
        targets = {seed: seed_name, pattern_id: pattern_name}
        _verify_optional_sheet_group(backend, query, 120, True)
        rules = _install_optional_sheet_rules(backend, query, targets)
        _switch_optional_sheet_group(backend, query, targets, 50, False)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(design)})
        table = query(backend, "config.table", {})
        assert {rule["id"] for rule in table["rules"]} == {rule["id"] for rule in rules}
        assert all(rule["enabled"] for rule in table["rules"])
        _verify_optional_sheet_group(backend, query, 50, False)
        for depth_value, present in ((100, True), (50, False), (120, True)):
            _switch_optional_sheet_group(backend, query, targets, depth_value, present)
        backend.save(output / "restored.sc")


@pytest.mark.verifies(
    "VER-CONFIG-SC-SHEET-INITIAL-ABSENT", id="TEST-CONFIG-SC-SHEET-INITIAL-ABSENT"
)
def test_adapter_sheet_pattern_initial_absence(
    native_case, native_session, native_query
):
    """Given: A short flat sheet and a cut wholly outside its initial stock.
    When: Insert both native recorded operations suppressed from creation.
    Then: The first saved short sheet has no cuts and later edits restore both.
    """
    output, command = native_case("sheet_pattern_initial_absence")
    depth = ParameterIR("depth_mm", LiteralIR(50), "mm")
    query = native_query
    design = output / "short.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((_blank(depth),)))
        sketch = query(
            backend,
            "sketch.create",
            {"plane": "XY", "offset": 2, "name": "Optional opening"},
        )["sketch"]
        query(
            backend,
            "sketch.circle.center",
            {"center": [-15, 35], "diameter": 4},
        )
        query(
            backend,
            "sketch.circle.center",
            {"center": [-5, 35], "diameter": 4},
        )
        query(backend, "sketch.finish", {})
        # Native timeline.add accepts recorded features with their initial
        # suppression flag. Neither operation is first built on longer stock.
        seed = query(
            backend,
            "timeline.add",
            {
                "feature": {
                    "type": "extrude",
                    "name": "Optional cut",
                    "suppressed": True,
                    "sketch": sketch,
                    "profiles": {"type": "all"},
                    "extent": {"distance": "4 mm", "direction": "negative"},
                    "operation": "cut",
                    "targets": ["Sheet"],
                }
            },
        )
        assert seed["error"] is None
        pattern = query(
            backend,
            "timeline.add",
            {
                "feature": {
                    "type": "pattern",
                    "name": "Optional pattern",
                    "suppressed": True,
                    "features": [seed["feature"]],
                    "pattern": {
                        "type": "rectangular",
                        "dir1": [0, 1, 0],
                        "count1": "2",
                        "spacing1": "10 mm",
                    },
                }
            },
        )
        assert pattern["error"] is None
        targets = {seed["feature"]: seed["name"], pattern["feature"]: pattern["name"]}
        assert len(targets) == 2
        _install_optional_sheet_rules(backend, query, targets)
        for identity in targets:
            observed = query(backend, "timeline.inspect", {"feature": identity})
            assert observed["suppressed"] is True
            assert observed["error"] is None
        _verify_optional_sheet_group(backend, query, 50, False, folded=False)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(design)})
        _verify_optional_sheet_group(backend, query, 50, False, folded=False)
        for value, present in ((120, True), (50, False)):
            _switch_optional_sheet_group(
                backend, query, targets, value, present, folded=False
            )
        backend.save(output / "restored.sc")


def _install_optional_sheet_rules(backend, query, targets):
    query(
        backend,
        "config.configure",
        {"params": ["depth_mm"], "features": list(targets.values())},
    )
    rules = [
        {
            "id": f"switch_{identity}_{operator}",
            "name": f"Switch {identity} {operator}",
            "enabled": True,
            "condition": {
                "type": "parameter",
                "parameter": "depth_mm",
                "operator": operator,
                "expression": "100 mm",
            },
            "effect": {
                "type": "drive_suppression",
                "feature": identity,
                "value": suppressed,
            },
        }
        for identity in targets
        for operator, suppressed in (("lt", True), ("ge", False))
    ]
    # Install both dependent feature switches atomically.
    query(backend, "config.rule", {"rules": rules})
    return rules


def _switch_optional_sheet_group(
    backend, query, targets, depth, present, *, folded=True
):
    edit = query(
        backend,
        "parameters.change",
        {"name": "depth_mm", "expression": f"{depth} mm"},
    )
    assert edit["errors"] == []
    assert {item["feature"]: item["suppressed"] for item in edit["switched"]} == {
        identity: not present for identity in targets
    }
    for identity, name in targets.items():
        observed = query(backend, "timeline.inspect", {"feature": identity})
        assert observed["name"] == name
        assert observed["suppressed"] is not present
        assert observed["error"] is None
    _verify_optional_sheet_group(backend, query, depth, present, folded=folded)


def _verify_optional_sheet_group(backend, query, depth, present, *, folded=True):
    (body,) = backend.measure()
    assert body.closed and body.name == "Sheet"
    assert body.minimum == pytest.approx((-40, -depth / 2, 0), abs=1e-4)
    allowance = 1.5 * math.pi
    limit = 24 - allowance / 2
    maximum = (limit, depth / 2, limit) if folded else (40, depth / 2, 2)
    assert body.maximum == pytest.approx(maximum, abs=1e-4)
    area = 80 * depth - (4 * math.pi * 2**2 if present else 0)
    assert body.volume_mm3 == pytest.approx(2 * area, rel=1e-6)
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(sorted([80, depth]))
    if folded:
        (bend,) = flat["bends"]
        assert abs(bend["angle_deg"]) == pytest.approx(90)
        assert bend["radius"] == pytest.approx(2)
        assert bend["length"] == pytest.approx(depth)
        assert bend["allowance"] == pytest.approx(allowance)
    else:
        assert flat["bends"] == []
    circles = [shape["circle"] for shape in flat["cutout_shapes"]]
    assert len(circles) == (4 if present else 0)
    assert {tuple(round(v, 6) for v in circle["center"]) for circle in circles} == (
        {(-15, 35), (-15, 45), (-5, 35), (-5, 45)} if present else set()
    )
    assert all(circle["radius"] == pytest.approx(2) for circle in circles)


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
            (
                PathIR(
                    (
                        PathVertexIR((x, scale_scalar(depth, -0.5))),
                        PathVertexIR((x, scale_scalar(depth, 0.5))),
                    ),
                    (LineSegmentIR("fold_line"),),
                    closed=False,
                ),
            ),
        )
    model = ModelIR(
        (Shape3DIR(SheetFoldIR(source, line, angle, (-30, 0, 0)), name="Sheet"),)
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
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
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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
            Shape3DIR(
                SheetEdgeFlangeIR(_blank(40), ((40, 0, 2),), height, angle),
                name="Sheet",
            ),
        )
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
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
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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
    return Shape3DIR(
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


@pytest.mark.verifies("VER-SC-SHEET-HEM-EDIT", id="TEST-SC-SHEET-HEM-EDIT")
def test_adapter_hem_saved_edits(native_case, native_session, native_query):
    """Given: A rectangular sheet and a full-width fixed edge pick.
    When: Form a hem, save, reopen, edit length and gap, then restore.
    Then: The formed geometry and flat development follow the actual radii.
    """
    output, command = native_case("sheet_hem_saved_edit")
    length = ParameterIR("length_mm", LiteralIR(12), "mm")
    gap = ParameterIR("gap_mm", LiteralIR(4), "mm")
    model = ModelIR(
        (Shape3DIR(SheetHemIR(_blank(40), ((40, 0, 2),), length, gap), name="Sheet"),)
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "sheet.manage_rules" for c in commands) == 1
        (hem,) = [c["params"] for c in commands if c["command"] == "sheet.hem"]
        assert hem == {
            "body": "Sheet",
            "edges": [[40, 0, 2]],
            "length": "length_mm",
            "gap": "gap_mm",
        }
        _verify_hem(backend, native_query, 12, 4)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_hem(backend, native_query, 12, 4)
        _edit(backend, native_query, "length_mm", 16)
        _edit(backend, native_query, "gap_mm", 5)
        _verify_hem(backend, native_query, 16, 5)
        _edit(backend, native_query, "gap_mm", 4)
        _edit(backend, native_query, "length_mm", 12)
        _verify_hem(backend, native_query, 12, 4)


@pytest.mark.verifies("VER-SC-SHEET-PATH-EDIT", id="TEST-SC-SHEET-PATH-EDIT")
def test_adapter_path_flange_saved_edits(native_case, native_session, native_query):
    """Given: An existing sheet and a symbolic XZ straight path.
    When: Form a path flange, save, reopen and edit endpoint and radius.
    Then: The same body follows independent developed and formed geometry.
    """
    output, command = native_case("sheet_path_flange_saved_edit")
    endpoint = ParameterIR("endpoint_mm", LiteralIR(14), "mm")
    radius = ParameterIR("radius_mm", LiteralIR(3), "mm")
    path = SketchIR(
        "Path",
        Plane.XZ,
        (
            PathIR(
                (
                    PathVertexIR((40, 2)),
                    PathVertexIR((40, endpoint)),
                ),
                (LineSegmentIR("path1"),),
                closed=False,
            ),
        ),
    )
    model = ModelIR(
        (
            Shape3DIR(
                SheetPathFlangeIR(_blank(40), (40, 0, 2), path, radius), name="Sheet"
            ),
        )
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "sheet.manage_rules" for c in commands) == 1
        (flange,) = [
            c["params"] for c in commands if c["command"] == "sheet.path_flange"
        ]
        assert flange["body"] == "Sheet"
        assert flange["edge"] == [40, 0, 2]
        assert flange["radius"] == "radius_mm"
        assert type(flange["sketch"]) is int and len(flange["curves"]) == 1
        _verify_path_flange(backend, native_query, 12, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_path_flange(backend, native_query, 12, 3)
        _edit(backend, native_query, "endpoint_mm", 18)
        _edit(backend, native_query, "radius_mm", 4)
        _verify_path_flange(backend, native_query, 16, 4)
        _edit(backend, native_query, "radius_mm", 3)
        _edit(backend, native_query, "endpoint_mm", 14)
        _verify_path_flange(backend, native_query, 12, 3)


@pytest.mark.verifies("VER-SC-SHEET-PERFORATE-EDIT", id="TEST-SC-SHEET-PERFORATE-EDIT")
def test_adapter_perforate_saved_edits(native_case, native_session, native_query):
    """Given: A flat rectangular sheet and an editable round-hole field.
    When: Annotate perforation and change saved diameter, pitch and margin.
    Then: The 3D boundary stays intact while the flat field and net mass change.
    """
    output, command = native_case("sheet_perforate_saved_edit")
    diameter = ParameterIR("diameter_mm", LiteralIR(5), "mm")
    pitch = ParameterIR("pitch_mm", LiteralIR(10), "mm")
    margin = ParameterIR("margin_mm", LiteralIR(5), "mm")
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(60, 40),)),
            SheetRuleIR("Sheet Rule", 2, 2),
        ),
        name="Sheet",
    )
    model = ModelIR(
        (
            Shape3DIR(
                SheetPerforateIR(blank, diameter, pitch, margin, "square"),
                name="Sheet",
            ),
        )
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        (field,) = [c["params"] for c in commands if c["command"] == "sheet.perforate"]
        assert field == {
            "body": "Sheet",
            "diameter": "diameter_mm",
            "pitch": "pitch_mm",
            "margin": "margin_mm",
            "pattern": "square",
        }
        _verify_perforation(backend, native_query, 5, 10, 5, 15)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_perforation(backend, native_query, 5, 10, 5, 15)
        _edit(backend, native_query, "diameter_mm", 6)
        _edit(backend, native_query, "pitch_mm", 12)
        _edit(backend, native_query, "margin_mm", 6)
        _verify_perforation(backend, native_query, 6, 12, 6, 8)
        _edit(backend, native_query, "margin_mm", 5)
        _edit(backend, native_query, "pitch_mm", 10)
        _edit(backend, native_query, "diameter_mm", 5)
        _verify_perforation(backend, native_query, 5, 10, 5, 15)


@pytest.mark.verifies(
    "VER-SC-SHEET-CUT-PATTERN-EDIT", id="TEST-SC-SHEET-CUT-PATTERN-EDIT"
)
def test_adapter_sheet_cut_pattern_fold_saved_edits(
    native_case, native_session, native_query
):
    """Given: A flat sheet with one repeat unit of two rounds and two slots.
    When: Cut, pattern, fold, save, reopen and edit count and pitch.
    Then: The exact sheet rule, closed body and physical openings remain.
    """
    output, command = native_case("sheet_cut_pattern_fold_saved_edits")
    count = ParameterIR("repeat_count", LiteralIR(2), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(35), "mm")
    blank = _blank(120)
    sketch = SketchIR(
        "Repeat openings",
        Plane.XY,
        (
            Circle2DIR(4, (-15, -48)),
            StraightSlot2DIR("center_to_center", (-15, -40), (-15, -36), 2),
            Circle2DIR(4, (-15, -28)),
            StraightSlot2DIR("center_to_center", (-17, -18), (-13, -18), 2),
        ),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(blank, Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    repeated = Shape3DIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (1, count),
            (10, pitch),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    root = Shape3DIR(
        SheetFoldIR(repeated, ((20, -60), (20, 60)), 90, (-30, 0, 0)),
        name="Sheet",
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((root,)))
        commands = [c.to_dict() for c in backend.last_commands]
        (cut_command,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        (pattern,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        (fold,) = [c["params"] for c in commands if c["command"] == "sheet.fold"]
        assert cut_command["operation"] == "cut"
        assert cut_command["targets"] == ["Sheet"]
        assert len(pattern["features"]) == 1 and "bodies" not in pattern
        assert pattern["count2"] == "repeat_count"
        assert pattern["spacing2"] == "pitch_mm"
        assert fold["body"] == "Sheet"
        assert not any(c["command"] == "solid.combine" for c in commands)
        assert not any(c["command"] == "sheet.perforate" for c in commands)
        _verify_sheet_openings(backend, native_query, 2, 35)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_sheet_openings(backend, native_query, 2, 35)
        for field, value, expected_count, expected_pitch in (
            ("repeat_count", 3, 3, 35),
            ("pitch_mm", 36, 3, 36),
            ("repeat_count", 2, 2, 36),
            ("pitch_mm", 35, 2, 35),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": field, "expression": value}
            )
            assert edit["errors"] == []
            _verify_sheet_openings(
                backend, native_query, expected_count, expected_pitch
            )
        backend.save(output / "edited.sc")


@pytest.mark.parametrize("initial_count", [2, 1])
@pytest.mark.verifies("VER-SC-SHEET-COMPONENT-EDIT", id="TEST-SC-SHEET-COMPONENT-EDIT")
def test_adapter_sheet_components_saved_edits(
    initial_count, native_case, native_session, native_query
):
    """Given: A formed cut sheet, a separate sheet rule and a linked occurrence.
    When: Create both under an assembly, place, save, reopen and edit count.
    Then: Retain exact ownership, separate rules and independent geometry.
    """
    output, command = native_case(
        "sheet_components_saved_edits"
        if initial_count == 2
        else "sheet_components_one_original"
    )
    count = ParameterIR("repeat_count", LiteralIR(initial_count), "")
    blank = _blank(120)
    openings = SketchIR(
        "Openings",
        Plane.XY,
        (Circle2DIR(4, (-15, -45)), Circle2DIR(4, (-15, -35))),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(blank, Shape3DIR(ExtrudeIR(openings, -4)), "cut"))
    repeated = Shape3DIR(
        BodyPatternIR(
            cut,
            "rectangular",
            (1, count),
            (10, 35),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    )
    folded = Shape3DIR(
        SheetFoldIR(repeated, ((20, -60), (20, 60)), 90, (-30, 0, 0)),
        name="Sheet",
    )
    second = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(20, 30),)),
            SheetRuleIR("Sheet Rule", 3, 3),
        ),
        name="Other sheet",
    )
    part = ComponentIR("Formed part", (folded,))
    other = ComponentIR("Flat part", (second,))
    linked = OccurrenceIR(part, "Linked")
    assembly = ComponentIR(
        "Fixture",
        (
            part,
            other,
            linked,
            PlacementIR(part, "at", (-100, 0, 0)),
            PlacementIR(other, "at", (0, 100, 0)),
            PlacementIR(linked, "at", (100, 0, 0)),
        ),
        assembly=True,
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        result = backend.execute(ModelIR((assembly,)))
        formed, flat = [item for item in result.created_components if item.bodies]
        (copy,) = result.created_occurrences
        assert copy.component == formed.component
        assert copy.occurrence != formed.occurrence
        assert formed.component != flat.component
        commands = [c.to_dict() for c in backend.last_commands]
        rules = [c["params"] for c in commands if c["command"] == "sheet.manage_rules"]
        assert len(rules) == 2
        assert rules[0]["name"] == "Sheet Rule"
        assert rules[1]["name"] != rules[0]["name"]
        assert [rule["thickness"] for rule in rules] == [2, 3]
        bases = [c["params"] for c in commands if c["command"] == "sheet.flange"]
        assert [base["rule"] for base in bases] == [rule["name"] for rule in rules]
        _verify_sheet_components(
            backend, native_query, formed, flat, copy, rules, initial_count
        )
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_sheet_components(
            backend, native_query, formed, flat, copy, rules, initial_count
        )
        for value in (initial_count + 1, initial_count):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "repeat_count", "expression": value},
            )
            assert edit["errors"] == []
            _verify_sheet_components(
                backend, native_query, formed, flat, copy, rules, value
            )
            saved = output / f"repeat-{value}.sc"
            backend.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            _verify_sheet_components(
                backend, native_query, formed, flat, copy, rules, value
            )


def _verify_sheet_components(backend, query, formed, flat, copy, rules, count):
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    assert nodes[formed.component]["bodies"] == list(formed.bodies)
    assert nodes[flat.component]["bodies"] == list(flat.bodies)
    assert {item["id"] for item in nodes[formed.component]["occurrences"]} == {
        formed.occurrence,
        copy.occurrence,
    }
    assert {item["id"] for item in nodes[flat.component]["occurrences"]} == {
        flat.occurrence
    }
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == 3
    allowance = 1.5 * math.pi
    limit = 24 - allowance / 2
    for body, x in zip((measured[0], measured[2]), (-100, 100), strict=True):
        assert body.closed
        assert body.minimum == pytest.approx((x - 40, -60, 0), abs=1e-4)
        assert body.maximum == pytest.approx((x + limit, 60, limit), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(80 * 120 * 2 - count * 16 * math.pi)
    body = measured[1]
    assert body.closed
    assert body.minimum == pytest.approx((-10, 85, 0), abs=1e-4)
    assert body.maximum == pytest.approx((10, 115, 3), abs=1e-4)
    assert body.volume_mm3 == pytest.approx(20 * 30 * 3)
    for part, rule, size in (
        (formed, rules[0], [80, 120]),
        (flat, rules[1], [20, 30]),
    ):
        (name,) = part.bodies
        pattern = query(backend, "sheet.flat_pattern", {"body": name})
        assert pattern["rule"] == rule["name"]
        assert pattern["thickness"] == pytest.approx(rule["thickness"])
        assert sorted(pattern["flat_size_mm"][:2]) == pytest.approx(size)
        if part is formed:
            (bend,) = pattern["bends"]
            assert bend["radius"] == pytest.approx(2)
            assert abs(bend["angle_deg"]) == pytest.approx(90)
            assert bend["allowance"] == pytest.approx(allowance)
            circles = [c["circle"] for c in pattern["cutout_shapes"]]
            assert len(circles) == 2 * count
            assert {
                tuple(round(v, 6) for v in circle["center"]) for circle in circles
            } == {(-15, y + 35 * i) for i in range(count) for y in (-45, -35)}
            assert all(circle["radius"] == pytest.approx(2) for circle in circles)
        else:
            assert pattern["bends"] == []


def _verify_sheet_openings(backend, query, count, pitch):
    # Two circles of radius 2 and two capsule slots, each with a 4 x 2
    # rectangle and two radius-1 semicircles. All openings are on the
    # fixed web, clear of the right-hand fold.
    area = 2 * math.pi * 2**2 + 2 * (4 * 2 + math.pi)
    (body,) = backend.measure()
    assert body.name == "Sheet" and body.closed
    assert body.volume_mm3 == pytest.approx(80 * 120 * 2 - count * area * 2)
    assert body.minimum == pytest.approx((-40, -60, 0), abs=1e-4)
    allowance = 3 * math.pi / 2
    assert body.maximum == pytest.approx(
        (24 - allowance / 2, 60, 24 - allowance / 2), abs=1e-4
    )
    measured = query(backend, "sheet.measure_body", {"body": "Sheet"})
    assert measured["thickness_mm"] == pytest.approx(2)
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([80, 120])
    (bend,) = flat["bends"]
    assert abs(bend["angle_deg"]) == pytest.approx(90)
    assert bend["radius"] == pytest.approx(2)
    assert bend["length"] == pytest.approx(120)
    assert bend["allowance"] == pytest.approx(allowance)
    faces = query(backend, "model.faces", {"body": "Sheet"})["faces"]
    cylinders = [face["cylinder"] for face in faces if face.get("cylinder")]
    expected = {
        (x, y + station * pitch, radius)
        for station in range(count)
        for x, y, radius in (
            (-15, -48, 2),
            (-15, -40, 1),
            (-15, -36, 1),
            (-15, -28, 2),
            (-17, -18, 1),
            (-13, -18, 1),
        )
    }
    observed = {
        (
            round(cyl["origin"][0], 6),
            round(cyl["origin"][1], 6),
            round(cyl["radius"], 6),
        )
        for cyl in cylinders
        if cyl["origin"][0] < -5
    }
    assert observed == expected


def _verify_hem(backend, query, length, gap):
    radius = gap / 2
    outer = radius + 2
    allowance = math.pi * (radius + 1)
    developed = 80 + length - outer + allowance
    _verify_additional_bend(
        backend,
        query,
        developed,
        radius,
        180,
        allowance,
        (-40, -20, -gap - 2),
        (40 + outer, 20, 2),
    )


def _verify_path_flange(backend, query, length, radius):
    # Forge XZ uses +Z upwards, unlike the raw native XZ plane in #521.
    # The outer height is the authored path length, above the bottom face.
    allowance = math.pi / 2 * (radius + 1)
    developed = 80 + length - 2 * (radius + 2) + allowance
    _verify_additional_bend(
        backend,
        query,
        developed,
        radius,
        90,
        allowance,
        (-40, -20, 0),
        (40, 20, length),
    )


def _verify_additional_bend(
    backend, query, developed, radius, angle, allowance, minimum, maximum
):
    (body,) = backend.measure()
    assert body.name == "Sheet" and body.closed
    assert body.volume_mm3 == pytest.approx(80 * developed, rel=1e-6)
    assert body.minimum == pytest.approx(minimum, abs=1e-4)
    assert body.maximum == pytest.approx(maximum, abs=1e-4)
    measured = query(backend, "sheet.measure_body", {"body": "Sheet"})
    assert measured["thickness_mm"] == pytest.approx(2)
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert flat["k_factor"] == pytest.approx(0.5)
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, developed])
    (bend,) = flat["bends"]
    assert abs(bend["angle_deg"]) == pytest.approx(angle)
    assert bend["radius"] == pytest.approx(radius)
    assert bend["allowance"] == pytest.approx(allowance)
    assert bend["length"] == pytest.approx(40)


def _verify_perforation(backend, query, diameter, pitch, margin, count):
    area = count * math.pi * (diameter / 2) ** 2
    (body,) = backend.measure()
    assert body.name == "Sheet" and body.closed
    assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-4)
    assert body.maximum == pytest.approx((30, 20, 2), abs=1e-4)
    assert body.volume_mm3 == pytest.approx(4800 - 2 * area, rel=1e-6)
    assert len(query(backend, "model.faces", {"body": "Sheet"})["faces"]) == 6
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, 60])
    (field,) = flat["perforations"]
    assert field["diameter"] == pytest.approx(diameter)
    assert field["pitch"] == pytest.approx(pitch)
    assert field["margin"] == pytest.approx(margin)
    assert field["pattern"] == "square"
    assert field["count"] == count
    assert field["open_area_mm2"] == pytest.approx(area)


@pytest.mark.parametrize("component", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHEET-PHYSICAL-CUT-EDIT", id="TEST-SC-SHEET-PHYSICAL-CUT-EDIT"
)
def test_adapter_sheet_counterbore_and_formed_cuts(
    component, native_case, native_session, native_query
):
    """Given: A flat underside counterbore, then a fold and two direct cuts.
    When: Author ordinary operations, save, reopen and edit the seat depth.
    Then: Preserve the sheet, true pocket depth, cuts, bend and ownership.
    """
    output, command = native_case(f"sheet_counterbore_and_formed_cuts_{component}")
    seat_depth = ParameterIR("seat_depth_mm", LiteralIR(0.4), "mm")
    bore = Shape3DIR(
        HoleIR(
            _blank(40),
            3.2,
            Depth.THROUGH_ALL,
            (-20, 0, 0),
            (0, 0, 1),
            CounterboreIR(4, seat_depth),
        )
    )
    folded = Shape3DIR(SheetFoldIR(bore, ((20, -20), (20, 20)), 90, (-30, 0, 0)))
    opening = SketchIR("Web opening", Plane.XY, (Circle2DIR(4, (0, 10)),), offset=2)
    cut = Shape3DIR(BooleanIR(folded, Shape3DIR(ExtrudeIR(opening, -4)), "cut"))
    wall_tool = Shape3DIR(CylinderIR(3, 10, Axis.X), position=(20, -10, 12))
    result = Shape3DIR(BooleanIR(cut, wall_tool, "cut"), name="Sheet")
    owner = ComponentIR("Formed part", (result,))
    model = ModelIR((owner if component else result,))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        (name,) = executed.created_bodies
        if component:
            (part,) = executed.created_components
            assert part.bodies == (name,)
        else:
            assert executed.created_components == ()
        commands = [c.to_dict() for c in backend.last_commands]
        for kind in ("solid.hole", "solid.extrude", "solid.cylinder"):
            (physical,) = [c["params"] for c in commands if c["command"] == kind]
            assert physical["targets"] == [name]
        assert not any(c["command"] == "solid.combine" for c in commands)
        _verify_sheet_counterbore(backend, native_query, name, 0.4)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_sheet_counterbore(backend, native_query, name, 0.4)
        for depth in (0.6, 0.4):
            _edit(backend, native_query, "seat_depth_mm", depth)
            _verify_sheet_counterbore(backend, native_query, name, depth)
        edited = output / "edited.sc"
        backend.save(edited)
        native_query(backend, "doc.open", {"path": str(edited)})
        _verify_sheet_counterbore(backend, native_query, name, 0.4)


def _verify_sheet_counterbore(backend, query, name, depth):
    (body,) = backend.measure()
    assert body.name == name and body.closed
    removed = 2 * math.pi * (1.6**2 + 2**2 + 1.5**2)
    removed += depth * math.pi * (2**2 - 1.6**2)
    assert body.volume_mm3 == pytest.approx(80 * 40 * 2 - removed, abs=1e-4)
    limit = 24 - 0.75 * math.pi
    assert body.minimum == pytest.approx((-40, -20, 0), abs=1e-4)
    assert body.maximum == pytest.approx((limit, 20, limit), abs=1e-4)
    flat = query(backend, "sheet.flat_pattern", {"body": name, "summary": True})
    assert flat["rule"] == "Sheet Rule"
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, 80])
    (bend,) = flat["bends"]
    assert abs(bend["angle_deg"]) == pytest.approx(90)
    assert bend["radius"] == pytest.approx(2)
    assert len(flat["cutout_shapes"]) == 3
    assert sorted(c["circle"]["radius"] for c in flat["cutout_shapes"]) == (
        pytest.approx([1.5, 1.6, 2])
    )
    (pocket,) = flat["pockets"]
    assert pocket["depth_mm"] == pytest.approx(depth)
    assert pocket["z0_mm"] == pytest.approx(0)
    assert pocket["z1_mm"] == pytest.approx(depth)
    assert pocket["outline_shape"]["circle"]["radius"] == pytest.approx(2)
    (inner,) = pocket["cutout_shapes"]
    assert inner["circle"]["radius"] == pytest.approx(1.6)


@pytest.mark.parametrize("component", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHEET-CONTOUR-HOLE-EDIT", id="TEST-SC-SHEET-CONTOUR-HOLE-EDIT"
)
def test_adapter_sheet_contour_ordinary_hole(
    component, native_case, native_session, native_query
):
    """Given: An existing rolled contour with a straight mounting leg.
    When: Apply ordinary through drilling, save, reopen and edit diameter.
    Then: Keep the native rule, two rolls and developed physical opening.
    """
    output, command = native_case(f"sheet_contour_ordinary_hole_{component}")
    diameter = ParameterIR("bore_mm", LiteralIR(3.2), "mm")
    chain = PathIR(
        (
            PathVertexIR((43, -2)),
            PathVertexIR((56.85, -2)),
            PathVertexIR((58.35, -3.5)),
            PathVertexIR((58.35, -16.3)),
            PathVertexIR((56.41340572836789, -14.61654428313933)),
        ),
        (
            LineSegmentIR("leg"),
            TangentArcSegmentIR("bend"),
            LineSegmentIR("return"),
            TangentArcSegmentIR("curl"),
        ),
        closed=False,
    )
    contour = SketchIR("Contour", Plane.XZ, (chain,))
    sheet = Shape3DIR(
        SheetContourFlangeIR(contour, SheetRuleIR("Spring Rule", 0.7, 0.8, 0.42), 8.4),
        name="Spring",
    )
    result = Shape3DIR(
        HoleIR(sheet, diameter, Depth.THROUGH_ALL, (45.5, -4.2, -2), None),
        name="Spring",
    )
    owner = ComponentIR("Spring part", (result,))
    model = ModelIR((owner if component else result,))
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        (name,) = executed.created_bodies
        if component:
            (part,) = executed.created_components
            assert part.bodies == (name,)
        else:
            assert executed.created_components == ()
        commands = [c.to_dict() for c in backend.last_commands]
        (hole,) = [c["params"] for c in commands if c["command"] == "solid.hole"]
        assert hole["targets"] == [name]
        assert hole["diameter"] == "bore_mm"
        _verify_sheet_contour_hole(backend, native_query, name, 3.2)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_sheet_contour_hole(backend, native_query, name, 3.2)
        for diameter in (3.4, 3.2):
            _edit(backend, native_query, "bore_mm", diameter)
            _verify_sheet_contour_hole(backend, native_query, name, diameter)
        edited = output / "edited.sc"
        backend.save(edited)
        native_query(backend, "doc.open", {"path": str(edited)})
        _verify_sheet_contour_hole(backend, native_query, name, 3.2)


def _verify_sheet_contour_hole(backend, query, name, diameter):
    (body,) = backend.measure()
    assert body.name == name and body.closed
    length = 13.85 + 12.8 + 1.15 * math.pi / 2 + 1.35 * math.radians(262)
    expected = (length * 8.4 - math.pi * (diameter / 2) ** 2) * 0.7
    assert body.volume_mm3 == pytest.approx(expected, abs=0.01)
    flat = query(backend, "sheet.flat_pattern", {"body": name, "summary": True})
    assert flat["rule"] == "Spring Rule"
    assert flat["thickness"] == pytest.approx(0.7)
    assert flat["flat_size_mm"] == pytest.approx((length, 8.4, 0.7))
    assert flat["rolls"] == 2
    for roll, (angle, radius) in zip(
        flat["roll_table"], ((90, 0.8), (262, 1.0)), strict=True
    ):
        assert roll["angle_deg"] == pytest.approx(angle)
        assert roll["radius"] == pytest.approx(radius)
    (hole,) = flat["cutout_shapes"]
    assert hole["circle"]["radius"] == pytest.approx(diameter / 2)
    assert hole["circle"]["center"] == pytest.approx((2.5, -4.2))
    assert flat["pockets"] == []


@pytest.mark.verifies(
    "VER-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS",
    id="TEST-SC-SHEET-INDEPENDENT-SKETCH-PATTERNS",
)
def test_adapter_independent_sheet_sketch_patterns(
    native_case, native_session, native_query
):
    """Given: Three independent sketch patterns of rounds and two slot kinds.
    When: Cut one flat sheet, fold it, save, reopen and edit each native count.
    Then: Exact physical openings and independent sheet identity survive.
    """
    output, command = native_case("independent_sheet_sketch_patterns")
    counts = tuple(
        ParameterIR(name, LiteralIR(value), "")
        for name, value in (("round_count", 3), ("long_count", 2), ("cross_count", 2))
    )
    sketch = SketchIR(
        "Independent openings",
        Plane.XY,
        (
            Circle2DIR(4, (-25, -45)),
            StraightSlot2DIR("center_to_center", (-15, -40), (-15, -36), 2),
            StraightSlot2DIR("center_to_center", (-7, -18), (-3, -18), 2),
        ),
        patterns=tuple(
            RectangularPatternIR(
                LocalSourceIR("entity", index),
                count,
                pitch,
                1,
                None,
                (0, 1),
                None,
                "start",
                "start",
                False,
                False,
            )
            for index, (count, pitch) in enumerate(
                zip(counts, (20, 35, 35), strict=True)
            )
        ),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(_blank(120), Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    folded = Shape3DIR(
        SheetFoldIR(cut, ((20, -60), (20, 60)), 90, (-30, 0, 0)),
        name="Sheet",
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((folded,)))
        commands = [c.to_dict() for c in backend.last_commands]
        (extrusion,) = [
            c["params"] for c in commands if c["command"] == "solid.extrude"
        ]
        assert extrusion["operation"] == "cut"
        assert extrusion["targets"] == ["Sheet"]
        assert extrusion["profiles"] == "all"
        assert not any(c["command"] == "solid.combine" for c in commands)
        _verify_independent_openings(backend, native_query, (3, 2, 2))
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_independent_openings(backend, native_query, (3, 2, 2))
        for name, value, expected in (
            ("round_count", 5, (5, 2, 2)),
            ("long_count", 1, (5, 1, 2)),
            ("cross_count", 1, (5, 1, 1)),
            ("round_count", 3, (3, 1, 1)),
            ("long_count", 2, (3, 2, 1)),
            ("cross_count", 2, (3, 2, 2)),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            _verify_independent_openings(backend, native_query, expected)
        backend.save(output / "edited.sc")


def _verify_independent_openings(backend, query, counts):
    rounds, longitudinal, transverse = counts
    (body,) = backend.measure()
    assert body.closed and body.name == "Sheet"
    removed = rounds * 4 * math.pi + (longitudinal + transverse) * (8 + math.pi)
    assert body.volume_mm3 == pytest.approx(80 * 120 * 2 - 2 * removed)
    flat = query(backend, "sheet.flat_pattern", {"body": "Sheet"})
    assert flat["rule"] == "Sheet Rule"
    assert flat["thickness"] == pytest.approx(2)
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([80, 120])
    (bend,) = flat["bends"]
    assert abs(bend["angle_deg"]) == pytest.approx(90)
    assert bend["radius"] == pytest.approx(2)
    assert bend["length"] == pytest.approx(120)
    expected = (
        {(-25, -45 + 20 * index, 2) for index in range(rounds)}
        | {
            (-15, y + 35 * index, 1)
            for index in range(longitudinal)
            for y in (-40, -36)
        }
        | {(x, -18 + 35 * index, 1) for index in range(transverse) for x in (-7, -3)}
    )
    faces = query(backend, "model.faces", {"body": "Sheet"})["faces"]
    observed = {
        (
            round(cyl["origin"][0], 6),
            round(cyl["origin"][1], 6),
            round(cyl["radius"], 6),
        )
        for face in faces
        if (cyl := face.get("cylinder")) and cyl["origin"][0] < 0
    }
    assert observed == expected


@pytest.mark.verifies("VER-SC-SHEET-MIXED-OWNER", id="TEST-SC-SHEET-MIXED-OWNER")
def test_adapter_grouped_sheet_bodies_saved_edits(
    native_case, native_session, native_query
):
    """Given: A folded foot, a rotated sheet and a pin in one component.
    When: Create a linked occurrence, save, reopen and edit a sheet rule.
    Then: All three exact body identities, flat patterns and poses persist.
    """
    output, command = native_case("grouped_sheet_bodies_saved_edits")
    thickness = ParameterIR("spring_thickness_mm", LiteralIR(3), "mm")
    foot = Shape3DIR(
        SheetFoldIR(_blank(120), ((20, -60), (20, 60)), 90, (-30, 0, 0)),
        name="Sheet",
    )
    spring = Shape3DIR(
        SheetBaseIR(
            SketchIR("Spring blank", Plane.XY, (Rectangle2DIR(20, 30),)),
            SheetRuleIR("Sheet Rule", thickness, 3),
        ),
        name="Spring",
    )
    rotated = Shape3DIR(BodyRotateIR(spring, (180, 0, 0)), name="Spring")
    placed = Shape3DIR(Move3DIR(rotated, (0, 100, 0)), name="Spring")
    pin = Shape3DIR(CylinderIR(4, 8), position=(60, 100, 0), name="Pin")
    part = ComponentIR("Base", (foot, placed, pin))
    linked = OccurrenceIR(part, "Linked")
    assembly = ComponentIR(
        "Fixture",
        (
            part,
            linked,
            PlacementIR(part, "at", (-100, 0, 0)),
            PlacementIR(linked, "at", (100, 0, 0)),
        ),
        assembly=True,
    )
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        result = backend.execute(ModelIR((assembly,)))
        (owner,) = [item for item in result.created_components if item.bodies]
        (copy,) = result.created_occurrences
        assert owner.bodies == ("Sheet", "Spring", "Pin")
        assert copy.component == owner.component
        assert copy.occurrence != owner.occurrence
        rules = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "sheet.manage_rules"
        ]
        assert len(rules) == 2 and rules[0]["name"] != rules[1]["name"]
        _verify_grouped_sheet_bodies(backend, native_query, owner, copy, rules, 3)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_grouped_sheet_bodies(backend, native_query, owner, copy, rules, 3)
        for value in (2.5, 3):
            _edit(backend, native_query, "spring_thickness_mm", value)
            _verify_grouped_sheet_bodies(
                backend, native_query, owner, copy, rules, value
            )
        backend.save(output / "edited.sc")


def _verify_grouped_sheet_bodies(backend, query, owner, copy, rules, thickness):
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    assert nodes[owner.component]["bodies"] == list(owner.bodies)
    assert {item["id"] for item in nodes[owner.component]["occurrences"]} == {
        owner.occurrence,
        copy.occurrence,
    }
    bodies = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(bodies) == 6 and all(body.closed for body in bodies)
    limit = 24 - 1.5 * math.pi / 2
    for (foot, spring, pin), x in zip(
        (bodies[:3], bodies[3:]), (-100, 100), strict=True
    ):
        assert foot.minimum == pytest.approx((x - 40, -60, 0), abs=1e-4)
        assert foot.maximum == pytest.approx((x + limit, 60, limit), abs=1e-4)
        assert foot.volume_mm3 == pytest.approx(80 * 120 * 2)
        assert spring.minimum == pytest.approx((x - 10, 85, -thickness), abs=1e-4)
        assert spring.maximum == pytest.approx((x + 10, 115, 0), abs=1e-4)
        assert spring.volume_mm3 == pytest.approx(20 * 30 * thickness)
        assert pin.minimum == pytest.approx((x + 58, 98, -4), abs=1e-4)
        assert pin.maximum == pytest.approx((x + 62, 102, 4), abs=1e-4)
        assert pin.volume_mm3 == pytest.approx(32 * math.pi)
    for name, rule, size, gauge, bends in (
        ("Sheet", rules[0], [80, 120], 2, 1),
        ("Spring", rules[1], [20, 30], thickness, 0),
    ):
        flat = query(backend, "sheet.flat_pattern", {"body": name})
        assert flat["rule"] == rule["name"]
        assert flat["thickness"] == pytest.approx(gauge)
        assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(size)
        assert len(flat["bends"]) == bends


@pytest.mark.parametrize("initial", [120, 50])
@pytest.mark.verifies(
    "VER-CONFIG-SC-SHEET-PRE-FOLD-SWITCH", id="TEST-CONFIG-SC-SHEET-PRE-FOLD-SWITCH"
)
def test_adapter_optional_cut_before_fold_in_linked_component(
    initial, native_case, native_session, native_query
):
    """Given: A mandatory and optional patterned flat cut before a native fold.
    When: Compile one automatic switch, save absent, reopen and vary depth.
    Then: Both linked occurrences and exact native cut identity remain valid.
    """
    output, command = native_case(f"optional_cut_before_fold_{initial}")
    depth = ParameterIR("depth_mm", LiteralIR(initial), "mm")
    required = SketchIR(
        "Required",
        Plane.XY,
        (Circle2DIR(4, (-15, 0)),),
        offset=2,
    )
    cut = Shape3DIR(BooleanIR(_blank(depth), Shape3DIR(ExtrudeIR(required, -4)), "cut"))
    optional = SketchIR(
        "Optional",
        Plane.XY,
        (Circle2DIR(4, (-15, 35)),),
        patterns=(
            RectangularPatternIR(
                LocalSourceIR("entity", 0),
                2,
                10,
                1,
                None,
                (0, 1),
                None,
                "start",
                "start",
                False,
                False,
            ),
        ),
        offset=2,
    )
    switched = Shape3DIR(BooleanIR(cut, Shape3DIR(ExtrudeIR(optional, -4)), "cut"))
    line = SketchIR(
        "Fold line",
        Plane.XY,
        (
            PathIR(
                (
                    PathVertexIR((20, scale_scalar(depth, -0.5))),
                    PathVertexIR((20, scale_scalar(depth, 0.5))),
                ),
                (LineSegmentIR("fold_line"),),
                closed=False,
            ),
        ),
    )
    folded = Shape3DIR(SheetFoldIR(switched, line, 90, (-30, 0, 0)), name="Sheet")
    part = ComponentIR("Rail", (folded,))
    linked = OccurrenceIR(part, "Linked")
    assembly = ComponentIR(
        "Fixture",
        (part, linked, PlacementIR(linked, "at", (100, 0, 0))),
        assembly=True,
    )
    configuration = ConfigurationIR(
        "Default",
        (depth, switched),
        (("Default", (initial, initial < 100)),),
        switches=(SuppressionSwitchIR(switched, depth, 100),),
    )
    model = ModelIR((assembly,), configuration=configuration)
    design = output / "absent.sc"
    query = native_query
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        (owner,) = [item for item in executed.created_components if item.bodies]
        (copy,) = executed.created_occurrences
        table = query(backend, "config.table", {})
        (identity,) = [
            row["target"]["suppress"]
            for row in table["targets"]
            if "suppress" in row["target"]
        ]
        assert identity in executed.created_features
        _verify_linked_optional_cut(backend, query, owner, copy, identity, initial)
        inserted = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "timeline.add"
        ]
        if initial < 100:
            (entry,) = inserted
            assert entry["feature"]["suppressed"] is True
            assert entry["feature"]["targets"] == list(owner.bodies)
        else:
            assert inserted == []
        for value in (120, 50):
            edit = query(
                backend, "parameters.change", {"name": "depth_mm", "expression": value}
            )
            assert edit["errors"] == []
            _verify_linked_optional_cut(backend, query, owner, copy, identity, value)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(design)})
        _verify_linked_optional_cut(backend, query, owner, copy, identity, 50)
        for value in (120, 50):
            edit = query(
                backend, "parameters.change", {"name": "depth_mm", "expression": value}
            )
            assert edit["errors"] == []
            _verify_linked_optional_cut(backend, query, owner, copy, identity, value)
        backend.save(output / "edited.sc")


def _verify_linked_optional_cut(backend, query, owner, copy, identity, depth):
    present = depth >= 100
    feature = query(backend, "timeline.inspect", {"feature": identity})
    assert feature["error"] is None
    assert feature["suppressed"] is not present
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    assert nodes[owner.component]["bodies"] == list(owner.bodies)
    assert {item["id"] for item in nodes[owner.component]["occurrences"]} == {
        owner.occurrence,
        copy.occurrence,
    }
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == 2 and all(body.closed for body in measured)
    limit = 24 - 1.5 * math.pi / 2
    for body, x in zip(measured, (0, 100), strict=True):
        assert body.minimum == pytest.approx((x - 40, -depth / 2, 0), abs=1e-4)
        assert body.maximum == pytest.approx((x + limit, depth / 2, limit), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(
            2 * (80 * depth - (3 if present else 1) * 4 * math.pi)
        )
    (name,) = owner.bodies
    flat = query(backend, "sheet.flat_pattern", {"body": name})
    assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(sorted([80, depth]))
    (bend,) = flat["bends"]
    assert bend["length"] == pytest.approx(depth)
    circles = [shape["circle"] for shape in flat["cutout_shapes"]]
    expected = {(-15, 0), (-15, 35), (-15, 45)} if present else {(-15, 0)}
    assert len(circles) == len(expected)
    assert {tuple(round(v, 6) for v in c["center"]) for c in circles} == expected
    assert all(c["radius"] == pytest.approx(2) for c in circles)


@pytest.mark.parametrize("fixed_only", [False, True])
@pytest.mark.verifies(
    "VER-CONFIG-SC-INDEPENDENT-SHEET-SWITCHES",
    id="TEST-CONFIG-SC-INDEPENDENT-SHEET-SWITCHES",
)
def test_adapter_independent_sheet_switches_saved_edits(
    fixed_only, native_case, native_session, native_query
):
    """Given: Independent fixed or editable sheet cuts and a linked copy.
    When: Edit available drivers independently, save and reopen the model.
    Then: Exact cut identities and folds persist without artificial parameters.
    """
    output, command = native_case(f"independent_sheet_switches_{fixed_only}")
    long = ParameterIR("long_mm", LiteralIR(120), "mm")
    short = ParameterIR("short_mm", LiteralIR(50), "mm")
    drivers = (100, 50, 50, 120) if fixed_only else (long, short, 50, 120)
    initial_a = 100 if fixed_only else 120
    definitions = []
    switches = []
    for index, depth in enumerate(drivers):
        required = SketchIR("Required", Plane.XY, (Circle2DIR(4, (-15, 0)),), offset=2)
        cut = Shape3DIR(
            BooleanIR(_blank(depth), Shape3DIR(ExtrudeIR(required, -4)), "cut")
        )
        optional = SketchIR("Optional", Plane.XY, (Circle2DIR(4, (-15, 35)),), offset=2)
        switched = Shape3DIR(BooleanIR(cut, Shape3DIR(ExtrudeIR(optional, -4)), "cut"))
        line = SketchIR(
            "Fold line",
            Plane.XY,
            (
                PathIR(
                    (
                        PathVertexIR((20, scale_scalar(depth, -0.5))),
                        PathVertexIR((20, scale_scalar(depth, 0.5))),
                    ),
                    (LineSegmentIR("fold_line"),),
                    closed=False,
                ),
            ),
        )
        folded = Shape3DIR(SheetFoldIR(switched, line, 90, (-30, 0, 0)), name="Sheet")
        definitions.append(ComponentIR(f"Rail{index}", (folded,)))
        switches.append(SuppressionSwitchIR(switched, depth, 100))
    linked = OccurrenceIR(definitions[0], "Linked")
    assembly = ComponentIR(
        "Fixture",
        (
            definitions[0],
            linked,
            PlacementIR(linked, "at", (100, 0, 0)),
            definitions[1],
            PlacementIR(definitions[1], "at", (200, 0, 0)),
            definitions[2],
            PlacementIR(definitions[2], "at", (300, 0, 0)),
            definitions[3],
            PlacementIR(definitions[3], "at", (400, 0, 0)),
        ),
        assembly=True,
    )
    model = ModelIR(
        (assembly,), configuration=ConfigurationIR.automatic(tuple(switches))
    )
    assert {parameter.name for parameter in model.parameters} == (
        set() if fixed_only else {"long_mm", "short_mm"}
    )
    query = native_query
    path = output / "independent.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(model)
        owners = [item for item in executed.created_components if item.bodies]
        assert len(owners) == 4
        (copy,) = executed.created_occurrences
        targets = {}
        commands = [c.to_dict() for c in backend.last_commands]
        if fixed_only:
            assert not any(
                c["command"].startswith("config.") or c["command"] == "parameters.add"
                for c in commands
            )
        else:
            table = query(backend, "config.table", {})
            targets = {
                rule["condition"]["parameter"]: rule["effect"]["feature"]
                for rule in table["rules"]
            }
            assert set(targets) == {"long_mm", "short_mm"}
            assert len(set(targets.values())) == 2
            assert set(targets.values()) <= set(executed.created_features)
            assert len(table["rules"]) == 4
            assert len(table["columns"]) == 4
        fixed_depths = (100, 50, 50, 120) if fixed_only else (50, 120)
        # The final recorded inspections are the fixed binding validations.
        fixed_commands = commands[-len(fixed_depths) :]
        assert all(c["command"] == "timeline.inspect" for c in fixed_commands)
        fixed_ids = [c["params"]["feature"] for c in fixed_commands]
        assert len(set(fixed_ids)) == len(fixed_depths)
        assert set(fixed_ids) <= set(executed.created_features)
        assert not set(fixed_ids) & set(targets.values())
        fixed_states = dict(zip(fixed_ids, fixed_depths, strict=True))
        inserted = [
            c.to_dict()["params"]["feature"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "timeline.add"
        ]
        assert len(inserted) == 2
        assert all(entry["suppressed"] is True for entry in inserted)
        assert {tuple(entry["targets"]) for entry in inserted} == {
            owners[1].bodies,
            owners[2].bodies,
        }
        _verify_independent_sheet_switches(
            backend, query, owners, copy, targets, fixed_states, initial_a, 50
        )
        if not fixed_only:
            for name, value, a, b in (
                ("long_mm", 50, 50, 50),
                ("short_mm", 100, 50, 100),
                ("short_mm", 120, 50, 120),
                ("long_mm", 100, 100, 120),
                ("long_mm", 120, 120, 120),
                ("short_mm", 50, 120, 50),
            ):
                edit = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert edit["errors"] == []
                _verify_independent_sheet_switches(
                    backend, query, owners, copy, targets, fixed_states, a, b
                )
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify_independent_sheet_switches(
            backend, query, owners, copy, targets, fixed_states, initial_a, 50
        )
        if not fixed_only:
            for name, value, a, b in (
                ("long_mm", 50, 50, 50),
                ("short_mm", 120, 50, 120),
            ):
                edit = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert edit["errors"] == []
                _verify_independent_sheet_switches(
                    backend, query, owners, copy, targets, fixed_states, a, b
                )
        backend.save(output / "edited.sc")


def _verify_independent_sheet_switches(
    backend, query, owners, copy, targets, fixed_states, a, b
):
    states = dict(fixed_states)
    if targets:
        states.update({targets["long_mm"]: a, targets["short_mm"]: b})
    for identity, depth in states.items():
        feature = query(backend, "timeline.inspect", {"feature": identity})
        assert feature["id"] == identity
        assert feature["error"] is None
        assert feature["suppressed"] is (depth < 100)
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    for index, (owner, depth) in enumerate(zip(owners, (a, b, 50, 120), strict=True)):
        node = nodes[owner.component]
        assert node["bodies"] == list(owner.bodies)
        expected = (
            {owner.occurrence, copy.occurrence} if index == 0 else {owner.occurrence}
        )
        assert {item["id"] for item in node["occurrences"]} == expected
        flat = query(backend, "sheet.flat_pattern", {"body": owner.bodies[0]})
        assert sorted(flat["flat_size_mm"][:2]) == pytest.approx(sorted([80, depth]))
        (bend,) = flat["bends"]
        assert bend["length"] == pytest.approx(depth)
        circles = [shape["circle"] for shape in flat["cutout_shapes"]]
        expected_centers = {(-15, 0), (-15, 35)} if depth >= 100 else {(-15, 0)}
        assert len(circles) == len(expected_centers)
        assert {
            tuple(round(v, 6) for v in c["center"]) for c in circles
        } == expected_centers
        assert all(c["radius"] == pytest.approx(2) for c in circles)
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == 5 and all(body.closed for body in measured)
    limit = 24 - 1.5 * math.pi / 2
    for body, x, depth in zip(
        measured, (0, 100, 200, 300, 400), (a, a, b, 50, 120), strict=True
    ):
        assert body.minimum == pytest.approx((x - 40, -depth / 2, 0), abs=1e-4)
        assert body.maximum == pytest.approx((x + limit, depth / 2, limit), abs=1e-4)
        assert body.volume_mm3 == pytest.approx(
            2 * (80 * depth - (2 if depth >= 100 else 1) * 4 * math.pi)
        )


@pytest.mark.verifies(
    "VER-SC-SHEET-BRACKET-EDGE-NAMES", id="TEST-SC-SHEET-BRACKET-EDGE-NAMES"
)
def test_adapter_bracket_fixed_edge_names(native_case, native_session, native_query):
    """Given: The retained bracket dimensions and original fixed picks.
    When: Form three successive features and save the native design as JSON.
    Then: The original blank boundary names persist and geometry agrees.
    """
    output, command = native_case("sheet_bracket_fixed_edge_names")
    blank = _bracket_blank()
    stages = (
        (
            "sheet.flange",
            {
                "type": "edge",
                "edges": [[60, 0, 2], [60, 60, 2]],
                "height": 30,
                "angle": 90,
                "position": "inside",
            },
            (1, 3),
        ),
        (
            "sheet.flange",
            {
                "type": "edge",
                "edges": [[120, 30, 2]],
                "height": 20,
                "angle": 60,
                "position": "inside",
            },
            (2,),
        ),
        ("sheet.hem", {"edges": [[0, 30, 2]], "length": 8}, (4,)),
    )
    observations = []
    saved = output / "fixed-bracket.json"
    with native_session(output, command) as backend:
        executed = backend.execute(ModelIR((blank,)))
        (body_name,) = executed.created_bodies
        base = executed.created_features[-1]
        expected = {}
        for operation, params, sides in stages:
            edges = native_query(backend, "model.edges", {"body": body_name})
            faces = native_query(backend, "model.faces", {"body": body_name})
            observations.append(
                {"operation": operation, "edges": edges, "faces": faces}
            )
            (output / "topology.json").write_text(
                json.dumps(observations, indent=2), encoding="utf-8"
            )
            names = [f"F{base}:side:l{i}|F{base}:top" for i in sides]
            assert set(names) <= {edge["name"] for edge in edges["edges"]}
            response = native_query(backend, operation, {**params, "body": body_name})
            assert response.get("error") is None
            expected[response["feature"]] = names
        native_query(
            backend,
            "file.save",
            {"path": str(saved.resolve()), "format": "json", "overwrite": True},
        )
        design = json.loads(saved.read_text(encoding="utf-8"))
        actual = {
            feature["id"]: feature["edge_names"]
            for feature in design["features"]
            if feature["id"] in expected
        }
        assert actual == expected
        (body,) = backend.measure()
        assert body.name == body_name and body.closed
        # Independently retained catalog reference, not the current adapter.
        assert body.volume_mm3 == pytest.approx(30855.259738561967, abs=0.05)
        assert body.minimum == pytest.approx((-2.005, 0, -2.01), abs=1e-4)
        assert body.maximum == pytest.approx((133.378113837, 60, 30), abs=1e-4)
        flat = native_query(backend, "sheet.flat_pattern", {"body": body_name})
        assert [abs(bend["angle_deg"]) for bend in flat["bends"]] == pytest.approx(
            [90, 90, 60, 180]
        )
        backend.save(output / "fixed-bracket.sc")


@pytest.mark.parametrize("named", [False, True], ids=["cardinal", "named"])
@pytest.mark.verifies(
    "VER-SC-SHEET-BRACKET-SEMANTIC", id="TEST-SC-SHEET-BRACKET-SEMANTIC"
)
def test_adapter_bracket_semantic_edge_names(
    named, native_case, native_session, native_query
):
    """Given: The retained bracket with cardinal selectors and editable dimensions.
    When: Form, save, reopen and change dimensions beyond the original picks.
    Then: The exact edge identities, bends and independently expected geometry survive.
    """
    output, command = native_case(
        "sheet_bracket_named_edge_names"
        if named
        else "sheet_bracket_semantic_edge_names"
    )
    blank = _bracket_blank()
    height = ParameterIR("long_flange_height_mm", LiteralIR(30), "mm")
    front = (
        Edges.from_profile("side1", sides="top")
        if named
        else Edges.from_anchor(Anchor.TOP + Anchor.FRONT)
    )
    back = Edges.from_anchor(Anchor.TOP + Anchor.BACK)
    right = (
        Edges.from_profile("side2", sides="top")
        if named
        else Edges.from_anchor(Anchor.TOP + Anchor.RIGHT)
    )
    left = (
        Edges.from_profile("side4", sides="top")
        if named
        else Edges.from_anchor(Anchor.TOP + Anchor.LEFT)
    )
    long = Shape3DIR(SheetEdgeFlangeIR(blank, front + back, height, position="inside"))
    end = Shape3DIR(
        SheetEdgeFlangeIR(
            long,
            right,
            20,
            60,
            position="inside",
        )
    )
    model = Shape3DIR(
        SheetHemIR(end, left, 8),
        name="Sheet",
    )
    query = native_query
    saved = output / "semantic-bracket.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((model,)))
        (name,) = executed.created_bodies
        base, long_id, end_id, hem_id = executed.created_features
        expected = {
            long_id: [f"F{base}:side:l1|F{base}:top", f"F{base}:side:l3|F{base}:top"],
            end_id: [f"F{base}:side:l2|F{base}:top"],
            hem_id: [f"F{base}:side:l4|F{base}:top"],
        }
        commands = [c.to_dict() for c in backend.last_commands]
        assert [c["params"]["edges"] for c in commands if "edges" in c["params"]] == [
            [[60, 0, 2], [60, 60, 2]],
            [[120, 30, 2]],
            [[0, 30, 2]],
        ]
        _verify_bracket_shape(backend, query, name, 120, 60)
        _verify_bracket_names(
            backend, query, output / "semantic-initial.json", expected
        )
        backend.save(saved)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(saved)})
        _verify_bracket_shape(backend, query, name, 120, 60)
        # The old right and back XYZ picks are now far from their intended edges.
        for parameter, value, width, depth in (
            ("width_mm", 220, 220, 60),
            ("depth_mm", 140, 220, 140),
            ("width_mm", 120, 120, 140),
            ("depth_mm", 60, 120, 60),
        ):
            edit = query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert edit["errors"] == []
            _verify_bracket_shape(backend, query, name, width, depth)
            _verify_bracket_names(
                backend, query, output / f"{parameter}-{value}.json", expected
            )
        edit = query(
            backend, "parameters.change", {"name": "thickness_mm", "expression": 2.5}
        )
        assert edit["errors"] == []
        (thicker,) = backend.measure()
        assert thicker.closed and thicker.volume_mm3 > 30855.259738561967
        flat = query(backend, "sheet.flat_pattern", {"body": name})
        assert flat["thickness"] == pytest.approx(2.5)
        assert [bend["angle_deg"] for bend in flat["bends"]] == pytest.approx(
            [90, 90, 60, 180]
        )
        _verify_bracket_names(backend, query, output / "thicker.json", expected)
        backend.save(output / "thicker.sc")
    with native_session(
        output, command, "reopen-thicker.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(output / "thicker.sc")})
        (reopened,) = backend.measure()
        assert reopened.closed
        assert reopened.volume_mm3 == pytest.approx(thicker.volume_mm3, abs=0.05)
        edit = query(
            backend, "parameters.change", {"name": "thickness_mm", "expression": 2}
        )
        assert edit["errors"] == []
        _verify_bracket_shape(backend, query, name, 120, 60)
        _verify_bracket_names(backend, query, output / "restored.json", expected)


def _bracket_blank():
    width = ParameterIR("width_mm", LiteralIR(120), "mm")
    depth = ParameterIR("depth_mm", LiteralIR(60), "mm")
    thickness = ParameterIR("thickness_mm", LiteralIR(2), "mm")
    contour = PathIR(
        tuple(
            PathVertexIR(point, f"v{i}")
            for i, point in enumerate(
                ((0, 0), (width, 0), (width, depth), (0, depth)), start=1
            )
        ),
        tuple(LineSegmentIR(f"side{i}") for i in range(1, 5)),
    )
    return Shape3DIR(
        SheetBaseIR(
            SketchIR("Base", Plane.XY, (contour,)),
            SheetRuleIR("Steel 2mm", thickness, 2, 0.44),
        ),
        name="Sheet",
    )


def _verify_bracket_shape(backend, query, name, width, depth):
    (body,) = backend.measure()
    assert body.name == name and body.closed
    assert body.minimum == pytest.approx((-2.005, 0, -2.01), abs=1e-4)
    assert body.maximum == pytest.approx(
        (133.378113837 + width - 120, depth, 30), abs=1e-4
    )
    if (width, depth) == (120, 60):
        assert body.volume_mm3 == pytest.approx(30855.259738561967, abs=0.05)
    else:
        assert body.volume_mm3 > 30855.259738561967
    flat = query(backend, "sheet.flat_pattern", {"body": name})
    assert flat["rule"] == "Steel 2mm" and flat["thickness"] == pytest.approx(2)
    assert flat["flat_size_mm"] == pytest.approx(
        (147.172436292 + width - 120, 113.047786842 + depth - 60, 2), abs=1e-4
    )
    assert [bend["direction"] for bend in flat["bends"]] == ["up", "up", "up", "down"]
    for bend, angle, radius in zip(
        flat["bends"], (90, 90, 60, 180), (2, 2, 2, 0.005), strict=True
    ):
        assert bend["angle_deg"] == pytest.approx(angle)
        assert bend["radius"] == pytest.approx(radius)
        assert bend["allowance"] == pytest.approx(math.radians(angle) * (radius + 0.88))


def _verify_bracket_names(backend, query, path, expected):
    query(
        backend,
        "file.save",
        {"path": str(path.resolve()), "format": "json", "overwrite": True},
    )
    design = json.loads(path.read_text(encoding="utf-8"))
    actual = {
        feature["id"]: feature["edge_names"]
        for feature in design["features"]
        if feature["id"] in expected
    }
    assert actual == expected


@pytest.mark.parametrize("named", [False, True], ids=["cardinal", "named"])
@pytest.mark.verifies("VER-SC-SHEET-EDGE-OWNER", id="TEST-SC-SHEET-EDGE-OWNER")
def test_adapter_semantic_sheet_owner(named, native_case, native_session, native_query):
    """Given: Overlapping sheets with identical local names and a linked occurrence.
    When: Form opposing sides, save, reopen and edit only the first flange.
    Then: Each native history belongs to its exact body and owner.
    """
    output, command = native_case("sheet_named_owner" if named else "sheet_edge_owner")
    height = ParameterIR("owner_height_mm", LiteralIR(20), "mm")
    parts = []
    for label, direction, size in (
        ("Right", Anchor.RIGHT, height),
        ("Left", Anchor.LEFT, 25),
    ):
        blank = _blank(40)
        selection = Edges.from_anchor(Anchor.TOP + direction)
        if named:
            contour = PathIR(
                tuple(
                    PathVertexIR(point, f"v{i}")
                    for i, point in enumerate(
                        ((-40, -20), (40, -20), (40, 20), (-40, 20)), start=1
                    )
                ),
                tuple(LineSegmentIR(f"side{i}") for i in range(1, 5)),
            )
            blank = Shape3DIR(
                SheetBaseIR(
                    SketchIR("Blank", Plane.XY, (contour,)),
                    SheetRuleIR("Sheet Rule", 2, 2),
                ),
                name="Sheet",
            )
            selection = Edges.from_profile(
                "side2" if direction == Anchor.RIGHT else "side4", sides="top"
            )
        model = Shape3DIR(SheetEdgeFlangeIR(blank, selection, size), name="Sheet")
        parts.append(ComponentIR(label, (model,)))
    first, second = parts
    linked = OccurrenceIR(first, "Linked")
    assembly = ComponentIR(
        "Fixture",
        (first, second, linked, PlacementIR(linked, "at", (200, 0, 0))),
        assembly=True,
    )
    query = native_query
    saved = output / "owners.sc"
    with native_session(output, command, role="build") as backend:
        executed = backend.execute(ModelIR((assembly,)))
        owners = [item for item in executed.created_components if item.bodies]
        (copy,) = executed.created_occurrences
        assert len(owners) == 2 and copy.component == owners[0].component
        assert owners[0].bodies != owners[1].bodies
        edge_commands = [
            c.to_dict()["params"]
            for c in backend.last_commands
            if c.to_dict()["command"] == "sheet.flange"
            and c.to_dict()["params"]["type"] == "edge"
        ]
        assert [c["body"] for c in edge_commands] == [o.bodies[0] for o in owners]
        assert [c["edges"] for c in edge_commands] == [[[40, 0, 2]], [[-40, 0, 2]]]
        path = output / "owners.json"
        query(
            backend,
            "file.save",
            {"path": str(path.resolve()), "format": "json", "overwrite": True},
        )
        features = json.loads(path.read_text(encoding="utf-8"))["features"]
        expected = {}
        for owner in owners:
            (base,) = [
                f
                for f in features
                if f["type"] == "sheet_base" and f["component"] == owner.component
            ]
            (flange,) = [
                f
                for f in features
                if f["type"] == "sheet_flange" and f["component"] == owner.component
            ]
            assert flange["body"] == owner.bodies[0]
            (edge_name,) = flange["edge_names"]
            assert edge_name.startswith(f"F{base['id']}:")
            assert edge_name.endswith(f"|F{base['id']}:top")
            expected[flange["id"]] = [edge_name]
        _verify_sheet_edge_owners(backend, query, owners, copy, 20)
        backend.save(saved)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(saved)})
        for value in (20, 32, 20):
            _edit(backend, query, "owner_height_mm", value)
            _verify_sheet_edge_owners(backend, query, owners, copy, value)
            _verify_bracket_names(
                backend, query, output / f"owners-{value}.json", expected
            )


def _verify_sheet_edge_owners(backend, query, owners, copy, height):
    nodes = {
        item["id"]: item for item in query(backend, "component.list", {})["components"]
    }
    for index, owner in enumerate(owners):
        node = nodes[owner.component]
        assert node["bodies"] == list(owner.bodies)
        expected = {owner.occurrence}
        if index == 0:
            expected.add(copy.occurrence)
        assert {item["id"] for item in node["occurrences"]} == expected
        flat = query(backend, "sheet.flat_pattern", {"body": owner.bodies[0]})
        size = height if index == 0 else 25
        developed = 80 + size - 8 + 1.5 * math.pi
        assert sorted(flat["flat_size_mm"][:2]) == pytest.approx([40, developed])
        (bend,) = flat["bends"]
        assert bend["length"] == pytest.approx(40)
        assert bend["angle_deg"] == pytest.approx(90)
    measured = backend.measure()
    assert len(measured) == 3 and all(body.closed for body in measured)
    actual = sorted(body.volume_mm3 for body in measured)
    expected_volumes = sorted(
        80 * (80 + size - 8 + 1.5 * math.pi) for size in (height, 25, height)
    )
    assert actual == pytest.approx(expected_volumes, rel=1e-6)
    origins = sorted(body.minimum[0] for body in measured)
    assert origins == pytest.approx([-40, -40, 160], abs=1e-4)


@pytest.mark.parametrize("side", ["top", "bottom"])
@pytest.mark.verifies("VER-SC-SHEET-NAMED-SKIN", id="TEST-SC-SHEET-NAMED-SKIN")
def test_adapter_named_sheet_skin_direction(
    side, native_case, native_session, native_query
):
    """Given: The same named source rim on opposite original skins.
    When: Add a native flange and save its feature history.
    Then: The exact native skin name and direction agree with the explicit pick.
    """
    output, command = native_case(f"sheet_named_skin_{side}")
    blank = _bracket_blank()
    model = Shape3DIR(
        SheetEdgeFlangeIR(blank, Edges.from_profile("side2", sides=side), 20),
        name="Sheet",
    )
    with native_session(output, command) as backend:
        executed = backend.execute(ModelIR((model,)))
        base, flange = executed.created_features
        (name,) = executed.created_bodies
        expected = (
            f"F{base}:side:l2|F{base}:top"
            if side == "top"
            else f"F{base}:bottom|F{base}:side:l2"
        )
        _verify_bracket_names(
            backend, native_query, output / "skin.json", {flange: [expected]}
        )
        flat = native_query(backend, "sheet.flat_pattern", {"body": name})
        (bend,) = flat["bends"]
        assert bend["direction"] == ("up" if side == "top" else "down")
        (body,) = backend.measure()
        assert body.closed
        if side == "top":
            assert body.maximum[2] == pytest.approx(20)
        else:
            assert body.minimum[2] == pytest.approx(-18)
