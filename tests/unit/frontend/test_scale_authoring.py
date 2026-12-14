"""Check exact scalar scale authoring and owner-local intent."""

import pytest

from cbpf import Box, ForgeError, Parameter
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.history import Continuity, Relation
from cbpf.ir.shape import ScaleIR


@pytest.mark.verifies("VER-SHAPE-SCALE-INTENT", id="TEST-SCALE-INTENT")
def test_scale_preserves_symbolic_factors_and_source():
    """Given: A named stock with an independent witness.
    When: Author anisotropic scaling about a fixed point.
    Then: Consume only stock and retain exact dimensionless dependencies.
    """
    with collect_roots() as roots:
        stock = Box(20, 10, 4, name="Stock").move(x=10)
        witness = Box(2, 2, 2).move(y=20)
        factor = Parameter("factor_n", 1, unit="")
        result = stock.scale((factor, 0.5, 2), origin=(3, -2, 0))
        assert tuple(roots.values()) == (witness, result)
        intent = result.to_ir().geometry
        assert isinstance(intent, ScaleIR)
        assert intent.source is stock.to_ir()
        assert intent.factor == (factor.ir, 0.5, 2)
        assert intent.origin == (3, -2, 0)
        assert result.name == "Stock"
        assert intent.lineage().relation is Relation.TRANSFORM
        assert intent.lineage().continuity is Continuity.SAME
        model = ModelIR((witness.to_ir(), result.to_ir()))
        assert [(p.name, p.unit) for p in model.parameters] == [("factor_n", "")]


@pytest.mark.parametrize(
    "factor", [0, -1, True, float("inf"), float("nan"), (2, 0), (1, 0, 1)]
)
@pytest.mark.verifies("VER-SHAPE-SCALE-REJECTION", id="TEST-SCALE-FACTOR")
def test_scale_rejects_invalid_factors(factor):
    """Given: One current stock.
    When: Supply a nonpositive, nonfinite or malformed scale factor.
    Then: Reject without consuming the stock.
    """
    with collect_roots() as roots:
        stock = Box(20, 10, 4)
        with pytest.raises(ForgeError):
            stock.scale(factor)
        assert tuple(roots.values()) == (stock,)


@pytest.mark.parametrize("origin", [(0, 0), (0, 0, float("nan")), (True, 0, 0)])
@pytest.mark.verifies("VER-SHAPE-SCALE-REJECTION", id="TEST-SCALE-PIVOT")
def test_scale_rejects_invalid_pivot(origin):
    """Given: One current stock.
    When: Specify an invalid fixed pivot.
    Then: Reject without changing the owner collection.
    """
    with collect_roots() as roots:
        stock = Box(20, 10, 4)
        with pytest.raises(ForgeError):
            stock.scale(2, origin=origin)
        assert tuple(roots.values()) == (stock,)


@pytest.mark.verifies("VER-SHAPE-SCALE-REJECTION", id="TEST-SCALE-UNIT")
def test_scale_rejects_length_factor():
    """Given: A parameter declared in millimeters.
    When: Use it as a scale factor.
    Then: Reject the inconsistent unit role.
    """
    with collect_roots():
        stock = Box(20, 10, 4)
        factor = Parameter("length_mm", 2, unit="mm")
        with pytest.raises(ForgeError) as caught:
            result = stock.scale(factor)
            ModelIR((result.to_ir(),))
        assert caught.value.code == "PARAMETER_UNIT_MISMATCH"


@pytest.mark.verifies("VER-SHAPE-SCALE-REJECTION", id="TEST-SCALE-OWNER")
def test_scale_rejects_foreign_or_stale_source():
    """Given: A consumed source and separate component owner.
    When: Scale either stale or foreign material.
    Then: Keep the current owner roots unchanged.
    """
    with collect_roots() as roots:
        stock = Box(20, 10, 4)
        current = stock.move(x=5)
        with pytest.raises(ForgeError):
            stock.scale(2)
        with collect_component() as local:
            witness = Box(2, 2, 2)
            with pytest.raises(ForgeError) as caught:
                current.scale(2)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(local.values()) == (witness,)
        assert tuple(roots.values()) == (current,)


@pytest.mark.parametrize("action", ["move", "fillet", "center", "reuse"])
@pytest.mark.verifies("VER-SHAPE-SCALE-REJECTION", id="TEST-SCALE-TERMINAL")
def test_initial_scale_refuses_unverified_continuation(action):
    """Given: A completed scale operation.
    When: Request a deferred datum, continuation or independent source reuse.
    Then: Refuse without changing final authored roots.
    """
    with collect_roots() as roots:
        stock = Box(20, 10, 4)
        result = stock.scale(2)
        with pytest.raises(ForgeError):
            if action == "move":
                result.move(x=1)
            elif action == "fillet":
                result.fillet(1)
            elif action == "center":
                result.center
            else:
                ModelIR((stock.to_ir(), result.to_ir()))
        assert tuple(roots.values()) == (result,)
