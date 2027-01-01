"""Check exact oriented Split role planning and response validation."""

import pytest

import cbpf.backend.solidcraft.translators.shape as shape_translation
from cbpf.backend.core.execution import BodyExecution, ResultRef
from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_split_roles,
    split_role_members,
)
from cbpf.backend.solidcraft.translators.plan import PlannedCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, Shape3DIR, SphereIR
from cbpf.ir.component import material_ownership
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Move3DIR, SplitIR, SplitSideIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-PLAN", id="TEST-SPLIT-ROLE-PLAN")
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("symbolic", [False, True])
def test_one_split_for_two_independent_moves(reverse, symbolic, monkeypatch):
    """Given: A complete partition with two independently translated sides.
    When: Plan the model in either role order.
    Then: Emit one partition and bind each exact role once.
    """
    shared_moves: list[Move3DIR] = []
    lower_transform = shape_translation.plan_transform

    def track_transform(shape, geometry, position, context):
        if isinstance(geometry, Move3DIR):
            shared_moves.append(geometry)
        return lower_transform(shape, geometry, position, context)

    monkeypatch.setattr(shape_translation, "plan_transform", track_transform)
    stock = Shape3DIR(BoxIR(20, 8, 6), name="Stock")
    producer = Shape3DIR(SplitIR(stock, Plane.YZ))
    distances = (
        {
            "positive": ParameterIR("positive_mm", LiteralIR(15), "mm"),
            "negative": ParameterIR("negative_mm", LiteralIR(-15), "mm"),
        }
        if symbolic
        else {"positive": 15, "negative": -15}
    )
    positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE)).translated(
        distances["positive"], 0, 0
    )
    negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE)).translated(
        distances["negative"], 0, 0
    )
    objects = (negative, positive) if reverse else (positive, negative)
    model = ModelIR(objects)
    before = model.to_dict()
    analyses = []

    def observe_ownership(objects):
        result = material_ownership(objects)
        analyses.append(result)
        return result

    monkeypatch.setattr(shape_translation, "material_ownership", observe_ownership)
    # The audit uses the neutral owner graph, not its own material traversal.
    ShapeTranslator().validate_pattern_tool_uses(model)
    assert len(analyses) == 1
    assert analyses[0][2] == {id(producer)}
    commands, roots = ShapeTranslator().plan_model(model)
    assert len(shared_moves) == 2
    assert all(
        move is obj.geometry
        for move, obj in zip(shared_moves, model.objects, strict=True)
    )
    assert roots == (2, 3)
    assert len(commands) == 4
    split = commands[1]
    assert isinstance(split.command, SplitCommand)
    assert split.command.role_outputs and split.command.keep is Keep.BOTH
    assert split.target == 0
    assert split.command.bind("Stock", None).to_dict() == {
        "command": "solid.split_body",
        "params": {
            "body": "Stock",
            "plane": {"normal": [1, 0, 0], "origin": [0, 0, 0]},
        },
    }
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record(("Stock",))
    execution.record_roles(
        (("positive", ("positive",)), ("negative", ("negative",))),
        consumed=("Stock",),
    )
    roles = ("negative", "positive") if reverse else ("positive", "negative")
    for step, role in zip(commands[2:], roles, strict=True):
        assert isinstance(step.command, MoveCommand) and step.command.retained_split
        assert step.target == ResultRef(1, role)
        assert step.target_index == 1
        with pytest.raises(ForgeError, match="execution ledger"):
            step.bind(["Stock", role])
        expected = {
            "command": "solid.move",
            "params": {
                "bodies": [role],
                "translate": [
                    f"{role}_mm" if symbolic else (15 if role == "positive" else -15),
                    0,
                    0,
                ],
            },
        }
        assert step.command.bind(role, None).to_dict() == expected
        bound, target, tool = step.bind_material(
            execution.operand, execution.operands, execution.fixed_operands
        )
        assert (target, tool) == (role, None)
        assert bound.to_dict() == expected
        execution.record((role,), consumed=(role,))
        with pytest.raises(ForgeError, match="live operand"):
            step.bind_material(
                execution.operand, execution.operands, execution.fixed_operands
            )
        ordinary = (
            Shape3DIR(BoxIR(20, 8, 6))
            .rotated(0, 0, 10)
            .translated(distances[role], 0, 0)
        )
        ordinary_plan, ordinary_roots = ShapeTranslator().plan_model(
            ModelIR((ordinary,))
        )
        assert shared_moves[-1] is ordinary.geometry
        ordinary_move = ordinary_plan[-1]
        assert isinstance(ordinary_move.command, MoveCommand)
        assert not ordinary_move.command.retained_split
        assert ordinary_move.target == 1 and ordinary_roots == (2,)
        assert ordinary_move.command.bind(role, None).to_dict() == expected
        assert ordinary_move.bind(["Stock", role]).to_dict() == expected
    assert model.to_dict() == before


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-PLAN", id="TEST-SPLIT-ROLE-SIBLING")
def test_untouched_sibling_and_ordered_continuation():
    """Given: A partition with one side moved twice and one untouched side.
    When: Plan the two final material results.
    Then: Keep the sibling as an exact producer role without a dummy command.
    """
    producer = Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, 6)), Plane.YZ))
    positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE))
    moved = negative.translated(-15, 0, 0).translated(0, 3, 0)
    commands, roots = ShapeTranslator().plan_model(ModelIR((positive, moved)))
    assert roots == (ResultRef(1, "positive"), 3)
    assert len(commands) == 4
    assert commands[2].target == ResultRef(1, "negative")
    assert commands[3].target == 2


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-PLAN", id="TEST-SPLIT-ROLE-PRODUCERS")
def test_independent_producers_are_not_deduplicated():
    """Given: Two equal but distinct complete partitions.
    When: Plan a moved positive role and untouched negative role from each.
    Then: Realize each producer exactly once and keep their identities separate.
    """
    producers = tuple(
        Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, 6)), Plane.YZ)) for _ in range(2)
    )
    objects = tuple(
        root
        for producer in producers
        for root in (
            Shape3DIR(SplitSideIR(producer, Keep.POSITIVE)).translated(15, 0, 0),
            Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE)),
        )
    )
    commands, roots = ShapeTranslator().plan_model(ModelIR(objects))
    assert roots == (2, ResultRef(1, "negative"), 5, ResultRef(4, "negative"))
    assert [
        i for i, step in enumerate(commands) if isinstance(step.command, SplitCommand)
    ] == [1, 4]
    assert commands[2].target == ResultRef(1, "positive")
    assert commands[5].target == ResultRef(4, "positive")


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-ROLES-PLAN", id="TEST-SPLIT-ROLE-EFFECT")
def test_role_transition_and_scope_refusals():
    """Given: A demanded complete partition and malformed observed transitions.
    When: Bind oriented roles or plan an unsupported source family.
    Then: Refuse every ambiguous result before committing ownership.
    """
    command = SplitCommand(Plane.YZ, "Stock", role_outputs=True)
    valid = ValidatedTransition(("Stock", "New"), ("Stock",), 42, None)
    assert split_role_members(command, valid, ("Stock", "New")) == ("Stock", "New")
    assert split_role_members(command, valid, ("New", "Stock")) == ("New", "Stock")
    for invalid in (
        ValidatedTransition(("Stock",), ("Stock",), 42, None),
        ValidatedTransition(("New", "Stock"), ("Stock",), 42, None),
        ValidatedTransition(("Stock", "Stock"), ("Stock",), 42, None),
        ValidatedTransition(("Stock", "New", "Extra"), ("Stock",), 42, None),
        ValidatedTransition(("Stock", "New"), ("Other",), 42, None),
        ValidatedTransition(("Stock", "New"), ("Stock",), None, None),
    ):
        with pytest.raises(ForgeError):
            split_role_members(command, invalid, ("Stock", "New"))
    with pytest.raises(ForgeError):
        split_role_members(SplitCommand(Plane.YZ, "Stock"), valid, ("Stock", "New"))
    producer = Shape3DIR(SplitIR(Shape3DIR(SphereIR(6)), Plane.YZ))
    model = ModelIR(
        tuple(
            Shape3DIR(SplitSideIR(producer, role))
            for role in (Keep.POSITIVE, Keep.NEGATIVE)
        )
    )
    with pytest.raises(ForgeError, match="Box and relative Move"):
        ShapeTranslator().plan_model(model)


def test_exact_operand_keys_do_not_flatten_roles():
    """Given: An isolated plan binding and disjoint roles of one operation.
    When: Resolve target and tool against the same material ledger.
    Then: Keep both exact keys; the list helper cannot substitute producer names.

    This tests internal binding, not eligibility for a public Split continuation.
    """
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record(("Stock",))
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
    )
    target = ResultRef(1, "positive")
    tool = ResultRef(1, "negative")
    step = PlannedCommand(CombineCommand("cut"), target, tool)
    assert step.target_index == step.tool_index == 1
    with pytest.raises(ForgeError, match="execution ledger"):
        step.bind(["Stock", "A"])
    bound, receiver, operand = step.bind_material(
        execution.operand, execution.operands, execution.fixed_operands
    )
    assert (receiver, operand) == ("A", "B")
    assert bound == step.command.bind("A", "B")
    # Consuming one exact role does not make the sibling unavailable.
    steps = [
        PlannedCommand(MoveCommand((1, 0, 0), None)),
        PlannedCommand(SplitCommand(Plane.YZ), 0),
        PlannedCommand(MoveCommand((1, 0, 0), None), target),
    ]
    assert not shape_translation._available(target, steps)
    assert shape_translation._available(tool, steps)
    assert not shape_translation._available(1, steps)
    assert execution.final((target, tool)) == ("A", "B")


@pytest.mark.parametrize("positive", ["Stock", "New"])
def test_observed_split_sides(positive):
    """Given: Two observed pieces with either engine body-name assignment.
    When: Bind the pieces using points relative to the cutting plane.
    Then: Identify the correct sides and reject ambiguous observations.
    """
    command = SplitCommand(Plane.YZ, "Stock", role_outputs=True)
    split = ValidatedTransition(("Stock", "New"), ("Stock",), 42, None)
    negative = "New" if positive == "Stock" else "Stock"
    observations = {
        positive: {"body": positive, "faces": [{"point": [2, 0, 0]}]},
        negative: {"body": negative, "faces": [{"point": [-2, 0, 0]}]},
    }
    assert observe_split_roles(command, split, (0, 0, 0), (1, 0, 0), observations) == (
        positive,
        negative,
    )
    for points in (
        [],
        [{"point": [0, 0, 0]}],
        [{"point": [2, 0, 0]}, {"point": [-2, 0, 0]}],
        [{"point": [float("nan"), 0, 0]}],
        [{"point": [-2, 0, 0]}],
    ):
        with pytest.raises(ForgeError):
            observe_split_roles(
                command,
                split,
                (0, 0, 0),
                (1, 0, 0),
                {**observations, positive: {"body": positive, "faces": points}},
            )
