"""Cut-vertex selection uses the exact tool, never the material receiver."""

import pytest

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.shape import BooleanIR, EdgeModifierIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane


@pytest.mark.verifies("VER-CUTEDGE-PLAN", id="TEST-CUTEDGE-PLAN")
def test_cut_vertex_plan_retains_exact_tool_source():
    """Given: A finite straight contour cut on a primitive receiver.
    When: Plan a named vertex modifier and an ordinary modifier.
    Then: Only the named modifier demands the actual cut tool's extrusion.
    """
    contour = ContourIR(
        tuple(
            ContourVertexIR(point, name)
            for point, name in zip(
                ((-2, -2), (2, -2), (2, 2), (-2, 2)), "abcd", strict=True
            )
        ),
        tuple(LineSegmentIR(name) for name in "abcd"),
    )
    receiver = ShapeIR(BoxIR(20, 20, 20))
    tool = ShapeIR(ExtrudeIR(SketchIR("Cut", Plane.XY, (contour,)), 10))
    cut = ShapeIR(BooleanIR(receiver, tool, "cut"))
    for selector in (Edges.from_vertices("b"), Edges.VERTICAL):
        root = ShapeIR(EdgeModifierIR(cut, 1, selector))
        plan = ShapeTranslator().translate(ModelIR((root,)))
        modifier = plan[-1]
        assert modifier.target is not None
        combine = plan[modifier.target]
        assert isinstance(combine.command, CombineCommand)
        assert combine.command.operation == "cut"
        if selector.kind == "vertices":
            assert modifier.named_source == combine.tool
            assert combine.tool is not None
            assert plan[combine.tool].extrusion is not None
            (pick,) = modifier.named_picks
            assert (pick.name, pick.curve, pick.previous) == ("b", "b", "a")
        else:
            assert modifier.named_source is None and not modifier.named_picks
    moved = ShapeIR(BooleanIR(receiver, tool.translated(1, 0, 0), "cut"))
    root = ShapeIR(EdgeModifierIR(moved, 1, Edges.from_vertices("b")))
    with pytest.raises(ForgeError):
        ShapeTranslator().translate(ModelIR((root,)))
