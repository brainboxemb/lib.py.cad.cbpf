"""Check exact validated terminal side retention effects."""

import pytest

from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.results import (
    ValidatedTransition,
    split_retention_members,
    validate_split_retention,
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
from cbpf.ir.shape import SplitIR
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
