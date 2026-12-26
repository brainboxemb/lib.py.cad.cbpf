"""Preserve the exact typed plan boundary during native lowering extraction."""

from dataclasses import dataclass, replace

import pytest

from cbpf.backend.core.execution import ResultRef
from cbpf.backend.solidcraft.commands import BoxCommand, MoveCommand
from cbpf.backend.solidcraft.commands.command import (
    BodyCommand,
    Command,
    PrimitiveCommand,
    ResultRole,
)
from cbpf.backend.solidcraft.commands.cone import ConeCommand
from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.sphere import SphereCommand
from cbpf.backend.solidcraft.commands.torus import TorusCommand
from cbpf.backend.solidcraft.translators import plan, shape
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.ir import ModelIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.primitives2d.profile import Entity2DIR
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.primitives3d.primitive import PrimitiveGeometryIR, ScalarXYZ
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyPatternIR,
    BooleanIR,
    FeatureMirrorIR,
    Move3DIR,
    Position3DIR,
    Reference,
    Shape3DIR,
)
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR, Text2DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Plane


def test_moved_plan_values_preserve_class_identity():
    """Given: Existing imports of the planner's three immutable DTOs.
    When: The values move to their cohesive plan owner.
    Then: Old and new import paths refer to the identical classes.
    """
    assert shape.AttachmentPlan is plan.AttachmentPlan
    assert shape.JoinEdgePlan is plan.JoinEdgePlan
    assert shape.PlannedCommand is plan.PlannedCommand


@pytest.mark.verifies("VER-BMIRROR-EXACT-PLAN", id="TEST-BMIRROR-EXACT-PLAN")
def test_named_mirror_plan_preserves_exact_source_and_survivor():
    """Given: A named moved box and its named reflected result.
    When: Plan the native reflection followed by a relative move.
    Then: Preserve the historical rename, adjacent removal and survivor index.
    """
    source = Shape3DIR(BoxIR(10, 6, 4), name="Part")
    mirrored = Shape3DIR(BodyMirrorIR(source, Plane.YZ), name="Part")
    moved = Shape3DIR(Move3DIR(mirrored, (20, 0, 0)))
    actual = shape.ShapeTranslator().translate_shape(moved)
    expected = [
        plan.PlannedCommand(
            BoxCommand(10, 6, 4, (-5, -3, -2), "Part"), expected_name="Part"
        ),
        plan.PlannedCommand(RenameBodyCommand("__forge_mirror_1_Part"), 0),
        plan.PlannedCommand(
            MirrorCommand(Plane.YZ, result_name="Part"), 1, expected_name="Part"
        ),
        plan.PlannedCommand(RemoveCommand(), 1),
        plan.PlannedCommand(MoveCommand((20, 0, 0), None), 2),
    ]
    assert actual == expected
    assert [step.result_role for step in actual] == [
        "single",
        "single",
        "single",
        "none",
        "single",
    ]


@pytest.mark.parametrize("count", [1, 3])
def test_planned_pattern_results_distinguish_intent(count):
    """Given: A whole-body pattern and an applied cut repeat of equal count.
    When: Plan the two independently, then try using the body set as an operand.
    Then: The whole-body result stays terminal even at count one; the applied
          feature retains its receiver and the old refusal is unchanged.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    whole = Shape3DIR(BodyPatternIR(base, "linear", (count,), (15,), (1, 0, 0)))
    cut = Shape3DIR(BooleanIR(base, Shape3DIR(CylinderIR(4, 20)), "cut"))
    applied = Shape3DIR(
        BodyPatternIR(cut, "linear", (count,), (15,), (1, 0, 0), operation_refs=(0,))
    )
    translator = shape.ShapeTranslator()
    whole_plan = translator.translate_shape(whole)
    assert [step.result_role for step in whole_plan] == ["single", "terminal_pattern"]
    assert whole_plan[-1].command.count == count
    applied_plan = translator.translate_shape(applied)
    assert [step.result_role for step in applied_plan] == [
        "single",
        "variable",
        "single",
    ]
    assert applied_plan[-1].command.feature_sources == (1,)
    moved = Shape3DIR(Move3DIR(applied, (2, 0, 0)))
    assert translator.translate_shape(moved)[-1].result_role == "single"
    with pytest.raises(ForgeError) as caught:
        translator.translate_shape(Shape3DIR(Move3DIR(whole, (2, 0, 0))))
    assert caught.value.code == "INVALID_BODY_COPY"
    assert caught.value.phase == "backend_translation"
    assert str(caught.value) == (
        "Body pattern results are terminal; multi-body operations are deferred."
    )


@pytest.mark.parametrize("letters", ["I", "IO"])
def test_planned_text_result_does_not_predict_glyph_count(letters):
    """Given: Independent single-letter and multi-letter sketch extrusions.
    When: Plan lettering and a normal circle extrusion, then move lettering.
    Then: Text is terminal before measuring any region count; the normal
          extrusion is single and the previous terminal restriction is retained.
    """
    translator = shape.ShapeTranslator()
    normal = Shape3DIR(ExtrudeIR(SketchIR("Circle", Plane.XY, (Circle2DIR(6),)), 4))
    text = Shape3DIR(
        ExtrudeIR(
            SketchIR("Letters", Plane.XY, (Text2DIR(letters, 6, "DejaVu Sans"),)), 4
        )
    )
    assert translator.translate_shape(normal)[-1].result_role == "single"
    assert translator.translate_shape(text)[-1].result_role == "terminal_text"
    with pytest.raises(ForgeError) as caught:
        translator.translate_shape(Shape3DIR(Move3DIR(text, (2, 0, 0))))
    assert caught.value.code == "INVALID_BODY_COPY"
    assert caught.value.phase == "backend_translation"
    assert str(caught.value) == (
        "Independent lettering requires an unannotated terminal result."
    )


@pytest.mark.parametrize("operation", ["cut", "join", "intersect"])
def test_planned_boolean_result_retains_variable_material_domain(operation):
    """Given: A direct primitive Boolean and an independent extrusion tool.
    When: Plan the same Boolean operation against each tool.
    Then: Both material results are variable, without changing scalar binding
          or introducing a dependency based on an assumed observed body count.
    """
    translator = shape.ShapeTranslator()
    base = Shape3DIR(BoxIR(60, 40, 8))
    primitive = Shape3DIR(CylinderIR(4, 20))
    extrude = Shape3DIR(ExtrudeIR(SketchIR("Tool", Plane.XY, (Circle2DIR(4),)), 20))
    direct = translator.translate_shape(
        Shape3DIR(BooleanIR(base, primitive, operation))
    )
    assert [step.result_role for step in direct] == ["single", "variable"]
    assert direct[-1].target == 0 and direct[-1].tool is None
    separate = translator.translate_shape(
        Shape3DIR(BooleanIR(base, extrude, operation))
    )
    assert [step.result_role for step in separate] == ["single", "single", "variable"]
    assert separate[-1].target == 0 and separate[-1].tool == 1


def test_planned_copy_and_feature_mirror_retain_scalar_results():
    """Given: A copied box and a separate applied feature mirror.
    When: Plan the original/copy roots and the feature mirror.
    Then: Both copy and mirror are scalar results with unchanged dependencies.
    """
    translator = shape.ShapeTranslator()
    base = Shape3DIR(BoxIR(60, 40, 8), name="Plate")
    copy = Shape3DIR(BodyCopyIR(base), name="Copy")
    steps, roots = translator.plan_model(ModelIR((base, copy)))
    assert roots == (0, 1)
    assert [step.result_role for step in steps] == ["single", "single"]
    assert steps[1].target == 0
    cut = Shape3DIR(
        BooleanIR(base, Shape3DIR(CylinderIR(4, 20), position=(10, 0, 0)), "cut")
    )
    mirror = Shape3DIR(FeatureMirrorIR(cut, Plane.YZ, (0,)))
    steps = translator.translate_shape(mirror)
    assert [step.result_role for step in steps] == ["single", "variable", "single"]
    assert steps[-1].target == 1


@pytest.mark.parametrize("operation", ["standalone", "join", "cut"])
def test_unregistered_analytic_primitive_fails_at_backend_boundary(operation):
    """Given: A neutral primitive without a registered SolidCraft translator.
    When: Plan it alone or as an operand of an existing Boolean.
    Then: Reject the unsupported engine operation before execution.
    """

    @dataclass(frozen=True)
    class UnregisteredPrimitive(PrimitiveGeometryIR):
        def half_extents(self) -> ScalarXYZ:
            return (3, 5, 7)

        def to_dict(self) -> dict[str, object]:
            return {"type": "unregistered_primitive"}

    body = Shape3DIR(UnregisteredPrimitive())
    stock = Shape3DIR(BoxIR(30, 30, 30))
    root = (
        body
        if operation == "standalone"
        else Shape3DIR(BooleanIR(stock, body, operation))
    )
    with pytest.raises(ForgeError, match="No solid translator") as caught:
        shape.ShapeTranslator().translate(ModelIR((root,)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


def test_unregistered_sketch_entity_fails_at_backend_boundary():
    """Given: An authored sketch entity without an engine translator.
    When: Plan the sketch through the existing adapter registry.
    Then: Reject the unsupported geometry without inventing a native command.
    """

    @dataclass(frozen=True)
    class IndependentEntity(Entity2DIR):
        position: tuple[float | ScalarIR, float | ScalarIR] = (0, 0)

        def with_position(self, position):
            return replace(self, position=position)

        def to_dict(self) -> dict[str, object]:
            return {"type": "independent_entity"}

    sketch = SketchIR("Owner", Plane.XY, (IndependentEntity(),))
    with pytest.raises(ForgeError, match="No sketch translator") as caught:
        SketchTranslator().translate(sketch)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


@pytest.mark.parametrize("kind", ["revolve", "loft"])
def test_section_feature_shares_standalone_applied_and_binding_path(kind):
    """Given: A registered section-derived producer with its original sketches.
    When: Plan standalone placement and direct material application.
    Then: Preserve ordered dependencies, native fields and receiver identity.
    """
    geometry: RevolveIR | LoftIR
    dependencies: tuple[SketchIR, ...]
    identities: tuple[int, ...]
    if kind == "revolve":
        profile = SketchIR("Profile", Plane.XY, (Rectangle2DIR(10, 4, (5, 2)),))
        geometry = RevolveIR(profile, AxisLineIR((0, 0, 0), (1, 0, 0)))
        dependencies = (profile,)
        identities = (7,)
    else:
        foot = SketchIR("Foot", Plane.XY, (Circle2DIR(8),))
        tip = SketchIR("Tip", Plane.XY, (Circle2DIR(4),), offset=12)
        geometry = LoftIR((foot, tip))
        dependencies = (foot, tip)
        identities = (7, 8)
    translator = shape.ShapeTranslator()
    standalone = Shape3DIR(geometry, position=(1, 2, 3), name="Part")
    steps = translator.translate(ModelIR((standalone,)))
    feature = steps[0].section_feature
    assert feature is not None
    assert tuple(map(id, feature.sketch_dependencies())) == tuple(map(id, dependencies))
    assert feature.named_source_index() == (0 if kind == "revolve" else None)
    assert steps[1].command == MoveCommand((1, 2, 3), None)
    assert steps[1].target == 0
    payload = feature.bind_sketches(steps[0].command, identities).to_dict()
    assert payload["command"] == f"solid.{kind}"
    assert payload["params"]["operation"] == "new"
    assert payload["params"]["body_name"] == "Part"
    with pytest.raises(ForgeError):
        feature.bind_sketches(steps[0].command, ())
    with pytest.raises(ForgeError):
        feature.validate_command(steps[1].command)

    stock = Shape3DIR(BoxIR(30, 30, 30))
    tool = Shape3DIR(geometry)
    applied = Shape3DIR(BooleanIR(stock, tool, "join"), name="Joined")
    applied_steps = translator.translate(ModelIR((applied,)))
    assert len(applied_steps) == 2
    assert applied_steps[1].target == 0
    assert applied_steps[1].section_feature == feature
    assert applied_steps[1].expected_name == "Joined"
    with pytest.raises(ForgeError, match=f"Direct {kind} requires"):
        translator.translate(ModelIR((Shape3DIR(BooleanIR(stock, tool, "intersect")),)))


@pytest.mark.parametrize(
    ("command", "kind", "geometry"),
    [
        (
            BoxCommand(10, 6, 4, (-5, -3, -2), None, feature_name="Stock"),
            "box",
            {"length": 10, "width": 6, "height": 4, "corner": [-5, -3, -2]},
        ),
        (
            CylinderCommand(4, 8, (1, 2, 3), "z", None),
            "cylinder",
            {"diameter": 4, "height": 8, "base": [1, 2, 3], "axis": "z"},
        ),
        (
            ConeCommand(4, 8, 2, (1, 2, 3), (0, 0, 1), None),
            "cone",
            {
                "diameter": 4,
                "height": 8,
                "top_diameter": 2,
                "base": [1, 2, 3],
                "axis": [0, 0, 1],
            },
        ),
        (
            SphereCommand(5, (1, 2, 3), None),
            "sphere",
            {"radius": 5, "center": [1, 2, 3]},
        ),
        (
            TorusCommand(8, 2, (1, 2, 3), None),
            "torus",
            {"major": 8, "minor": 2, "center": [1, 2, 3]},
        ),
    ],
)
def test_primitive_commands_share_material_binding(command, kind, geometry):
    """Given: Each analytic primitive command with unbound body input.
    When: Bind a new body or an exact Boolean receiver and inspect its wire data.
    Then: Share binding and role policy while retaining all geometry fields.
    """
    assert isinstance(command, PrimitiveCommand)
    assert type(command).bind is BodyCommand.bind
    assert type(command).to_dict is PrimitiveCommand.to_dict
    assert command.bind(None, None) is command
    with pytest.raises(ValueError, match=f"{kind} target has not been bound"):
        command.to_dict()
    with pytest.raises(ValueError, match="cannot consume a tool"):
        command.bind("Receiver", "Tool")
    for operation in ("new", "join", "cut", "intersect"):
        original = replace(command, operation=operation)
        step = plan.PlannedCommand(original, target=None if operation == "new" else 0)
        bound = original.bind("Receiver", None)
        assert type(bound) is type(original)
        assert original.body_name is None
        assert step.result_role == ("single" if operation == "new" else "variable")
        expected = {**geometry, "operation": operation}
        if operation == "new":
            expected["body_name"] = "Receiver"
            if kind == "box":
                expected["name"] = "Stock"
        else:
            expected["targets"] = ["Receiver"]
        assert bound.to_dict() == {"command": f"solid.{kind}", "params": expected}
    invalid = replace(command, operation="invalid").bind("Receiver", None)
    with pytest.raises(ValueError, match=f"Unsupported {kind} operation: invalid"):
        invalid.to_dict()


def test_planned_result_role_delegates_to_command():
    """Given: A command declaring its result without a concrete planner type.
    When: Inspect the command plan.
    Then: Read the declared material role instead of rebuilding type policy.
    """

    class IndependentCommand(Command):
        @property
        def result_role(self) -> ResultRole:
            return "variable"

        def to_dict(self) -> dict[str, object]:
            return {"command": "independent"}

    assert plan.PlannedCommand(IndependentCommand()).result_role == "variable"
    assert MoveCommand.bind is BodyCommand.bind


@pytest.mark.parametrize("boundary", ["root", "role", "cycle"])
def test_planned_receiver_history_preserves_identity_and_role_boundary(boundary):
    """Given: A receiver path, equal independent stock and a separate tool.
    When: Resolve authored origins and applied spans along that path.
    Then: Preserve exact identity and order without crossing roles or cycles.
    """
    stock = Shape3DIR(BoxIR(10, 6, 4))
    other = Shape3DIR(BoxIR(10, 6, 4))
    assert stock == other and stock is not other
    applied = Shape3DIR(BooleanIR(stock, Shape3DIR(CylinderIR(2, 8)), "cut"))
    command = BoxCommand(10, 6, 4, (0, 0, 0), "Stock")
    first_target = {
        "root": None,
        "role": ResultRef(1, "positive"),
        "cycle": 2,
    }[boundary]
    steps = [
        plan.PlannedCommand(command, target=first_target, authored_result=stock),
        plan.PlannedCommand(command, authored_result=other),
        plan.PlannedCommand(command, target=0, tool=1, authored_result=applied),
    ]

    class Context:
        def step(self, index):
            return steps[index]

        def feature_indices(self, node):
            if node is stock:
                return (0,)
            if node is applied:
                return (2,)
            return (1,)

    context = Context()
    assert plan.authored_source_path(context, 2, stock) == (2, 0)
    with pytest.raises(ForgeError, match="Missing exact authored source"):
        plan.authored_source_path(context, 2, other)
    if boundary == "cycle":
        with pytest.raises(ForgeError, match="Missing exact applied operation"):
            plan.resolve_feature_spans(context, 2, (applied, stock))
    else:
        assert plan.resolve_feature_spans(context, 2, (applied, stock)) == (
            ((2,), (0,)),
            (0, 2),
        )
    with pytest.raises(ForgeError, match="Missing exact applied operation"):
        plan.resolve_feature_spans(context, 2, (other,))


def test_literal_moved_boxes_keep_exact_attachment_plan():
    """Given: A moved support and moved child as separate authored participants.
    When: Plan the child placed on the support in the same model.
    Then: Keep both roots and bind the alignment to the exact moved owners.
    """
    support = Shape3DIR(Move3DIR(Shape3DIR(BoxIR(60, 40, 10)), (2, 3, 4)))
    child = Shape3DIR(Move3DIR(Shape3DIR(BoxIR(4, 6, 8)), (10, 0, 0)))
    attached = Shape3DIR(
        AttachmentIR(Reference(support, "top"), Reference(child, "bottom"), (5, 6))
    )
    actual, roots = shape.ShapeTranslator().plan_model(ModelIR((support, attached)))
    assert roots == (0, 3)
    alignment = actual[2]
    assert alignment.target == 1
    assert alignment.attachment.support == 0
    assert alignment.attachment.target_face.owner is support
    assert alignment.attachment.child_face.owner is child
    assert actual[3].command.offset == (5, 6, 0)


@pytest.mark.parametrize("operation", [AttachmentIR, AlignmentIR])
def test_literal_move_after_relative_placement_preserves_command(operation):
    """Given: A placed analytic child and two relative translations.
    When: Compare its retained history with the previous position representation.
    Then: The standalone and applied tool plans have the same commands.
    """
    support = Shape3DIR(BoxIR(60, 40, 10))
    child = Shape3DIR(BoxIR(4, 6, 8))
    placed = Shape3DIR(operation(Reference(support, "top"), Reference(child, "bottom")))
    first = placed.translated(2, 3, 4)
    moved = first.translated(1, -2, 3)
    old = replace(placed, position=(3, 1, 7))
    translator = shape.ShapeTranslator()
    assert translator.translate_shape(moved) == translator.translate_shape(old)
    assert translator.translate_shape(
        Shape3DIR(BooleanIR(support, moved, "join"))
    ) == translator.translate_shape(Shape3DIR(BooleanIR(support, old, "join")))
    assert moved.relative_placement() is placed.geometry
    assert moved.geometry.source is first
    assert first.geometry.source is placed


@pytest.mark.parametrize("operation", [AttachmentIR, AlignmentIR])
def test_absolute_target_after_relative_placement_preserves_support(operation):
    """Given: A Box placed on the top of an independent support.
    When: Position its bottom at an explicit absolute coordinate.
    Then: Preserve both references, datum and the equivalent initial command.
    """
    support = Shape3DIR(BoxIR(60, 40, 10))
    child = Shape3DIR(BoxIR(4, 6, 8))
    placed = Shape3DIR(operation(Reference(support, "top"), Reference(child, "bottom")))
    absolute = Position3DIR(placed, (3, 1, 7), Anchor.BOTTOM)
    result = Shape3DIR(absolute)
    assert absolute.source is placed
    assert absolute.displacement() == (3, 1, 2)
    assert result.relative_placement() is placed.geometry
    assert Reference(result, "bottom").frame().point == (3, 1, 7)
    assert result.orientation_frame() == placed.orientation_frame()
    translator = shape.ShapeTranslator()
    baseline = replace(placed, position=(3, 1, 2))
    assert translator.translate_shape(result) == translator.translate_shape(baseline)


@pytest.mark.parametrize("operation", [AttachmentIR, AlignmentIR])
def test_annotated_relative_placement_retains_original_references(operation):
    """Given: A placed analytic child with material and explicit appearance.
    When: Move, replace its color and position its bottom at an absolute target.
    Then: Preserve the original placement and material while replacing only color.
    """
    support = Shape3DIR(BoxIR(60, 40, 10))
    child = Shape3DIR(BoxIR(4, 6, 8))
    material = MaterialIR("PETG", 1.27)
    placed = Shape3DIR(
        operation(Reference(support, "top"), Reference(child, "bottom")),
        material=material,
        appearance="#112233",
    )
    moved = replace(placed.translated(2, 0, 0), appearance="#334455")
    result = moved.positioned(3, 1, 7, Anchor.BOTTOM)
    assert result.geometry.source is moved
    assert moved.geometry.source is placed
    assert result.relative_placement() is placed.geometry
    assert Reference(result, "bottom").frame().point == (3, 1, 7)
    baseline = replace(placed, position=(3, 1, 2), appearance="#334455")
    translator = shape.ShapeTranslator()
    (actual,) = translator.translate_shape(result)
    (expected,) = translator.translate_shape(baseline)
    assert actual.command == expected.command
    assert actual.material is expected.material is material
    assert actual.appearance == expected.appearance == "#334455"
    assert actual.presentation_sources == (id(moved), id(placed))
