"""First complete-set operand contract using the existing execution ledger."""

from dataclasses import replace

import pytest

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.results import ValidatedTransition, validate_transition
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyCopyIR, BodyMoveIR, BodyPatternIR, Face
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-ORDER"
)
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
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-PLAN"
)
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
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Seed",))
    members = ("Seed",) if count == 1 else ("Seed", "B", "A", "C")
    execution.record(members, consumed=("Seed",))
    bound, target, tool = plan[2].bind_material(
        execution.operand, execution.operands, execution.fixed_operands
    )
    assert target is None and tool is None
    assert isinstance(bound, PatternCommand) and bound.members == members
    assert bound.bind_features(("ObservedProducer",)).to_dict()["params"][
        "features"
    ] == ["ObservedProducer"]
    execution.record(("Seed",), consumed=("Seed",))
    with pytest.raises(ForgeError, match="complete live operand"):
        plan[2].bind_material(
            execution.operand, execution.operands, execution.fixed_operands
        )
    for source in (first, root):
        moved = ShapeIR(BodyMoveIR(source, (0, 0, 2)))
        with pytest.raises(ForgeError, match="terminal"):
            ShapeTranslator().translate_shape(moved)
    with pytest.raises(ForgeError, match="terminal"):
        ShapeTranslator().plan_model(
            ModelIR((root,)), owner=ComponentIR("Owner", (root,))
        )


@pytest.mark.parametrize(
    ("mode", "supported"),
    [
        ("partial-angle", True),
        ("negative-angle", True),
        ("higher-count", True),
        ("wrong-axis", False),
        ("reverse", False),
        ("center", False),
    ],
)
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-SCOPE"
)
def test_complete_set_repeat_quantity_and_scope(mode, supported):
    """Given: A complete result and a measured or unsupported repeat mode.
    When: Plan that next pattern.
    Then: Preserve the complete operand or reject without scalar fallback.
    """
    pattern = BodyPatternIR(_pattern(2), "circular", (2,), (), (0, 0, 1))
    changes = {
        "partial-angle": {"angle": 180},
        "negative-angle": {"angle": -180},
        "higher-count": {"counts": (3,)},
        "wrong-axis": {"direction": (1, 0, 0)},
        "reverse": {"reversed": (True,)},
        "center": {"alignment": ("center",)},
    }
    root = ShapeIR(replace(pattern, **changes[mode]))
    if supported:
        plan, roots = ShapeTranslator().plan_model(ModelIR((root,)))
        assert roots == (2,) and plan[2].target_demand == "complete_set"
        assert plan[2].target == 1
        command = plan[2].command
        assert isinstance(command, PatternCommand)
        assert command.feature_sources == (1,)
        assert command.params["count"] == root.geometry.counts[0]
        assert command.params["angle"] == root.geometry.angle
    else:
        with pytest.raises(ForgeError, match="terminal"):
            ShapeTranslator().translate_shape(root)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-SYMBOLIC"
)
def test_complete_set_plan_preserves_symbolic_outer_quantities():
    """Given: An ordinary set and symbolic outer count and signed extent.
    When: Plan the next repeat.
    Then: Keep the exact expressions and complete producer dependency.
    """
    count = ParameterIR("outer_count", LiteralIR(3), "")
    angle = ParameterIR("sweep_deg", LiteralIR(-180), "deg")
    root = ShapeIR(
        BodyPatternIR(_pattern(2), "circular", (count,), (), (0, 0, 1), angle=angle)
    )
    authored = root.to_dict()
    plan, roots = ShapeTranslator().plan_model(ModelIR((root,)))
    assert root.to_dict() == authored
    assert roots == (2,) and plan[2].target_demand == "complete_set"
    command = plan[2].command
    assert isinstance(command, PatternCommand)
    assert command.count == 3 and command.feature_sources == (1,)
    assert command.params["count"] == "outer_count"
    assert command.params["angle"] == "sweep_deg"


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


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EFFECT", id="TEST-SOLPAT-COMPLETE-SET-EFFECT"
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
        {"bodies": ["Sentinel", "B", "A", "CopyA", "CopyB"]},
        {"bodies": [*_response()["bodies"], "Unreported"]},
        {"feature": True},
    ],
)
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EFFECT", id="TEST-SOLPAT-COMPLETE-SET-INVALID-EFFECT"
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
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-EFFECT", id="TEST-SOLPAT-COMPLETE-SET-INVALID-BINDING"
)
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


@pytest.mark.parametrize(
    "use", ["producer-root", "seed-root", "second-consumer", "copy", "face", "owner"]
)
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-EXCLUSIVE"
)
def test_complete_set_rejects_independent_authored_source(use):
    """Given: A producer or seed with an independent authored use.
    When: Audit the complete-set material and nonmaterial paths.
    Then: Reject before execution rather than duplicating the producer.
    """
    producer = _pattern(2)
    seed = producer.geometry.source
    root = ShapeIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
    if use == "producer-root":
        other = producer
    elif use == "seed-root":
        other = seed
    elif use == "second-consumer":
        other = ShapeIR(replace(root.geometry))
    elif use == "copy":
        other = ShapeIR(BodyCopyIR(seed))
    elif use == "face":
        sketch = SketchIR("Other", Face(seed, Faces.TOP), (Circle2DIR(2),))
        other = ShapeIR(ExtrudeIR(sketch, 2))
    else:
        other = ComponentIR("Other", (producer,))
    with pytest.raises(ForgeError, match="complete-set producer.*exclusive"):
        ShapeTranslator().validate_pattern_tool_uses(ModelIR((root, other)))


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-INDEPENDENT"
)
def test_equal_independent_sets_have_distinct_authored_identity():
    """Given: Two equal-valued but independently authored body sets.
    When: Audit their complete-set consumers.
    Then: Neither consumes an alias of the other merely by geometric equality.
    """
    left, right = _pattern(2), _pattern(2)
    roots = tuple(
        ShapeIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
        for producer in (left, right)
    )
    assert left is not right and left.to_dict() == right.to_dict()
    ShapeTranslator().validate_pattern_tool_uses(ModelIR(roots))


@pytest.mark.parametrize("target", ["producer", "repeat"])
@pytest.mark.parametrize("annotation", ["name", "appearance"])
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-PLAN", id="TEST-SOLPAT-COMPLETE-SET-ANNOTATION"
)
def test_complete_set_rejects_named_or_annotated_results(target, annotation):
    """Given: A name or appearance on either complete-set result.
    When: Plan the ordinary nested repeat.
    Then: Reject the unsupported annotation before executing any command.
    """
    kwargs = {"name": "Set"} if annotation == "name" else {"appearance": "#FF0000"}
    producer = _pattern(2)
    if target == "producer":
        producer = replace(producer, **kwargs)
    repeat = ShapeIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
    if target == "repeat":
        repeat = replace(repeat, **kwargs)
    with pytest.raises(ForgeError, match="terminal|Presentation"):
        ShapeTranslator().translate_shape(repeat)


@pytest.mark.parametrize("transfer", ["retained", "recreated", "partial-recreated"])
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-STALE"
)
def test_complete_operand_rejects_stale_result_with_live_names(transfer):
    """Given: A complete result and later ownership of one or more handles.
    When: Resolve the old result after the same display names are live again.
    Then: Reject its stale ownership without losing current results or history.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A", "B"), feature="Producer")
    execution.record(("Sentinel",))
    if transfer == "retained":
        execution.record(("B", "A", "C"), consumed=("A", "B"), feature="Repeat")
        current = 2
        expected = ("B", "A", "C")
    elif transfer == "recreated":
        execution.record((), consumed=("A", "B"))
        execution.record(("B", "A"), feature="Repeat")
        current = 3
        expected = ("B", "A")
    else:
        execution.record((), consumed=("A",))
        execution.record(("A",), feature="Repeat")
        current = 3
        expected = ("A",)

    before = execution.live
    assert execution.operands(current) == expected
    assert execution.operands(1) == ("Sentinel",)
    assert execution.feature(0) == "Producer"
    assert execution.feature(current) == "Repeat"
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.live == before


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-OWNER"
)
def test_complete_operand_is_independent_of_handle_type_and_owner():
    """Given: Two owner scopes with equal opaque integer body handles.
    When: Transfer the first owner's result and inspect the second owner.
    Then: The second owner and both historical feature bindings are independent.
    """
    left: BodyExecution[int, int] = BodyExecution()
    right: BodyExecution[int, int] = BodyExecution()
    left.record((10, 20), feature=100)
    right.record((10, 20), feature=200)
    left.record((20, 10), consumed=(10, 20), feature=101)

    assert left.operands(1) == (20, 10)
    assert right.operands(0) == (10, 20)
    assert left.feature(0) == 100
    assert right.feature(0) == 200
    assert left.feature(1) == 101
    with pytest.raises(ForgeError, match="complete live operand set"):
        left.operands(0)
    assert left.live == right.live == {10, 20}


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-EMPTY"
)
def test_empty_and_no_result_are_not_complete_operands():
    """Given: A valid empty material result and an operation with no result.
    When: Resolve either as a complete operand.
    Then: Reject both, while preserving their independent feature histories.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record((), feature="Empty")
    execution.record(None, feature="NoResult")
    assert execution.final((0,)) == ()
    for index in (0, 1):
        with pytest.raises(ForgeError, match="complete live operand set"):
            execution.operands(index)
    for index in (-1, 2):
        with pytest.raises(ForgeError, match="Missing earlier"):
            execution.operands(index)
    assert execution.feature(0) == "Empty"
    assert execution.feature(1) == "NoResult"


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-ATOMIC"
)
def test_failed_transfer_preserves_complete_set():
    """Given: A complete result and an independently owned body.
    When: An invalid transition attempts to take the unrelated body.
    Then: Keep both operands and do not commit a new feature binding.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A", "B"), feature="First")
    execution.record(("C",), feature="Other")
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(("C",), consumed=("A", "B"), feature="Bad")
    assert execution.operands(0) == ("A", "B")
    assert execution.operands(1) == ("C",)
    assert execution.final((0, 1)) == ("A", "B", "C")
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(2)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-COPY"
)
def test_nonconsuming_copy_preserves_complete_source():
    """Given: An existing set and a separate copy with distinct handles.
    When: Resolve both complete operands.
    Then: Preserve the original and the independent copy in authored order.
    """
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10, 20), feature=1)
    execution.record((30, 40), feature=2)
    assert execution.operands(0) == (10, 20)
    assert execution.operands(1) == (30, 40)
    assert execution.final((0, 1)) == (10, 20, 30, 40)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-HISTORY"
)
def test_bound_feature_history_is_not_a_material_operand():
    """Given: A producer whose feature was bound before recording material.
    When: Transfer the complete material result.
    Then: Keep historical feature identity separate from current ownership.
    """
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record_feature(0, 100)
    execution.record(("A", "B"))
    execution.record(("B", "A", "C"), consumed=("A", "B"), feature=101)
    assert execution.feature(0) == 100
    assert execution.feature(1) == 101
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.operands(1) == ("B", "A", "C")
    assert execution.final((1,)) == ("B", "A", "C")
