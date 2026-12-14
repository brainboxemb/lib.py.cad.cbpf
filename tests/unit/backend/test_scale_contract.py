"""Verify stable material scaling and exact owner effects."""

import pytest

from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_fixed_owner,
    validate_transition,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ConeIR, CylinderIR, ModelIR, ShapeIR, SphereIR, TorusIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR, ScaleIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("uniform", [True, False])
@pytest.mark.verifies("VER-SC-SHAPE-SCALE-PLAN", id="TEST-SCALE-PLAN")
def test_scale_plan_preserves_exact_binding(uniform):
    """Given: An exclusive named box and dimensionless factor.
    When: Plan uniform or XYZ scaling.
    Then: Emit one managed scale preserving expressions and owner-local pivot.
    """
    source = ShapeIR(BoxIR(20, 10, 4), name="Stock")
    factor = ParameterIR("factor_n", LiteralIR(1), "")
    value = factor if uniform else (factor, 0.5, 2)
    result = ShapeIR(ScaleIR(source, value, (3, -2, 0)), name="Stock")
    commands, roots = ShapeTranslator().plan_model(ModelIR((result,)))
    assert roots == (1,)
    assert commands[-1].target == 0
    assert commands[-1].result_role == "single"
    command = commands[-1].command
    assert isinstance(command, ScaleCommand)
    assert command.identity is uniform
    expected = {"factor": "factor_n"} if uniform else {"factors": ["factor_n", 0.5, 2]}
    assert command.bind("Stock", None).to_dict() == {
        "command": "solid.scale",
        "params": {"bodies": ["Stock"], "origin": [3, -2, 0], **expected},
    }


@pytest.mark.parametrize("factor", [1e-9, 1e6])
@pytest.mark.verifies("VER-SC-SHAPE-SCALE-PLAN", id="TEST-SCALE-RANGE")
def test_scale_adapter_rejects_numeric_limits(factor):
    """Given: A positive neutral factor outside SolidCraft's supported range.
    When: Plan the scale.
    Then: Refuse before executing any CAD commands.
    """
    result = ShapeIR(ScaleIR(ShapeIR(BoxIR(20, 10, 4)), factor))
    with pytest.raises(ForgeError, match="1e-9"):
        ShapeTranslator().plan_model(ModelIR((result,)))


@pytest.mark.verifies("VER-SC-SHAPE-SCALE-PLAN", id="TEST-SCALE-SOURCE-SCOPE")
def test_scale_adapter_rejects_unverified_source():
    """Given: A neutral scale of a Boolean result.
    When: Plan with the first bounded adapter.
    Then: Explicitly refuse the unverified source history.
    """
    source = ShapeIR(BooleanIR(ShapeIR(BoxIR(8, 8, 8)), ShapeIR(BoxIR(2, 2, 2)), "cut"))
    result = ShapeIR(ScaleIR(source, 2))
    with pytest.raises(ForgeError, match="stable unannotated analytic primitive"):
        ShapeTranslator().plan_model(ModelIR((result,)))


@pytest.mark.parametrize(
    "primitive",
    [BoxIR(6, 4, 8), CylinderIR(6, 8), SphereIR(6), ConeIR(6, 8, 2), TorusIR(6, 1.5)],
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-PRIMITIVE-SCALE-PLAN", id="TEST-PRIMITIVE-SCALE-PLAN"
)
def test_scale_preserves_analytic_source_operation(primitive):
    """Given: One stable authored analytic primitive.
    When: Plan an anisotropic scale about an offset point.
    Then: Preserve the original primitive command and one managed scale.
    """
    source = ShapeIR(primitive, name="Stock")
    authored = ShapeIR(ScaleIR(source, (2, 0.5, 1), (2, -1, 0)), name="Stock")
    model = ModelIR((authored,))
    original = model.to_dict()
    commands, roots = ShapeTranslator().plan_model(model)
    seed, scale = commands
    assert roots == (1,)
    assert seed.target is None and scale.target == 0
    assert seed.command.to_dict()["command"] != "solid.scale"
    assert isinstance(scale.command, ScaleCommand)
    assert scale.command.bind("Stock", None).to_dict() == {
        "command": "solid.scale",
        "params": {"bodies": ["Stock"], "origin": [2, -1, 0], "factors": [2, 0.5, 1]},
    }
    assert model.to_dict() == original


@pytest.mark.verifies("VER-SHAPE-SCALE-UNSUPPORTED-BACKEND", id="TEST-SCALE-MITCAD")
def test_scale_is_not_lowered_on_mitcad():
    """Given: A valid neutral scale.
    When: Request a MitCAD plan.
    Then: Refuse without changing the authored geometry.
    """
    model = ModelIR((ShapeIR(ScaleIR(ShapeIR(BoxIR(20, 10, 4)), 2)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


def _snapshot(members, completed=("Completed",)):
    return {
        "components": [
            {"id": 0, "bodies": list(members)},
            {"id": 1, "bodies": list(completed)},
        ]
    }


def _response():
    return {
        "bodies": ["Stock", "Sentinel", "Completed"],
        "created_bodies": [],
        "changed_bodies": ["Stock"],
        "removed_bodies": [],
        "feature": 42,
    }


def _validate(response, identity=False, after=None):
    live = {"Stock", "Sentinel"}
    completed = {"Completed"}
    before = observe_fixed_owner(_snapshot(live), 0, live, completed)
    return validate_transition(
        ScaleCommand(1 if identity else 2, (0, 0, 0), identity).bind("Stock", None),
        response,
        target="Stock",
        tool=None,
        live=live,
        completed=completed,
        expected_name=None,
        native_owner=None,
        fixed_owner_before=before,
        fixed_owner_after=after if after is not None else _snapshot(live),
    )


@pytest.mark.parametrize("identity", [True, False])
@pytest.mark.verifies("VER-SC-SHAPE-SCALE-EFFECT", id="TEST-SCALE-EFFECT")
def test_scale_preserves_receiver_identity(identity):
    """Given: An exact receiver and managed scale feature.
    When: Validate identity or changed geometry effects.
    Then: Retain the same receiver and feature.
    """
    response = _response()
    if identity:
        response["changed_bodies"] = []
    assert _validate(response, identity) == ValidatedTransition(
        ("Stock",), ("Stock",), 42, None
    )


@pytest.mark.parametrize(
    "changes",
    [
        {"changed_bodies": ["Stock", "Sentinel"]},
        {"changed_bodies": []},
        {"created_bodies": ["New"]},
        {"removed_bodies": ["Stock"]},
        {"feature": None},
        {"bodies": ["Stock", "Sentinel"]},
    ],
)
@pytest.mark.verifies("VER-SC-SHAPE-SCALE-EFFECT", id="TEST-SCALE-EFFECT-INVALID")
def test_scale_rejects_unexpected_effects(changes):
    """Given: Inconsistent or unrelated scale effects.
    When: Validate the command response.
    Then: Refuse before recording a material result.
    """
    with pytest.raises(ForgeError):
        _validate(_response() | changes)


@pytest.mark.verifies("VER-SC-SHAPE-SCALE-EFFECT", id="TEST-SCALE-EFFECT-OWNER")
def test_scale_rejects_wrong_owner():
    """Given: Valid scale effects but a misplaced receiver.
    When: Verify the observed definition inventory.
    Then: Refuse ownership transfer.
    """
    with pytest.raises(ForgeError):
        _validate(_response(), after=_snapshot(("Sentinel",), ("Completed", "Stock")))
