"""Verify the candidate neutral joint material operation and exact plan."""

from dataclasses import replace

import pytest

from cbpf.backend.core.execution import BodyExecution, ResultRef
from cbpf.backend.mitcad.plan import Plan as MitcadPlan
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir import (
    BoxIR,
    ComponentIR,
    ExtrudeIR,
    ModelIR,
    OccurrenceIR,
    Rectangle2DIR,
    ShapeIR,
    SketchIR,
)
from cbpf.ir.component import OccurrenceDatum
from cbpf.ir.operations.history import (
    lineage_of,
    material_dependencies,
    receiver_history,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.profile_selection import PointProfileSelectionIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import (
    BodyMoveIR,
    BodyPatternIR,
    BooleanIR,
    Face,
    JointCutIR,
    Reference,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Direction, Faces, Plane


def _operands():
    depth = ParameterIR("depth_mm", LiteralIR(2), "mm")
    width = ParameterIR("width_mm", LiteralIR(5), "mm")
    left = ShapeIR(BoxIR(width, 5, 10), position=(2.5, 2.5, 5), name="A")
    right = ShapeIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B")
    sketch = SketchIR("Cutters", Plane.XY, (Rectangle2DIR(40, 7, (18, 2.5)),))
    tool = ShapeIR(ExtrudeIR(sketch, depth))
    return left, right, tool


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-IR", id="TEST-JOINT-CUT-IR-INTENT")
def test_joint_cut_has_no_privileged_receiver():
    """Given: Distinct authored targets and a separate parameter-driven tool.
    When: Construct and inspect a neutral joint material operation.
    Then: Retain ordered dependencies and no scalar receiver or engine handles.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((right, left), tool))
    model = ModelIR((root,))
    assert lineage_of(root) is None
    assert tuple(receiver_history(root)) == ()
    assert root.cut_history() == root.pattern_history() == ()
    dependencies = material_dependencies(root)
    assert all(
        item is expected
        for item, expected in zip(dependencies, (right, left, tool), strict=True)
    )
    assert root.geometry.to_dict() == {
        "type": "joint_cut",
        "targets": [right.to_dict(), left.to_dict()],
        "tool": tool.to_dict(),
    }
    assert {item.name for item in model.parameters} == {"width_mm", "depth_mm"}
    for datum in (root.origin_coordinates, root.center_position, root.local_frame):
        with pytest.raises(ForgeError, match="reference|datum"):
            datum()
    with pytest.raises(ForgeError, match="single body datum"):
        Face(root, Faces.TOP)
    for name in ("origin", "center", "top", "bottom", "left", "right", "front", "back"):
        with pytest.raises(ForgeError, match="single body datum"):
            Reference(root, name)


@pytest.mark.parametrize("kind", ["empty", "single", "repeat", "tool", "list"])
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-IR", id="TEST-JOINT-CUT-IR-INVALID")
def test_joint_cut_rejects_invalid_authored_dependencies(kind):
    """Given: An invalid ordered target selection.
    When: Construct joint material intent.
    Then: Reject invalid or repeated authored identities before planning.
    """
    left, right, tool = _operands()
    targets = {
        "empty": (),
        "single": (left,),
        "repeat": (left, left),
        "tool": (left, tool),
        "list": [left, right],
    }[kind]
    with pytest.raises(ForgeError, match="distinct authored targets"):
        JointCutIR(targets, tool)


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-IR", id="TEST-JOINT-CUT-IR-IDENTITY")
def test_equal_distinct_targets_are_not_duplicate_identity():
    """Given: Two equal but separately authored body descriptions.
    When: Construct neutral material intent.
    Then: Keep both exact dependencies, rather than collapsing by equality.
    """
    left, _, tool = _operands()
    duplicate = replace(left)
    assert duplicate == left and duplicate is not left
    root = ShapeIR(JointCutIR((left, duplicate), tool))
    ModelIR((root,))
    assert material_dependencies(root)[0] is left
    assert material_dependencies(root)[1] is duplicate


@pytest.mark.parametrize(
    "shared", ["target", "tool", "joint", "other-owner", "other-cut"]
)
@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-IR", id="TEST-JOINT-CUT-IR-REUSE")
def test_joint_cut_rejects_independent_reuse(shared):
    """Given: One joint cut and another independent use of its material inputs.
    When: Validate the complete authored model.
    Then: Reject shared material ownership including across component definitions.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((left, right), tool))
    other = {
        "target": left,
        "tool": tool,
        "joint": root,
        "other-owner": ComponentIR("Other", (left,)),
        "other-cut": ShapeIR(BooleanIR(left, ShapeIR(BoxIR(1, 1, 1)), "cut")),
    }[shared]
    with pytest.raises(ForgeError, match="exclusive material dependencies"):
        ModelIR((root, other))


@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-PLAN", id="TEST-JOINT-CUT-PLAN-ROOT")
def test_joint_cut_plan_preserves_exact_order_and_terminal_result():
    """Given: A joint cut with reverse-authored target order and a sentinel.
    When: Plan the model and bind the actual observed target names.
    Then: Produce one cut, no temporary tool, and an explicitly terminal result.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((right, left), tool))
    sentinel = ShapeIR(BoxIR(5, 5, 10), position=(32.5, 2.5, 5), name="Sentinel")
    model = ModelIR((sentinel, root))
    authored = model.to_dict()
    plan, roots = ShapeTranslator().plan_model(model)
    assert model.to_dict() == authored
    assert roots == (0, 3) and len(plan) == 4
    step = plan[3]
    assert step.target is None and step.tool is None
    assert step.fixed_targets == (1, 2) and step.target_demand == "fixed"
    assert step.result_role == "terminal_joint"
    assert step.extrusion is not None
    assert step.extrusion.sketch is tool.geometry.source
    command = step.bind(["Sentinel", "B", "A"])
    execution: BodyExecution[str, int] = BodyExecution()
    for name in ("Sentinel", "B", "A"):
        execution.record((name,))
    bound, target, tool = step.bind_material(
        execution.operand, execution.operands, execution.fixed_operands
    )
    assert bound == command and target is None and tool is None
    execution.record(("B",), consumed=("B",))
    with pytest.raises(ForgeError, match="live operand"):
        step.bind_material(
            execution.operand, execution.operands, execution.fixed_operands
        )
    assert execution.live == {"Sentinel", "B", "A"}
    # Exact fixed-key binding is a ledger contract, not a public role cut.
    roles: BodyExecution[str, int] = BodyExecution()
    roles.record(("Stock",))
    roles.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
    )
    role_step = replace(
        step, fixed_targets=(ResultRef(1, "negative"), ResultRef(1, "positive"))
    )
    role_bound, receiver, tool = role_step.bind_material(
        roles.operand, roles.operands, roles.fixed_operands
    )
    assert role_bound == command and receiver is None and tool is None
    with pytest.raises(ForgeError, match="execution ledger"):
        role_step.bind(["Stock", "A"])
    assert isinstance(command, ExtrudeCommand)
    assert command.bind_sketch(7, ()).to_dict() == {
        "command": "solid.extrude",
        "params": {
            "sketch": 7,
            "direction": "positive",
            "operation": "cut",
            "distance": "depth_mm",
            "targets": ["B", "A"],
        },
    }


@pytest.mark.parametrize(
    "kind",
    [
        "pattern",
        "singleton-pattern",
        "prior-cut",
        "annotation",
        "owner",
        "continuation",
    ],
)
@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-SCOPE", id="TEST-JOINT-CUT-SCOPE-HISTORY")
def test_joint_cut_scope_rejects_unproven_histories(kind):
    """Given: A joint material operation outside the measured stable-root scope.
    When: Plan it without making any geometry commands.
    Then: Reject unsupported participation or scalar continuation explicitly.
    """
    left, right, tool = _operands()
    if kind in {"pattern", "singleton-pattern"}:
        count = 2 if kind == "pattern" else 1
        left = ShapeIR(BodyPatternIR(left, "linear", (count,), (10,), (1, 0, 0)))
    elif kind == "prior-cut":
        left = ShapeIR(BooleanIR(left, ShapeIR(BoxIR(1, 1, 1)), "cut"))
    root = ShapeIR(JointCutIR((left, right), tool))
    if kind == "annotation":
        root = replace(root, name="Joint")
    elif kind == "continuation":
        root = ShapeIR(BooleanIR(root, ShapeIR(BoxIR(1, 1, 1)), "cut"))
    owner = (
        ComponentIR("Local", (root,), appearance="#FF0000") if kind == "owner" else None
    )
    with pytest.raises(ForgeError, match="Joint cut|Joint material|joint material"):
        ShapeTranslator().plan_model(ModelIR((root,)), owner=owner)


@pytest.mark.parametrize(
    "kind",
    [
        "primitive",
        "shifted",
        "named",
        "appearance",
        "negative",
        "symmetric",
        "interval",
        "taper",
        "selected-profile",
        "other-plane",
        "offset",
        "rotated-sketch",
        "shifted-sketch",
    ],
)
@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-SCOPE", id="TEST-JOINT-CUT-SCOPE-TOOL")
def test_joint_cut_rejects_unproven_tool_families(kind):
    """Given: A valid neutral joint cut with an unsupported cutter variant.
    When: Translate the model without executing any CAD commands.
    Then: Reject it explicitly and preserve the authored neutral model.
    """
    left, right, tool = _operands()
    intent = tool.geometry
    assert isinstance(intent, ExtrudeIR)
    sketch = intent.source
    assert isinstance(sketch, SketchIR)
    if kind == "primitive":
        tool = ShapeIR(BoxIR(40, 7, 2))
    elif kind == "shifted":
        tool = replace(tool, position=(0, 0, 1))
    elif kind == "named":
        tool = replace(tool, name="Cutter")
    elif kind == "appearance":
        tool = replace(tool, appearance="#FF0000")
    else:
        changes = {
            "negative": {"distance": -2},
            "symmetric": {"direction": Direction.BOTH},
            "interval": {"distance": (-1, 2)},
            "taper": {"taper_deg": 5},
            "selected-profile": {"profiles": PointProfileSelectionIR(((18, 2.5),))},
            "other-plane": {"source": replace(sketch, plane=Plane.XZ)},
            "offset": {"source": replace(sketch, offset=1)},
            "rotated-sketch": {"source": replace(sketch, rotation=(0, 0, 15))},
            "shifted-sketch": {"source": replace(sketch, origin=(1, 0, 0))},
        }
        tool = replace(tool, geometry=replace(intent, **changes[kind]))
    model = ModelIR((ShapeIR(JointCutIR((left, right), tool)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError, match="Joint cut requires") as caught:
        ShapeTranslator().plan_model(model)
    assert caught.value.phase == "backend_translation"
    assert model.to_dict() == authored


@pytest.mark.verifies(
    "VER-SHAPE-JOINT-CUT-UNSUPPORTED-BACKEND", id="TEST-JOINT-CUT-UNSUPPORTED-BACKEND"
)
def test_other_adapter_refuses_neutral_joint_cut():
    """Given: A valid neutral joint operation beyond the Mitcad adapter scope.
    When: Request a Mitcad plan.
    Then: Report an unsupported operation rather than select one receiver.
    """
    left, right, tool = _operands()
    model = ModelIR((ShapeIR(JointCutIR((left, right), tool)),))
    authored = model.to_dict()
    with pytest.raises(ForgeError) as error:
        MitcadPlan.from_model(model)
    assert error.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert model.to_dict() == authored


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-LINKED-IR", id="TEST-JOINT-CUT-LINKED-IR")
def test_linked_occurrences_do_not_duplicate_neutral_material_definition():
    """Given: A component containing a joint cut and two linked occurrences.
    When: Validate their neutral ownership.
    Then: Count material dependencies only in the definition, not per occurrence.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((left, right), tool))
    definition = ComponentIR("JointBody", (root,))
    occurrence = OccurrenceIR(definition, "Linked")
    other = OccurrenceIR(occurrence, "Second")
    model = ModelIR((definition, occurrence, other))
    assert definition.objects == (root,)
    assert model.objects[1].source is definition
    assert model.objects[2].source is occurrence
    with pytest.raises(ForgeError, match="single body datum"):
        OccurrenceDatum((occurrence,), root, Anchor.TOP)


@pytest.mark.verifies("VER-SHAPE-JOINT-CUT-IR", id="TEST-JOINT-CUT-IR-ANCESTOR")
def test_joint_cut_rejects_shared_material_ancestor():
    """Given: Two authored target snapshots that share one earlier body.
    When: Validate a joint cut over both snapshots.
    Then: Reject double consumption even though the target snapshots differ.
    """
    left, _, tool = _operands()
    first = ShapeIR(BodyMoveIR(left, (ParameterIR("dx", LiteralIR(1), "mm"), 0, 0)))
    second = ShapeIR(BodyMoveIR(left, (ParameterIR("dy", LiteralIR(2), "mm"), 0, 0)))
    root = ShapeIR(JointCutIR((first, second), tool))
    with pytest.raises(ForgeError, match="exclusive material dependencies"):
        ModelIR((root,))


@pytest.mark.verifies(
    "VER-SC-SHAPE-JOINT-CUT-EXTERNAL-REFERENCE", id="TEST-JOINT-CUT-EXTERNAL-REFERENCE"
)
def test_joint_cut_rejects_external_datum_reference_before_execution():
    """Given: A separate root referencing the face of a consumed joint operand.
    When: Request a SolidCraft plan.
    Then: Refuse the unresolved external dependency before any CAD commands.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((left, right), tool))
    supported_sketch = SketchIR("Other", Face(left, Faces.TOP), (Rectangle2DIR(2, 2),))
    other = ShapeIR(ExtrudeIR(supported_sketch, 2))
    model = ModelIR((root, other))
    with pytest.raises(ForgeError, match="exclusive authored use"):
        ShapeTranslator().plan_model(model)


@pytest.mark.verifies("VER-SC-SHAPE-JOINT-CUT-PLAN", id="TEST-JOINT-CUT-PLAN-COMPONENT")
def test_component_local_joint_cut_plan_retains_neutral_dependencies():
    """Given: A joint result inside an unannotated component definition.
    When: Plan the component's local material operations.
    Then: Retain the same fixed targets and terminal result as at root.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((right, left), tool))
    part = ComponentIR("Local", (root,))
    local = ModelIR.for_local_plan(part.objects)
    plan, roots = ShapeTranslator().plan_model(local, owner=part)
    assert roots == (2,)
    assert plan[2].fixed_targets == (0, 1)
    assert plan[2].result_role == "terminal_joint"


@pytest.mark.parametrize("symbolic", [False, True])
def test_joint_result_move_is_refused_by_both_authoring_paths(symbolic):
    """Given: A terminal joint result, without one movable body identity.
    When: Author a literal or symbolic ordered Move.
    Then: Both neutral paths reject the same unsupported continuation.
    """
    left, right, tool = _operands()
    root = ShapeIR(JointCutIR((left, right), tool))
    dx = ParameterIR("shift_mm", LiteralIR(3), "mm") if symbolic else 3
    with pytest.raises(ForgeError, match="single body datum") as convenience:
        root.translated(dx, 0, 0)
    with pytest.raises(ForgeError, match="single body datum") as direct:
        BodyMoveIR(root, (dx, 0, 0))
    assert convenience.value.code == direct.value.code == "UNSUPPORTED_REFERENCE"
