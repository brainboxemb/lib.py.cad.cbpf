"""First complete-set operand contract using the existing execution ledger."""

from dataclasses import replace

import pytest

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.results import ValidatedTransition, validate_transition
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyCopyIR, BodyMoveIR, BodyPatternIR, Face
from cbpf.ir.sketch import Circle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces


def _pattern(count):
    seed = Shape3DIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    return Shape3DIR(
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
    root = Shape3DIR(BodyPatternIR(first, "circular", (2,), (), (0, 0, 1)))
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
        moved = Shape3DIR(BodyMoveIR(source, (0, 0, 2)))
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
    root = Shape3DIR(replace(pattern, **changes[mode]))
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
    root = Shape3DIR(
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
    root = Shape3DIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
    if use == "producer-root":
        other = producer
    elif use == "seed-root":
        other = seed
    elif use == "second-consumer":
        other = Shape3DIR(replace(root.geometry))
    elif use == "copy":
        other = Shape3DIR(BodyCopyIR(seed))
    elif use == "face":
        sketch = SketchIR("Other", Face(seed, Faces.TOP), (Circle2DIR(2),))
        other = Shape3DIR(ExtrudeIR(sketch, 2))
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
        Shape3DIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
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
    repeat = Shape3DIR(BodyPatternIR(producer, "circular", (2,), (), (0, 0, 1)))
    if target == "repeat":
        repeat = replace(repeat, **kwargs)
    with pytest.raises(ForgeError, match="terminal|Presentation"):
        ShapeTranslator().translate_shape(repeat)
