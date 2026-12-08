"""Owner-local sheet authoring and open chain contracts."""

import pytest

from cbpf import (
    Anchor,
    Box,
    Circle2D,
    CounterboreHole,
    Edges,
    ForgeError,
    Hole,
    Parameter,
    Plane,
    Polygon2D,
    Rectangle2D,
    Sketch,
    Vector,
)
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.ir.sheet_metal import (
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
)


def test_sheet_base_replaces_sketch_root():
    """Given: A completed closed sketch and one editable thickness.
    When: Load a model that consumes the sketch as native sheet material.
    Then: Exactly one sheet root remains, with the original sketch intent.
    """
    thickness = Parameter("thickness_mm", 2)
    with collect_roots() as roots:
        with Sketch("Blank") as sketch:
            Rectangle2D(80, 40)
        shape = sketch.sheet_metal(thickness=thickness, bend_radius=2)
        assert tuple(roots.values()) == (shape,)
    model = ModelIR((shape.to_ir(),))
    (root,) = model.objects
    assert isinstance(root.geometry, SheetBaseIR)
    assert root.geometry.blank.name == "Blank"
    assert [p.name for p in model.parameters] == ["thickness_mm"]


def test_open_chain_consumption_and_symbolic_identity():
    """Given: A standalone XZ sketch and an editable line endpoint.
    When: Complete an open chain and create its contour flange.
    Then: Retain the exact sketch and parameter without closing the path.
    """
    height = Parameter("height_mm", 30)
    with Sketch("Contour", plane=Plane.XZ) as sketch:
        builder = sketch.chain(start=(0, 0))
        builder.line_to((35, 0)).tangent_arc_to((40, 5))
        builder.line_to((40, height))
        contour = builder.finish()
    shape = contour.contour_flange(distance=50, thickness=2.5, bend_radius=2.5)
    intent = shape.to_ir().geometry
    assert isinstance(intent, SheetContourFlangeIR)
    assert intent.contour is sketch.to_ir()
    assert intent.contour.open_chain.points[-1][1] is height.ir
    with pytest.raises(ForgeError, match="Open chain is not a closed profile"):
        sketch.extrude(10)
    with pytest.raises(ForgeError, match="standalone closed XY"):
        sketch.sheet_metal(thickness=2, bend_radius=2)


def test_open_chain_must_finish_and_remain_open():
    """Given: An unfinished chain, then a chain returning to its start.
    When: Exit the sketch or finish a closed chain.
    Then: Reject both without constructing a hidden closing edge.
    """
    with pytest.raises(ForgeError, match="Finish the open chain"):
        with Sketch("Unfinished") as sketch:
            sketch.chain(start=(0, 0)).line_to((20, 0))
    with pytest.raises(ForgeError, match="remain open"):
        with Sketch("Closed") as sketch:
            sketch.chain(start=(0, 0)).line_to((20, 0)).line_to((0, 0)).finish()


def test_open_chain_rejects_mixed_entities_and_symbolic_arc_end():
    """Given: A chain with a preceding line in an active Sketch.
    When: Add a closed profile or a symbolic tangent endpoint.
    Then: Reject the unsupported geometry before changing the chain.
    """
    with Sketch("Contour") as sketch:
        chain = sketch.chain(start=(0, 0)).line_to((35, 0))
        with pytest.raises(ForgeError, match="mix an open chain"):
            Rectangle2D(5, 5)
        with pytest.raises(ForgeError, match="fixed endpoint"):
            chain.tangent_arc_to((40, Parameter("height_mm", 5)))
        chain.tangent_arc_to((40, 5)).finish()


def test_fold_line_consumes_exact_sketch_and_sheet_roots():
    """Given: A sheet blank and a completed one-line sketch.
    When: Fold with an editable angle.
    Then: Retain the exact source and sketch; only the folded root remains.
    """
    angle = Parameter("angle_deg", 90)
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Fold line") as sketch:
            line = sketch.line(start=(20, -20), end=(20, 20))
        folded = sheet.fold(line=line, angle=angle, fixed=(-30, 0))
        assert tuple(roots.values()) == (folded,)
    intent = folded.to_ir().geometry
    assert isinstance(intent, SheetFoldIR)
    assert intent.source is sheet.to_ir()
    assert intent.line is sketch.to_ir()
    assert intent.angle is angle.ir
    assert intent.fixed == (-30, 0, 0)


def test_sheet_fixed_fold_and_flange_preserve_receiver_history():
    """Given: One completed native sheet blank.
    When: Author fixed-point fold followed by an edge flange.
    Then: Keep the exact immutable receiver chain and scalar dimensions.
    """
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        folded = sheet.fold(line=[(20, -20), (20, 20)])
        flange = folded.flange(edges=[(20, 0, 20)], height=12)
        assert tuple(roots.values()) == (flange,)
    fold = folded.to_ir().geometry
    intent = flange.to_ir().geometry
    assert isinstance(fold, SheetFoldIR)
    assert fold.line == ((20, -20, 0), (20, 20, 0))
    assert isinstance(intent, SheetEdgeFlangeIR)
    assert intent.source is folded.to_ir()
    assert intent.edges == ((20, 0, 20),)
    assert intent.height == 12


def test_fold_rejects_non_sheet_and_unfinished_line():
    """Given: A solid and a separate valid sheet.
    When: Fold the solid or use a line before its Sketch completes.
    Then: Reject invalid intent without replacing the authored sheet.
    """
    with pytest.raises(ForgeError, match="existing sheet"):
        Box(80, 40, 2).fold(line=((20, -20), (20, 20)))
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Fold") as sketch:
            line = sketch.line(start=(20, -20), end=(20, 20))
            with pytest.raises(ForgeError, match="Complete the Sketch"):
                sheet.fold(line=line)
            assert tuple(roots.values()) == (sheet,)


def test_sheet_hem_and_perforation_keep_exact_source():
    """Given: A sheet and editable hem length and hole pitch.
    When: Author a hem followed by manufacturing perforation.
    Then: Preserve the receiver chain and scalar identity, not a cut body.
    """
    length = Parameter("length_mm", 12)
    pitch = Parameter("pitch_mm", 10)
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        hem = sheet.hem(edges=[(40, 0, 2)], length=length, gap=4)
        result = hem.perforate(diameter=5, pitch=pitch, pattern="square")
        assert tuple(roots.values()) == (result,)
    first = hem.to_ir().geometry
    last = result.to_ir().geometry
    assert isinstance(first, SheetHemIR)
    assert isinstance(last, SheetPerforateIR)
    assert first.source is sheet.to_ir()
    assert first.length is length.ir
    assert last.source is hem.to_ir()
    assert last.pitch is pitch.ir
    assert last.margin is None


def test_sheet_path_flange_consumes_owned_chain():
    """Given: A sheet and a completed XZ path with an editable endpoint.
    When: Apply a native path flange.
    Then: Consume both roots and preserve the original sketch and parameter.
    """
    endpoint = Parameter("endpoint_mm", 14)
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Path", plane=Plane.XZ) as sketch:
            path = sketch.chain(start=(40, 2)).line_to((40, endpoint)).finish()
        result = sheet.path_flange(edge=(40, 0, 2), path=path, radius=3)
        assert tuple(roots.values()) == (result,)
    intent = result.to_ir().geometry
    assert isinstance(intent, SheetPathFlangeIR)
    assert intent.source is sheet.to_ir()
    assert intent.path is sketch.to_ir()
    assert intent.path.open_chain.points[-1][1] is endpoint.ir


def test_path_flange_rejects_arc_without_consuming_roots():
    """Given: A completed open chain containing an arc.
    When: Author a path flange.
    Then: Reject it without consuming either original root.
    """
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Path", plane=Plane.XZ) as sketch:
            path = (
                sketch.chain(start=(0, 0))
                .line_to((35, 0))
                .tangent_arc_to((40, 5))
                .finish()
            )
        with pytest.raises(ForgeError, match="line-only"):
            sheet.path_flange(edge=(40, 0, 2), path=path)
        assert tuple(roots.values()) == (sheet, sketch)


def test_sheet_public_cut_pattern_fold_keeps_exact_source():
    """Given: One sheet and an owned multi-profile sketch.
    When: Cut, pattern the applied tool and fold using ordinary Shape methods.
    Then: The final root retains the original native sheet and pattern source.
    """
    count = Parameter("repeat_count", 2)
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 120)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with Sketch("Openings", offset=2) as sketch:
            Circle2D(d=4).move(x=-15, y=-40)
            Rectangle2D(4, 2).move(x=-15, y=-30)
        cutter = sketch.extrude(-4)
        cut = sheet - cutter
        repeated = cut.rectangular_pattern(cutter, count=(1, count), spacing=(10, 40))
        result = repeated.fold(line=((20, -60), (20, 60)), fixed=(-30, 0, 0))
        assert tuple(roots.values()) == (result,)
    fold = result.to_ir().geometry
    assert isinstance(fold, SheetFoldIR)
    pattern = fold.source.geometry
    assert isinstance(pattern, BodyPatternIR)
    assert pattern.counts[1] is count.ir
    assert pattern.feature_source() is cut.to_ir()
    assert isinstance(pattern.source.geometry, BooleanIR)
    assert pattern.source.geometry.left is sheet.to_ir()


def test_ordinary_counterbore_and_hole_on_native_sheet():
    """Given: A sheet blank and the ordinary public counterbore and hole API.
    When: Drill before forming, fold and drill again.
    Then: Retain the exact source chain without a new sheet API.
    """
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        bored = sheet + CounterboreHole(
            d=3.2,
            counterbore_d=4,
            counterbore_depth=0.4,
            through_all=True,
            direction=Vector(0, 0, 1),
        ).at(-20, 0, 0)
        folded = bored.fold(line=((20, -20), (20, 20)), angle=90, fixed=(-30, 0))
        result = folded + Hole(d=3.2, direction=Vector(0, 0, -1)).at(0, 0, 2)
        assert tuple(roots.values()) == (result,)
    assert result.to_ir().geometry.source is folded.to_ir()
    assert folded.to_ir().geometry.source is bored.to_ir()


@pytest.mark.parametrize(
    "anchor", [Anchor.TOP, Anchor.TOP + Anchor.LEFT + Anchor.FRONT]
)
def test_sheet_invalid_anchor_keeps_receiver(anchor):
    """Given: A sheet and an anchor that does not identify an edge.
    When: Attempt to flange or hem.
    Then: Reject without replacing the original root.
    """
    with collect_roots() as roots:
        with Sketch("Blank") as blank:
            Rectangle2D(80, 40)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        with pytest.raises(ForgeError, match="two orthogonal"):
            sheet.flange(edges=anchor, height=20)
        with pytest.raises(ForgeError, match="two orthogonal"):
            sheet.hem(edges=anchor, length=12)
        assert tuple(roots.values()) == (sheet,)


def test_named_sheet_skin_owner():
    """Given: A named blank and an independent identical contour.
    When: Form a flange and a hem using original typed segment references.
    Then: Preserve the explicit skin and reject a foreign or implicit skin.
    """
    with collect_roots() as roots:
        points = [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
        with Sketch("Blank") as blank:
            Polygon2D(points)
        sheet = blank.sheet_metal(thickness=2, bend_radius=2)
        assert sheet.segments.names == ("a", "b", "c", "d")
        foreign = Polygon2D(points)
        with pytest.raises(ForgeError, match="another contour"):
            sheet.flange(
                edges=Edges.from_profile(foreign.segments["a"], sides="top"),
                height=20,
            )
        with pytest.raises(ForgeError, match="single-skin"):
            sheet.hem(edges=Edges.from_profile("a"), length=8)
        selected = Edges.from_profile(sheet.segments["a"], sides="top")
        flange = sheet.flange(edges=selected, height=20)
        result = flange.hem(
            edges=Edges.from_profile(sheet.segments["c"], sides="bottom"),
            length=8,
        )
        assert flange.to_ir().geometry.edges.to_dict()["sides"] == "top"
        assert result.to_ir().geometry.edges.to_dict()["sides"] == "bottom"
        assert result.to_ir().geometry.edges.names == ("c",)
        assert result in roots.values()
