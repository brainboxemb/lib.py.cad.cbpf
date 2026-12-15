"""Check exact validated terminal side retention effects."""

import pytest

from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    observe_fixed_owner,
    split_retention_members,
    validate_split_retention,
    validate_transition,
)
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import (
    BoxIR,
    ContourIR,
    ContourVertexIR,
    ExtrudeIR,
    LineSegmentIR,
    ModelIR,
    ShapeIR,
    SketchIR,
    SphereIR,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR, BooleanIR, SplitIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-EFFECT", id="TEST-KEEP-EFFECT")
@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
def test_retention_effect(keep):
    """Given: A validated two-piece partition and independent witness.
    When: Validate removal of the opposite side.
    Then: Accept only exact retention effects and distinct feature identities.
    """
    command = SplitCommand(Plane.YZ, "Stock", keep)
    split = ValidatedTransition(("Stock", "New"), ("Stock",), 42, None)
    retained, discarded = split_retention_members(command, split)
    assert retained == ("Stock" if keep is Keep.POSITIVE else "New")
    before = {"components": [{"id": 0, "bodies": ["Stock", "New", "Witness"]}]}
    after = {"components": [{"id": 0, "bodies": [retained, "Witness"]}]}
    response = {
        "bodies": [retained, "Witness"],
        "created_bodies": [],
        "changed_bodies": [],
        "removed_bodies": [discarded],
        "feature": 43,
    }

    def validate(reply, final=after):
        return validate_split_retention(
            command,
            split,
            reply,
            owner=0,
            live={"Stock", "Witness"},
            completed=set(),
            before=before,
            after=final,
        )

    assert validate(response) == (
        ValidatedTransition((retained,), ("Stock",), 42, None),
        43,
    )
    for invalid in (
        {"feature": 42},
        {"feature": None},
        {"bodies": [retained]},
        {"removed_bodies": [retained]},
        {"changed_bodies": ["Witness"]},
        {"created_bodies": ["Extra"]},
    ):
        with pytest.raises(ForgeError):
            validate(response | invalid)
    with pytest.raises(ForgeError):
        validate(response, {"components": [{"id": 0, "bodies": [retained]}]})
    with pytest.raises(ForgeError):
        split_retention_members(
            command,
            ValidatedTransition(("Stock", "New", "Extra"), ("Stock",), 42, None),
        )


@pytest.mark.parametrize("keep", list(Keep))
@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-PLAN", id="TEST-KEEP-PLAN")
def test_retention_plan(keep):
    """Given: A neutral Box partition with an explicit mode.
    When: Plan the model and bind the split command.
    Then: Preserve the terminal result and mode without changing the wire command.
    """
    stock = ShapeIR(BoxIR(20, 8, 6), name="Stock")
    model = ModelIR((ShapeIR(SplitIR(stock, Plane.YZ, keep)),))
    original = model.to_dict()
    commands, roots = ShapeTranslator().plan_model(model)
    assert roots == (1,)
    assert commands[-1].target == 0
    assert commands[-1].result_role == "terminal_split"
    command = commands[-1].command
    assert isinstance(command, SplitCommand) and command.keep is keep
    assert command.bind("Stock", None).to_dict() == {
        "command": "solid.split_body",
        "params": {
            "body": "Stock",
            "plane": {"normal": [1, 0, 0], "origin": [0, 0, 0]},
        },
    }
    assert model.to_dict() == original
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == original


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-PLAN", id="TEST-KEEP-REJECT")
def test_retention_rejects_unqualified_primitive(keep):
    """Given: A neutral partition of a sphere.
    When: Request oriented retention in the bounded adapter.
    Then: Refuse before executing any CAD commands.
    """
    model = ModelIR((ShapeIR(SplitIR(ShapeIR(SphereIR(6)), Plane.YZ, keep)),))
    with pytest.raises(ForgeError, match="stable unannotated source"):
        ShapeTranslator().plan_model(model)


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-RETENTION-PLAN", id="TEST-KEEP-CONCAVE")
def test_retention_rejects_dynamic_side_membership(keep):
    """Given: A U-shaped stock with potentially disconnected side material.
    When: Plan complete partition or one-sided retention.
    Then: Preserve the former and reject the latter before CAD execution.
    """
    points = ((0, -6), (20, -6), (20, -2), (5, -2), (5, 2), (20, 2), (20, 6), (0, 6))
    contour = ContourIR(
        tuple(ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)),
        tuple(LineSegmentIR(f"s{i}") for i in range(len(points))),
    )
    stock = ShapeIR(ExtrudeIR(SketchIR("StockProfile", Plane.XY, (contour,)), 6))
    complete = ModelIR((ShapeIR(SplitIR(stock, Plane.YZ)),))
    commands, roots = ShapeTranslator().plan_model(complete)
    assert roots == (len(commands) - 1,)
    assert commands[-1].result_role == "terminal_split"
    model = ModelIR((ShapeIR(SplitIR(stock, Plane.YZ, keep)),))
    with pytest.raises(ForgeError, match="Split retention requires Box"):
        ShapeTranslator().plan_model(model)


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-MOVE-PLAN", id="TEST-KEEP-MOVE-PLAN")
def test_retained_move_plan(keep):
    """Given: An exclusive retained side and two ordered displacements.
    When: Plan the model and bind each exact prior result.
    Then: Use the existing Move commands without a scalar datum or copy.
    """
    stock = ShapeIR(BoxIR(20, 8, 6), name="Stock")
    retained = ShapeIR(SplitIR(stock, Plane.YZ, keep))
    distance = ParameterIR("move_mm", LiteralIR(15), "mm")
    first = ShapeIR(BodyMoveIR(retained, (0, distance, 0)))
    second = first.translated(3, 0, 1)
    model = ModelIR((second,))
    before = model.to_dict()
    commands, roots = ShapeTranslator().plan_model(model)
    assert roots == (3,)
    assert [step.target for step in commands] == [None, 0, 1, 2]
    assert isinstance(commands[1].command, SplitCommand)
    assert commands[1].command.keep is keep
    for step, offset in zip(commands[2:], ([0, "move_mm", 0], [3, 0, 1]), strict=True):
        assert isinstance(step.command, MoveCommand)
        assert step.command.retained_split
        assert step.command.bind("Retained", None).to_dict() == {
            "command": "solid.move",
            "params": {"bodies": ["Retained"], "translate": offset},
        }
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == before

    for result in (retained, first, second):
        with pytest.raises(ForgeError):
            result.center_position()
        with pytest.raises(ForgeError):
            result.rotated(0, 0, 30)
    witness = ShapeIR(BoxIR(2, 2, 2))
    for left, right in ((second, witness), (witness, second)):
        with pytest.raises(ForgeError):
            ShapeTranslator().plan_model(ModelIR((ShapeIR(BooleanIR(left, right)),)))


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-MOVE-PLAN", id="TEST-KEEP-MOVE-BOTH")
def test_complete_partition_move_is_refused():
    """Given: A complete partition and literal or symbolic displacement.
    When: Attempt direct neutral Move construction.
    Then: Never select an arbitrary member of the complete result.
    """
    complete = ShapeIR(SplitIR(ShapeIR(BoxIR(20, 8, 6)), Plane.YZ))
    for distance in (3, ParameterIR("move_mm", LiteralIR(3), "mm")):
        with pytest.raises(ForgeError):
            BodyMoveIR(complete, (distance, 0, 0))


@pytest.mark.verifies("VER-SC-SHAPE-SPLIT-MOVE-PLAN", id="TEST-KEEP-MOVE-EFFECT")
def test_retained_move_effect():
    """Given: A retained side and an independent completed component.
    When: Validate a managed relative Move.
    Then: Preserve the exact material, ownership and feature identity.
    """
    live, completed = {"Retained", "Witness"}, {"Other"}
    snapshot = {
        "components": [
            {"id": 0, "bodies": ["Other"]},
            {"id": 1, "bodies": ["Retained", "Witness"]},
        ]
    }
    before = observe_fixed_owner(snapshot, 1, live, completed)
    command = MoveCommand((0, 15, 0), "Retained", retained_split=True)
    response = {
        "bodies": ["Retained", "Witness", "Other"],
        "created_bodies": [],
        "changed_bodies": ["Retained"],
        "removed_bodies": [],
        "feature": 44,
    }

    def validate(reply, final=snapshot):
        return validate_transition(
            command,
            reply,
            target="Retained",
            tool=None,
            live=live,
            completed=completed,
            expected_name=None,
            native_owner=1,
            fixed_owner_before=before,
            fixed_owner_after=final,
        )

    assert validate(response) == ValidatedTransition(
        ("Retained",), ("Retained",), 44, None
    )
    for invalid in (
        {"feature": None},
        {"feature": True},
        {"feature": -1},
        {"bodies": ["Retained", "Witness"]},
        {"created_bodies": ["Extra"]},
        {"removed_bodies": ["Witness"]},
        {"changed_bodies": ["Witness"]},
        {"changed_bodies": []},
    ):
        with pytest.raises(ForgeError):
            validate(response | invalid)
    with pytest.raises(ForgeError):
        validate(
            response,
            {
                "components": [
                    {"id": 0, "bodies": ["Other", "Witness"]},
                    {"id": 1, "bodies": ["Retained"]},
                ]
            },
        )
