"""Check public ScalePivot authoring, exact dependencies and refusal."""

import pytest

from cbpf import Anchor, Box, Cone, ForgeError, Parameter, ScalePivot, Sphere
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import ScaleIR


@pytest.mark.verifies(
    "VER-SHAPE-ASSOCIATIVE-SCALE-INTENT", id="TEST-ASSOCIATIVE-SCALE-INTENT"
)
def test_associated_scale_authoring():
    """Given: A parameterized corner-anchored Box and independent witness.
    When: Author associated scale and rotation.
    Then: Preserve source identity and symbolic authored origin.
    """
    with collect_roots() as roots:
        length = Parameter("length_mm", 20)
        factor = Parameter("factor_n", 0.5)
        stock = Box(length, 10, 4, anchor=Anchor.FRONT_BOTTOM_LEFT)
        witness = Box(2, 2, 2).move(y=50)
        selected = ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
        result = stock.scale(factor, origin=selected)
        assert tuple(roots.values()) == (witness, result)
        intent = result.to_ir().geometry
        assert isinstance(intent, ScaleIR)
        assert intent.source is stock.to_ir()
        assert intent.origin is selected
        assert intent.to_dict()["origin"] == {
            "type": "vertex",
            "anchor": "back_top_right",
        }
        assert tuple(map(scalar_value, intent.pivot_coordinates())) == (20, 10, 4)
        assert tuple(map(scalar_value, intent.origin_coordinates())) == (10, 5, 2)
        final = result.scale((2, 1, 1), origin=ScalePivot.center()).rotate(z=90)
        assert tuple(map(scalar_value, final.to_ir().origin_coordinates())) == (5, 5, 2)
        model = ModelIR((witness.to_ir(), final.to_ir()))
        assert {p.name: p.unit for p in model.parameters} == {
            "length_mm": "mm",
            "factor_n": "",
        }


@pytest.mark.parametrize("anchor", [Anchor.CENTER, Anchor.TOP, Anchor.BOTTOM_LEFT])
@pytest.mark.verifies(
    "VER-SHAPE-ASSOCIATIVE-SCALE-INTENT", id="TEST-ASSOCIATIVE-SCALE-INVALID-CORNER"
)
def test_scale_vertex_requires_full_corner(anchor):
    """Given: A face, edge or center anchor.
    When: Author a vertex selector.
    Then: Reject an incomplete corner.
    """
    with pytest.raises(ForgeError, match="complete Box corner"):
        ScalePivot.vertex(anchor)


@pytest.mark.parametrize("kind", ["sphere_vertex", "cone_center", "boolean_center"])
@pytest.mark.verifies(
    "VER-SHAPE-ASSOCIATIVE-SCALE-INTENT", id="TEST-ASSOCIATIVE-SCALE-SOURCE-REFUSAL"
)
def test_associated_scale_refuses_unsupported_source(kind):
    """Given: Geometry outside the associated selector scope.
    When: Author the scale.
    Then: Refuse it without consuming the current root.
    """
    with collect_roots() as roots:
        if kind == "sphere_vertex":
            stock = Sphere(6)
            pivot = ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)
        elif kind == "cone_center":
            stock = Cone(d=6, h=8, top_d=2)
            pivot = ScalePivot.center()
        else:
            stock = Box(10, 10, 10) - Box(2, 2, 2)
            pivot = ScalePivot.center()
        with pytest.raises(ForgeError):
            stock.scale(2, origin=pivot)
        assert tuple(roots.values()) == (stock,)
