"""Check affine authored origin and bounded scale-transform composition."""

import pytest

from cbpf import Anchor, Box, ForgeError, Parameter
from cbpf.frontend.authoring import collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import parameter_references
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.ir.shape import BodyMoveIR, BodyRotateIR, ScaleIR


@pytest.mark.parametrize("explicit_units", [False, True])
@pytest.mark.verifies(
    "VER-SHAPE-SCALE-COMPOSITION-INTENT", id="TEST-SCALE-COMPOSITION-INTENT"
)
def test_ordered_scale_transforms_affine_origin(explicit_units):
    """Given: A displaced bottom-anchored box and two scale factors.
    When: Apply scale, relative move, repeated scale and rotation.
    Then: Preserve the exact parameter identities and transformed authored origin.
    """
    with collect_roots() as roots:
        x = Parameter("position", 10, unit="mm" if explicit_units else None)
        f = Parameter("factor", 1.5, unit="" if explicit_units else None)
        g = Parameter("repeat", 0.75, unit="" if explicit_units else None)
        stock = Box(6, 4, 6, anchor=Anchor.BOTTOM, name="Stock").move(x=x, y=3)
        scaled = stock.scale((f, 0.5, 2), origin=(2, -1, 1))
        moved = scaled.move(x=4, y=-2, z=3)
        repeated = moved.scale(g, origin=(-3, 2, 0))
        result = repeated.rotate(z=30)
        assert tuple(roots.values()) == (result,)
        geometry = result.to_ir().geometry
        assert isinstance(geometry, BodyRotateIR)
        assert geometry.source is repeated.to_ir()
        assert isinstance(repeated.to_ir().geometry, ScaleIR)
        assert repeated.to_ir().geometry.source is moved.to_ir()
        assert isinstance(moved.to_ir().geometry, BodyMoveIR)
        assert moved.to_ir().geometry.source is scaled.to_ir()
        origin = result.to_ir().origin_coordinates()
        assert tuple(scalar_value(value) for value in origin) == pytest.approx(
            (12.75, -0.25, 1.5)
        )
        model = ModelIR((result.to_ir(),))
        assert {p.name: p.unit for p in model.parameters} == {
            "position": "mm",
            "factor": "",
            "repeat": "",
        }
        scalars = tuple(
            (value, "mm") for value in origin if isinstance(value, ScalarIR)
        )
        resolved = resolve_parameters(model.objects, extra_scalars=scalars)
        assert {p.name: p.unit for p in resolved} == {
            p.name: p.unit for p in model.parameters
        }
        refs = {id(ref) for value, _ in scalars for ref in parameter_references(value)}
        assert refs == {id(x.ir), id(f.ir), id(g.ir)}


@pytest.mark.parametrize(
    "operation",
    ["cut", "pattern", "copy", "datum", "material", "at", "split", "direct_ir"],
)
@pytest.mark.verifies(
    "VER-SHAPE-SCALE-COMPOSITION-REJECTION", id="TEST-SCALE-COMPOSITION-REJECTION"
)
def test_scale_transform_chain_does_not_enable_other_consumers(operation):
    """Given: A final move and rotation after a scale.
    When: Request another, unverified geometry consumer or datum.
    Then: Refuse without consuming the chain or bypassing the original guard.
    """
    from cbpf import Plane
    from cbpf.ir.shape import BooleanIR, Shape3DIR

    with collect_roots() as roots:
        chain = Box(6, 4, 6).scale(2).move(x=4).rotate(z=30)
        witness = Box(2, 2, 2)
        with pytest.raises(ForgeError):
            if operation == "cut":
                chain - witness
            elif operation == "pattern":
                chain.linear_pattern(count=2, spacing=20)
            elif operation == "copy":
                chain.copy()
            elif operation == "datum":
                chain.top
            elif operation == "material":
                chain.with_appearance("#FF0000")
            elif operation == "at":
                chain.at(x=1)
            elif operation == "split":
                chain.split(Plane.YZ)
            else:
                ModelIR((Shape3DIR(BooleanIR(chain.to_ir(), witness.to_ir(), "cut")),))
        assert tuple(roots.values()) == (chain, witness)
