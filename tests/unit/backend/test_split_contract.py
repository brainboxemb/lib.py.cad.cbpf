"""Verify neutral split lowering and complete observed material transitions."""

import pytest

from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_fixed_owner,
    validate_transition,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.shape import SplitIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-PLAN", id="TEST-SPLIT-PLAN")
def test_partition_plan_and_exact_binding():
    """Given: An exclusive stock and an unrelated witness.
    When: Plan the neutral partition.
    Then: Bind one exact source to one plane operation and retain all results.
    """
    stock = ShapeIR(BoxIR(20, 8, 6), name="Stock")
    witness = ShapeIR(BoxIR(2, 2, 2), name="Sentinel")
    model = ModelIR((witness, ShapeIR(SplitIR(stock, Plane.YZ))))
    commands, roots = ShapeTranslator().plan_model(model)
    assert len(commands) == 3
    assert roots == (0, 2)
    assert commands[-1].target == 1
    assert commands[-1].result_role == "terminal_split"
    assert commands[-1].command.bind("Stock", None).to_dict() == {
        "command": "solid.split_body",
        "params": {
            "body": "Stock",
            "plane": {"normal": [1, 0, 0], "origin": [0, 0, 0]},
        },
    }


@pytest.mark.verifies(
    "VER-SHAPE-PLANE-PARTITION-UNSUPPORTED-BACKEND", id="TEST-SPLIT-MITCAD"
)
def test_partition_is_not_lowered_as_scalar_on_mitcad():
    """Given: A valid neutral partition.
    When: Request a MitCAD plan.
    Then: Refuse without selecting a member.
    """
    model = ModelIR((ShapeIR(SplitIR(ShapeIR(BoxIR(20, 8, 6)), Plane.YZ)),))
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
        "bodies": ["Stock", "Sentinel", "Completed", "A", "B"],
        "created_bodies": ["A", "B"],
        "changed_bodies": ["Stock"],
        "removed_bodies": [],
        "feature": 42,
    }


def _validate(response, after=None):
    live = {"Stock", "Sentinel"}
    completed = {"Completed"}
    before = observe_fixed_owner(_snapshot(live), 0, live, completed)
    return validate_transition(
        SplitCommand(Plane.YZ).bind("Stock", None),
        response,
        target="Stock",
        tool=None,
        live=live,
        completed=completed,
        expected_name=None,
        native_owner=None,
        fixed_owner_before=before,
        fixed_owner_after=after
        if after is not None
        else _snapshot(("Stock", "Sentinel", "A", "B")),
    )


@pytest.mark.verifies("VER-SC-SHAPE-PLANE-PARTITION-EFFECT", id="TEST-SPLIT-EFFECT")
def test_partition_retains_every_observed_piece():
    """Given: A split creating two pieces in addition to the retained source.
    When: Validate all effects and definition membership.
    Then: Preserve the complete ordered result and managed feature.
    """
    assert _validate(_response()) == ValidatedTransition(
        ("Stock", "A", "B"), ("Stock",), 42, None
    )


@pytest.mark.parametrize(
    "changes",
    [
        {"changed_bodies": ["Stock", "Sentinel"]},
        {"created_bodies": ["A", "A"]},
        {"created_bodies": ["A", "Completed"]},
        {"created_bodies": []},
        {"removed_bodies": ["Stock"]},
        {"feature": None},
        {"bodies": ["Stock", "Sentinel", "A", "B"]},
    ],
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-PLANE-PARTITION-EFFECT", id="TEST-SPLIT-EFFECT-INVALID"
)
def test_partition_rejects_invalid_effects(changes):
    """Given: Inconsistent or foreign material effects.
    When: Validate the operation response.
    Then: Reject without accepting any incomplete partition.
    """
    with pytest.raises(ForgeError):
        _validate(_response() | changes)


@pytest.mark.verifies(
    "VER-SC-SHAPE-PLANE-PARTITION-EFFECT", id="TEST-SPLIT-EFFECT-OWNER"
)
def test_partition_rejects_foreign_definition_membership():
    """Given: An otherwise valid response with a piece in another owner.
    When: Validate the owner transition.
    Then: Reject the misplaced material.
    """
    with pytest.raises(ForgeError):
        _validate(
            _response(), _snapshot(("Stock", "Sentinel", "A"), ("Completed", "B"))
        )
