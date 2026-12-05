"""Owner-local sheet authoring and open chain contracts."""

import pytest

from forge import ForgeError, Parameter, Plane, Rectangle2D, Sketch
from forge.frontend.authoring import collect_roots
from forge.ir.model import ModelIR
from forge.ir.sheet_metal import SheetBaseIR, SheetContourFlangeIR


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
