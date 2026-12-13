"""First complete-set operand contract using the existing execution ledger."""

from dataclasses import replace

import pytest

from cbpf.backend.execution import BodyExecution
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.results import ValidatedTransition, validate_transition
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR
from cbpf.shared.diagnostics import ForgeError


def test_complete_operand_preserves_order_and_requires_every_member():
    """Given: A prior set, another body and an empty result.
    When: Resolve the complete set and then consume one of its members.
    Then: Preserve the original order; reject absent, empty and stale results.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("B", "A", "C"), feature="Producer")
    execution.record(("Sentinel",))
    execution.record(())
    assert execution.operands(0) == ("B", "A", "C")
    assert execution.feature(0) == "Producer"
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(0)
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(2)
    for index in (-1, 3):
        with pytest.raises(ForgeError, match="Missing earlier"):
            execution.operands(index)
    execution.record(("Replacement",), consumed=("A",))
    before = execution.live
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.live == before
    assert execution.operands(1) == ("Sentinel",)
    assert execution.live == {"B", "C", "Replacement", "Sentinel"}


def _pattern(count):
    seed = ShapeIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    return ShapeIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (count, count),
            (10, 10),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )


@pytest.mark.parametrize("count", [1, 2])
def test_complete_set_plan_keeps_ordinary_source_and_terminal_scalar_policy(count):
    """Given: A body pattern whose current cardinality may be one or four.
    When: Plan the next full-turn ordinary circular pattern.
    Then: Bind the prior producer and request the complete result, not one member.
    """
    first = _pattern(count)
    root = ShapeIR(BodyPatternIR(first, "circular", (2,), (), (0, 0, 1)))
    authored = root.to_dict()
    plan, roots = ShapeTranslator().plan_model(ModelIR((root,)))
    assert root.to_dict() == authored
    assert not root.geometry.has_feature_source
    assert roots == (2,) and len(plan) == 3
    assert plan[1].target == 0
    assert plan[1].target_demand == "single"
    assert plan[1].result_role == "terminal_pattern"
    assert plan[2].target == 1 and plan[2].tool is None
    assert plan[2].target_demand == "complete_set"
    assert plan[2].result_role == "terminal_pattern"
    command = plan[2].command
    assert isinstance(command, PatternCommand)
    assert command.feature_sources == (1,)
    assert command.count == 2
    for source in (first, root):
        moved = ShapeIR(BodyMoveIR(source, (0, 0, 2)))
        with pytest.raises(ForgeError, match="terminal"):
            ShapeTranslator().translate_shape(moved)
    with pytest.raises(ForgeError, match="terminal"):
        ShapeTranslator().plan_model(
            ModelIR((root,)), owner=ComponentIR("Owner", (root,))
        )


@pytest.mark.parametrize(
    "fault", ["wrong-angle", "wrong-count", "wrong-axis", "reverse"]
)
def test_other_set_repeat_modes_remain_outside_the_candidate(fault):
    """Given: A complete result and an unmeasured repeat mode.
    When: Plan that next pattern.
    Then: Reject it without falling back to one body.
    """
    pattern = BodyPatternIR(_pattern(2), "circular", (2,), (), (0, 0, 1))
    changes = {
        "wrong-angle": {"angle": 180},
        "wrong-count": {"counts": (3,)},
        "wrong-axis": {"direction": (1, 0, 0)},
        "reverse": {"reversed": (True,)},
    }
    root = ShapeIR(replace(pattern, **changes[fault]))
    with pytest.raises(ForgeError, match="terminal"):
        ShapeTranslator().translate_shape(root)


def _command():
    return (
        PatternCommand("circular", {"count": 2}, 2, (0,), complete_set=True)
        .bind_set(("B", "A"))
        .bind_features(("ObservedProducer",))
    )


def _response():
    return {
        "bodies": ["Sentinel", "B", "A", "CopyA", "CopyB", "Foreign"],
        "created_bodies": ["CopyA", "CopyB"],
        "changed_bodies": ["A"],
        "removed_bodies": [],
        "feature": 42,
    }


def _validate(command, response):
    return validate_transition(
        command,
        response,
        target=None,
        tool=None,
        live={"A", "B", "Sentinel"},
        completed={"Foreign"},
        expected_name=None,
        native_owner=None,
    )


def test_complete_set_transition_transfers_all_members_and_not_the_sentinel():
    """Given: Two members and a valid response with two additional copies.
    When: Bind the feature and record the validated transition.
    Then: The complete ordered result and unrelated root account for all bodies.
    """
    command = _command()
    assert command.to_dict() == {
        "command": "solid.pattern.circular",
        "params": {"count": 2, "features": ["ObservedProducer"]},
    }
    transition = _validate(command, _response())
    assert transition == ValidatedTransition(
        ("B", "A", "CopyA", "CopyB"), ("B", "A"), 42, None
    )
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("B", "A"))
    execution.record(("Sentinel",))
    execution.record(transition.identities, consumed=transition.consumed)
    assert execution.final((2, 1)) == ("B", "A", "CopyA", "CopyB", "Sentinel")


@pytest.mark.parametrize(
    "patch",
    [
        {"created_bodies": ["CopyA"]},
        {"created_bodies": ["CopyA", "CopyA"]},
        {"created_bodies": ["CopyA", "Foreign"]},
        {"created_bodies": ["CopyA", "A"]},
        {"changed_bodies": ["Sentinel"]},
        {"changed_bodies": ["Foreign"]},
        {"removed_bodies": ["A"]},
        {"bodies": ["B", "A", "CopyA", "CopyB", "Foreign"]},
        {"bodies": ["Sentinel", "A", "CopyA", "CopyB"]},
        {"feature": True},
    ],
)
def test_complete_set_rejects_inexact_effects(patch):
    """Given: A response that violates one body or feature effect.
    When: Validate it against the exact earlier owner-local set.
    Then: Refuse the transition before the ledger can be changed.
    """
    with pytest.raises(ForgeError) as caught:
        _validate(_command(), {**_response(), **patch})
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"


@pytest.mark.parametrize("members", [(), ("A", "A"), ("A", "Foreign")])
def test_invalid_set_binding_or_membership_is_rejected(members):
    """Given: Empty, repeated or foreign handles.
    When: Bind and validate a complete-set repeat.
    Then: Reject the invalid set rather than substituting a scalar operand.
    """
    command = PatternCommand("circular", {}, 2, (0,), complete_set=True)
    if not members or len(set(members)) != len(members):
        with pytest.raises(ValueError):
            command.bind_set(members)
    else:
        bound = command.bind_set(members).bind_features(("ObservedProducer",))
        with pytest.raises(ForgeError, match="complete-set"):
            _validate(bound, _response())
