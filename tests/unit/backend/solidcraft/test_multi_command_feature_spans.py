"""Test-first logical operation span contracts for Change 0410.

Exact logical membership is checked independently of physical feature names.
"""

import pytest

from cbpf.backend.solidcraft.commands.mirror import FeatureMirrorCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.shape import (
    BodyPatternIR,
    BooleanIR,
    EdgeModifierIR,
    FeatureMirrorIR,
    Shape3DIR,
)
from cbpf.ir.sketch import LineSegmentIR, PathIR, PathVertexIR, Rectangle2DIR, SketchIR
from cbpf.shared.geometry import Edges, Plane


@pytest.mark.parametrize(
    "kind", ["linear", "rectangular", "circular", "path", "mirror"]
)
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.verifies("VER-SOLPAT-SPAN-PLAN", id="TEST-SOLPAT-SPAN-PLAN")
def test_composite_cut_and_modifier_preserve_complete_span(kind, reverse):
    """Given: A logical two-cutter operation and one dependent modifier.
    When: Repeat both logical sources in either order.
    Then: Bind the three actual commands in timeline order on one receiver.
    """
    base = Shape3DIR(BoxIR(120, 100, 10))
    a = Shape3DIR(CylinderIR(6, 20), position=(15, 15, 0))
    b = Shape3DIR(CylinderIR(4, 20), position=(25, 15, 0))
    tool = Shape3DIR(BooleanIR(a, b, "join"))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    bevel = Shape3DIR(
        EdgeModifierIR(cut, 0.5, Edges("points", points=((18, 15, 5),)), kind="chamfer")
    )
    refs = (0, 1) if reverse else (1, 0)
    if kind == "mirror":
        intent = FeatureMirrorIR(bevel, Plane.YZ, refs)
    else:
        counts = (2,)
        spacing = (20,)
        args: dict = {"operation_refs": refs}
        if kind == "rectangular":
            counts = (2, 2)
            spacing = (20, 20)
            args.update(
                direction2=(0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
            )
        elif kind == "circular":
            spacing = ()
        elif kind == "path":
            points = ((0, 0), (20, 0), (20, 20), (0, 20))
            args["path"] = SketchIR(
                "Guide",
                Plane.XY,
                (
                    PathIR(
                        tuple(PathVertexIR(p, f"v{i}") for i, p in enumerate(points)),
                        tuple(LineSegmentIR(f"s{i}") for i in range(4)),
                    ),
                ),
            )
        direction = (0, 0, 1) if kind == "circular" else (1, 0, 0)
        intent = BodyPatternIR(bevel, kind, counts, spacing, direction, **args)
    assert intent.to_dict()["operation_refs"] == [1, 0]
    plan = ShapeTranslator().translate_shape(Shape3DIR(intent))
    assert len(plan) == 5
    assert tuple(step.target for step in plan[1:]) == (0, 1, 2, 3)
    assert all(step.tool is None for step in plan)
    assert all(step.pattern_source for step in plan[1:4])
    assert isinstance(plan[-1].command, (PatternCommand, FeatureMirrorCommand))
    assert plan[-1].command.feature_sources == (1, 2, 3)


@pytest.mark.parametrize("kind", ["rectangular", "mirror"])
@pytest.mark.verifies(
    "VER-SOLPAT-ADDITIVE-GROUP-PLAN", id="TEST-SOLPAT-ADDITIVE-GROUP-PLAN"
)
@pytest.mark.parametrize("producer", ["cylinder", "box", "extrude"])
def test_dependent_additive_group_preserves_join_cut_modifier(kind, producer):
    """Given: A raised boss, through cut and rim chamfer on one receiver.
    When: Repeat the entire dependent group.
    Then: Bind the exact join, cut and modifier, without independent tool bodies.
    """
    base = Shape3DIR(BoxIR(120, 100, 10))
    if producer == "cylinder":
        boss = Shape3DIR(CylinderIR(12, 6), position=(20, 15, 7))
    elif producer == "box":
        boss = Shape3DIR(BoxIR(12, 12, 6), position=(20, 15, 7))
    else:
        sketch = SketchIR(
            "Post", Plane.XY, (Rectangle2DIR(12, 12, (20, 15)),), offset=4
        )
        boss = Shape3DIR(ExtrudeIR(sketch, 6))
    raised = Shape3DIR(BooleanIR(base, boss, "join"))
    cutter = Shape3DIR(CylinderIR(4, 30), position=(20, 15, 0))
    drilled = Shape3DIR(BooleanIR(raised, cutter, "cut"))
    bevel = Shape3DIR(
        EdgeModifierIR(
            drilled, 0.5, Edges("points", points=((22, 15, 10),)), kind="chamfer"
        )
    )
    intent = (
        FeatureMirrorIR(bevel, Plane.YZ, (2, 1, 0))
        if kind == "mirror"
        else BodyPatternIR(
            bevel,
            "rectangular",
            (2, 1),
            (20, 20),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(2, 1, 0),
        )
    )
    plan = ShapeTranslator().translate_shape(Shape3DIR(intent))
    assert len(plan) == 5
    assert tuple(step.target for step in plan[1:]) == (0, 1, 2, 3)
    assert all(step.tool is None for step in plan)
    assert plan[1].command.operation == "join"
    assert plan[2].command.operation == "cut"
    assert plan[-1].command.feature_sources == (1, 2, 3)
