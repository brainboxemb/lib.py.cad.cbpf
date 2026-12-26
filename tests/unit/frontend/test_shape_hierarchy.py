"""Verify geometry classification and solid-only operands."""

import pytest

from cbpf import Box, Circle2D, Sketch, cut
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.shapes.shape import Shape
from cbpf.frontend.shapes.shape2d import Shape2D
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.shared.diagnostics import ForgeError


def test_geometry_classes_share_shape_base() -> None:
    """Given: Independent 2D and 3D geometry and a completed sketch.
    When: Inspect their frontend types and IR definitions.
    Then: Both geometry types inherit Shape, Sketch does not, and IR identity is retained.
    """
    with collect_roots():
        circle = Circle2D(d=4)
        box = Box(2, 3, 4)
        with Sketch() as sketch:
            Circle2D(d=2)
        assert isinstance(circle, Shape) and isinstance(circle, Shape2D)
        assert isinstance(box, Shape) and isinstance(box, Shape3D)
        assert not isinstance(circle, Shape3D)
        assert not isinstance(box, Shape2D)
        assert not isinstance(sketch, Shape)
        assert circle.to_ir() is circle.to_ir()
        assert box.to_ir() is box.to_ir()


def test_solid_cut_does_not_accept_planar_geometry() -> None:
    """Given: Two solids and a planar expression in the same model.
    When: Attempt a joint cut with the planar expression as tool.
    Then: Reject the operand without changing the registered roots.
    """
    with collect_roots() as roots:
        first = Box(2, 3, 4)
        second = Box(2, 3, 4)
        circle = Circle2D(d=2)
        before = tuple(roots.values())
        with pytest.raises(ForgeError) as caught:
            cut(targets=(first, second), tool=circle)
        assert caught.value.code == "INVALID_BOOLEAN"
        assert tuple(roots.values()) == before
