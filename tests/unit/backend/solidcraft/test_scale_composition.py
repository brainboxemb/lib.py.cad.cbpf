"""Verify exact planning of derived affine origin expressions."""

import pytest

from cbpf.backend.solidcraft.commands.move import MoveCommand
from cbpf.backend.solidcraft.commands.rotate import RotateCommand
from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ComponentIR, ModelIR, Shape3DIR
from cbpf.ir.operations.history import (
    MaterialUse,
    RestrictedMaterial,
    lineage_of,
    restricted_material,
    restricted_origin,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import BinaryIR, LiteralIR, scale_length_by
from cbpf.ir.shape import (
    BodyMoveIR,
    BodyRotateIR,
    BooleanIR,
    ScaleIR,
    SplitIR,
    SplitSideIR,
    split_history,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies(
    "VER-SC-SHAPE-SCALE-COMPOSITION-PLAN", id="TEST-SCALE-COMPOSITION-PLAN"
)
def test_scale_chain_uses_derived_rotation_pivot():
    """Given: Two inferred-unit parameters used as position and scale factor.
    When: Plan scale, move and a rotation around the transformed origin.
    Then: Preserve exact operands and explicit length-by-factor expression.
    """
    x = ParameterIR("position", LiteralIR(10))
    f = ParameterIR("factor", LiteralIR(1.5))
    stock = Shape3DIR(BoxIR(6, 4, 6), position=(0, 3, 0), anchor="bottom")
    shifted = Shape3DIR(BodyMoveIR(stock, (x, 0, 0)))
    scaled = Shape3DIR(ScaleIR(shifted, (f, 0.5, 2), (2, -1, 1)))
    moved = Shape3DIR(BodyMoveIR(scaled, (4, -2, 3)))
    result = Shape3DIR(BodyRotateIR(moved, (0, 0, 30)))
    model = ModelIR((result,))
    commands, roots = ShapeTranslator().plan_model(model)
    assert roots == (4,)
    assert [step.target for step in commands] == [None, 0, 1, 2, 3]
    assert isinstance(commands[1].command, MoveCommand)
    assert isinstance(commands[2].command, ScaleCommand)
    assert isinstance(commands[3].command, MoveCommand)
    rotation = commands[4].command
    assert isinstance(rotation, RotateCommand)
    assert rotation.matrix is None
    assert rotation.origin == (
        "((2 mm + ((position + -2 mm) * factor)) + 4 mm)",
        -1,
        2,
    )


@pytest.mark.verifies(
    "VER-SC-SHAPE-SCALE-COMPOSITION-PLAN", id="TEST-SCALE-DERIVED-ROLES"
)
def test_derived_length_product_preserves_unit_roles():
    """Given: Two inferred parameters in a derived scale product.
    When: Resolve length and render a backend scalar.
    Then: Resolve their exact independent roles and refuse another output role.
    """
    x = ParameterIR("position", LiteralIR(10))
    f = ParameterIR("factor", LiteralIR(1.5))
    product = scale_length_by(x, f)
    assert isinstance(product, BinaryIR)
    assert product.operand_roles == ("mm", "")
    assert product.to_dict()["operand_roles"] == ["mm", ""]
    assert product.evaluate() == 15
    assert native_scalar(product) == "(position * factor)"
    assert [
        (p.name, p.unit)
        for p in resolve_parameters((), extra_scalars=((product, "mm"),))
    ] == [
        ("position", "mm"),
        ("factor", ""),
    ]
    with pytest.raises(ForgeError):
        native_scalar(product, "")
    assert "operand_roles" not in BinaryIR("*", LiteralIR(2), LiteralIR(3)).to_dict()


@pytest.mark.parametrize("local", [False, True])
@pytest.mark.parametrize(
    "history, operation, expected_use",
    [
        ("scale", "move", MaterialUse.MOVE),
        ("scale", "rotate", MaterialUse.ROTATE),
        ("scale", "scale", MaterialUse.SCALE),
        ("scale", "cut", None),
        ("retained", "move", MaterialUse.MOVE),
        ("retained", "rotate", None),
        ("retained", "scale", None),
        ("retained", "cut", None),
        ("complete", "move", None),
        ("complete", "rotate", None),
        ("complete", "scale", None),
        ("complete", "cut", None),
    ],
)
def test_existing_neutral_continuation_and_plan_agree(
    local, history, operation, expected_use
):
    """Given: A neutral history and the same independent root or component owner.
    When: Construct a consuming operation directly, bypassing the frontend.
    Then: Enforce the existing continuation matrix and preserve exact command use.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    if history == "scale":
        source = Shape3DIR(ScaleIR(stock, 2))
    else:
        keep = Keep.POSITIVE if history == "retained" else Keep.BOTH
        source = Shape3DIR(SplitIR(stock, Plane.YZ, keep))

    def construct():
        geometry = {
            "move": lambda: BodyMoveIR(source, (3, 0, 0)),
            "rotate": lambda: BodyRotateIR(source, (0, 0, 10)),
            "scale": lambda: ScaleIR(source, 2),
            "cut": lambda: BooleanIR(source, Shape3DIR(BoxIR(2, 2, 2)), "cut"),
        }[operation]()
        result = Shape3DIR(geometry)
        owner = ComponentIR("Part", (result,)) if local else None
        ModelIR((owner,) if owner is not None else (result,))
        return result, owner

    if expected_use is None:
        with pytest.raises(ForgeError):
            construct()
        return
    result, owner = construct()
    lineage = lineage_of(result)
    assert lineage is not None and lineage.receiver is source
    assert lineage.use is expected_use
    model = ModelIR((result,))
    before = model.to_dict()
    commands, roots = ShapeTranslator().plan_model(model, owner=owner)
    assert roots == (2,)
    assert commands[-1].target == 1
    assert commands[-1].command.material_use is expected_use
    assert model.to_dict() == before


def test_restricted_origin_preserves_exact_receiver_and_role():
    """Given: Restricted results and their ordered continuation histories.
    When: Resolve the restriction and its authored origin.
    Then: Preserve the exact origin without crossing unrelated operations.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    scale = Shape3DIR(ScaleIR(stock, 2))
    moved_scale = Shape3DIR(BodyMoveIR(scale, (1, 0, 0)))
    rotated_scale = Shape3DIR(BodyRotateIR(moved_scale, (0, 0, 10)))
    state, origin = restricted_origin(rotated_scale)
    assert state is RestrictedMaterial.SCALED and origin is scale
    assert restricted_material(rotated_scale) is RestrictedMaterial.SCALED
    assert split_history(rotated_scale) is None

    producer = Shape3DIR(SplitIR(stock, Plane.YZ))
    role = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    moved_role = Shape3DIR(BodyMoveIR(role, (1, 0, 0)))
    state, origin = restricted_origin(moved_role)
    assert state is RestrictedMaterial.RETAINED_SPLIT and origin is role
    assert split_history(moved_role) is role.geometry
    assert restricted_material(moved_role) is RestrictedMaterial.RETAINED_SPLIT
    assert restricted_origin(producer) == (
        RestrictedMaterial.COMPLETE_SPLIT,
        producer,
    )

    cut = Shape3DIR(BooleanIR(scale, Shape3DIR(BoxIR(2, 2, 2)), "cut"))
    assert restricted_origin(cut) is None
    with pytest.raises(ForgeError):
        ModelIR((cut,))


@pytest.mark.parametrize(
    ("family", "restriction", "owner_message", "planner_message"),
    [
        (
            "scale",
            RestrictedMaterial.SCALED,
            "contiguous transform chain",
            "ordered Scale, Move and Rotate",
        ),
        (
            "retained",
            RestrictedMaterial.RETAINED_SPLIT,
            "Split",
            "Retained Split supports only relative Move",
        ),
        (
            "selected",
            RestrictedMaterial.RETAINED_SPLIT,
            "Split",
            "Retained Split supports only relative Move",
        ),
    ],
)
def test_owner_and_planner_consult_shared_continuation_policy(
    monkeypatch, family, restriction, owner_message, planner_message
):
    """Given: A valid moved restricted result and a changed continuation policy.
    When: Validate ownership and separately plan the existing model.
    Then: Both independent checks consult the shared policy.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    siblings: tuple[Shape3DIR, ...] = ()
    if family == "scale":
        source = Shape3DIR(ScaleIR(stock, 2))
    elif family == "retained":
        source = Shape3DIR(SplitIR(stock, Plane.YZ, Keep.POSITIVE))
    else:
        partition = Shape3DIR(SplitIR(stock, Plane.YZ))
        source = Shape3DIR(SplitSideIR(partition, Keep.POSITIVE))
        siblings = (Shape3DIR(SplitSideIR(partition, Keep.NEGATIVE)),)
    moved = Shape3DIR(BodyMoveIR(source, (1, 0, 0)))
    roots = (moved, *siblings)
    model = ModelIR(roots)
    original = RestrictedMaterial.accepts

    def accepts(kind, use):
        if kind is restriction and use is MaterialUse.MOVE:
            return False
        return original(kind, use)

    monkeypatch.setattr(RestrictedMaterial, "accepts", accepts)
    with pytest.raises(ForgeError, match=owner_message):
        ModelIR(roots)

    # Isolate the planner check from the owner audit, already tested above.
    translator = ShapeTranslator()
    monkeypatch.setattr(translator, "validate_pattern_tool_uses", lambda model: None)
    with pytest.raises(ForgeError, match=planner_message):
        translator.plan_model(model)


@pytest.mark.parametrize("symbolic", [False, True])
@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.parametrize("selected", [False, True])
def test_split_move_authoring_preserves_exact_retained_side(symbolic, keep, selected):
    """Given: A split with individually retained material roles.
    When: Move one retained or selected role with an authored offset.
    Then: Preserve exact role identity and the zero-offset identity rule.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    partition = Shape3DIR(SplitIR(stock, Plane.YZ))
    role = (
        Shape3DIR(SplitSideIR(partition, keep))
        if selected
        else Shape3DIR(SplitIR(stock, Plane.YZ, keep))
    )
    dx = ParameterIR("shift_mm", LiteralIR(4), "mm") if symbolic else 4
    moved = role.translated(dx, 0, 0)
    assert isinstance(moved.geometry, BodyMoveIR)
    assert moved.geometry.source is role
    assert moved.geometry == BodyMoveIR(role, (dx, 0, 0))
    assert moved.name is None
    assert role.translated(0, 0, 0) is role
    assert moved.translated(0, 0, 0) is moved
    assert restricted_origin(moved) == (RestrictedMaterial.RETAINED_SPLIT, role)


@pytest.mark.parametrize("symbolic", [False, True])
def test_complete_partition_move_is_refused(symbolic):
    """Given: A complete partition and a literal or symbolic offset.
    When: Construct a Move through either neutral authoring path.
    Then: Both paths refuse the aggregate with the same diagnostic.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    partition = Shape3DIR(SplitIR(stock, Plane.YZ))
    dx = ParameterIR("shift_mm", LiteralIR(4), "mm") if symbolic else 4
    with pytest.raises(ForgeError) as convenience:
        partition.translated(dx, 0, 0)
    with pytest.raises(ForgeError) as direct:
        BodyMoveIR(partition, (dx, 0, 0))
    assert convenience.value.code == direct.value.code == "INVALID_SPLIT"


def test_scale_and_split_share_stable_moved_stock_policy():
    """Plan Scale and Split using the same original stable stock history.

    Given: A symbolic Move on a Box and the same Move on an annotated Box.
    When: Plan Scale or retained Split from each source.
    Then: Bind the clean stock through its original Move and reject the
          annotated source before CAD execution.
    """
    dx = ParameterIR("shift_mm", LiteralIR(4), "mm")
    stock = Shape3DIR(BoxIR(20, 8, 6))
    moved = stock.translated(dx, 0, 0)
    painted = Shape3DIR(BoxIR(20, 8, 6), appearance="#AABBCC").translated(dx, 0, 0)

    scaled = Shape3DIR(ScaleIR(moved, 2))
    retained = Shape3DIR(SplitIR(moved, Plane.YZ, Keep.POSITIVE))
    for result, command_name in (
        (scaled, "solid.scale"),
        (retained, "solid.split_body"),
    ):
        model = ModelIR((result,))
        before = model.to_dict()
        commands, roots = ShapeTranslator().plan_model(model)
        assert roots == (2,)
        assert [step.target for step in commands] == [None, 0, 1]
        assert isinstance(commands[1].command, MoveCommand)
        bound = commands[-1].command.bind("Stock", None)
        assert bound.to_dict()["command"] == command_name
        assert model.to_dict() == before

    for result in (
        Shape3DIR(ScaleIR(painted, 2)),
        Shape3DIR(SplitIR(painted, Plane.YZ, Keep.POSITIVE)),
    ):
        with pytest.raises(ForgeError, match="stable unannotated"):
            ShapeTranslator().plan_model(ModelIR((result,)))


def test_independent_restricted_histories_and_ordinary_root():
    """Given: Independent scaled, retained and ordinary material roots.
    When: Plan the same Move on all three.
    Then: Preserve the exact receivers and only mark the retained Split Move.
    """
    scaled = Shape3DIR(ScaleIR(Shape3DIR(BoxIR(20, 8, 6)), 2))
    retained = Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, 6)), Plane.YZ, Keep.POSITIVE))
    ordinary = Shape3DIR(BoxIR(20, 8, 6))
    dx = ParameterIR("shift_mm", LiteralIR(3), "mm")
    results = tuple(
        Shape3DIR(BodyMoveIR(source, (dx, 0, 0)))
        for source in (scaled, retained, ordinary)
    )
    commands, roots = ShapeTranslator().plan_model(ModelIR(results))
    assert roots == (2, 5, 7)
    for root, target, is_retained in zip(
        (2, 5, 7), (1, 4, 6), (False, True, False), strict=True
    ):
        step = commands[root]
        assert step.target == target
        assert isinstance(step.command, MoveCommand)
        assert step.command.retained_split is is_retained
