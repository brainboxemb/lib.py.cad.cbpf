"""Neutral operation relationships and receiver-only identity selection."""

import pytest

from cbpf.ir.component import ComponentIR, OccurrenceDatum
from cbpf.ir.configuration import local_features
from cbpf.ir.operations.history import (
    Continuity,
    Lineage,
    MaterialUse,
    Relation,
    RestrictedMaterial,
    Shape3DOperationIR,
    ShapeOperationCollection,
    can_name,
    can_suppress,
    is_pattern_source,
    lineage_of,
    material_dependencies,
    operation_matches,
    receiver_history,
    resolve_applied,
    restricted_origin,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.primitives3d.hole import HoleIR
from cbpf.ir.primitives3d.plastic import BossIR, PlasticIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyPatternIR,
    BodyRenameIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    JointCutIR,
    Move3DIR,
    Reference,
    ScaleIR,
    Shape3DIR,
    ShellIR,
    SplitIR,
    SplitSideIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Faces, Keep, Plane
from cbpf.shared.geometry.anchor import Anchor


def test_receiver_spine_excludes_tool_history():
    """Given: A join with a separately cut tool and later receiver operations.
    When: Inspect the receiver history and immediate material dependencies.
    Then: Retain exact receiver nodes without following the tool's private cut.
    """
    base = Shape3DIR(BoxIR(30, 20, 6))
    tool = Shape3DIR(BoxIR(5, 6, 8))
    private_cutter = Shape3DIR(BoxIR(2, 2, 8))
    private_cut = Shape3DIR(BooleanIR(tool, private_cutter, "cut"))
    join = Shape3DIR(BooleanIR(base, private_cut, "join"))
    cutter = Shape3DIR(BoxIR(3, 3, 10))
    cut = Shape3DIR(BooleanIR(join, cutter, "cut"))
    shell = Shape3DIR(ShellIR(cut, 1, (Faces.TOP,)))
    renamed = Shape3DIR(BodyRenameIR(shell, "Receiver"))

    assert tuple(map(id, receiver_history(renamed))) == tuple(
        map(id, (renamed, shell, cut, join))
    )
    assert tuple(map(id, material_dependencies(join))) == (id(base), id(private_cut))
    assert material_dependencies(base) == ()
    assert lineage_of(base) is None
    assert resolve_applied(renamed, private_cut) is join
    assert resolve_applied(renamed, cutter) is cut
    (matched_shell,) = operation_matches(renamed, shell)
    assert matched_shell is shell
    assert not is_pattern_source(shell)
    assert operation_matches(renamed, private_cutter) == ()
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        resolve_applied(renamed, private_cutter)
    assert renamed.operations.offsets((cut,), eligible=is_pattern_source) == (2,)
    assert renamed.operations.resolve_refs((2,), eligible=is_pattern_source)[0] is cut
    with pytest.raises(ForgeError):
        renamed.operations.resolve_refs((1,), eligible=is_pattern_source)


def test_equal_and_reused_boolean_tools_require_exact_identity():
    """Given: Two equal tools and repeated use of one authored tool.
    When: Resolve the selected operand or exact applied result.
    Then: Reject equality and ambiguous reuse but accept a unique result.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    equal = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    second = Shape3DIR(BooleanIR(cut, tool, "cut"))
    alias = tool

    assert tool == equal and tool is not equal
    assert resolve_applied(cut, alias) is cut
    for receiver, selected in ((cut, equal), (second, tool)):
        with pytest.raises(ForgeError) as caught:
            resolve_applied(receiver, selected)
        assert caught.value.code == "INVALID_FEATURE"
    assert resolve_applied(second, cut) is cut
    assert resolve_applied(second, second) is second
    assert tuple(map(id, receiver_history(second))) == (id(second), id(cut))


def test_native_applications_use_authored_keys_not_dimensions():
    """Given: A drill and Boss on a common receiver, with repeated drill use.
    When: Resolve the authored tokens and exact intermediate application.
    Then: Keep neutral CUT/JOIN semantics and reject ambiguous drill identity.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    drill_key, boss_key = object(), object()
    hole = Shape3DIR(
        HoleIR(base, 2, 4, (0, 0, 2), (0, 0, -1), authored_source=drill_key)
    )
    boss = Shape3DIR(PlasticIR(hole, BossIR(6, 3), (5, 0, 2), authored_source=boss_key))
    repeated = Shape3DIR(
        HoleIR(boss, 2, 4, (0, 0, 2), (0, 0, -1), authored_source=drill_key)
    )
    hole_relation = lineage_of(hole)
    boss_relation = lineage_of(boss)
    assert hole_relation is not None and hole_relation.relation is Relation.CUT
    assert boss_relation is not None and boss_relation.relation is Relation.JOIN
    assert resolve_applied(repeated, boss_key) is boss
    assert resolve_applied(repeated, hole) is hole
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        resolve_applied(repeated, drill_key)
    with pytest.raises(ForgeError):
        resolve_applied(repeated, object())
    assert "authored_source" not in boss.to_dict()


@pytest.mark.parametrize("kind", ["copy", "mirror", "body-pattern"])
def test_independent_body_history_stops_at_boundary(kind):
    """Given: A receiver with a cut, followed by an independent body operation.
    When: Inspect the new body's receiver history and dependencies.
    Then: Retain the boundary and source dependency but reject the old cut.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    if kind == "copy":
        geometry = BodyCopyIR(cut)
    elif kind == "mirror":
        geometry = BodyMirrorIR(cut, Plane.YZ)
    else:
        geometry = BodyPatternIR(cut, "linear", (2,), (30,), (1, 0, 0))
    boundary = Shape3DIR(geometry)
    moved = Shape3DIR(Move3DIR(boundary, (2, 0, 0)))
    relation = lineage_of(boundary)
    assert relation is not None and relation.continuity is Continuity.BOUNDARY
    assert tuple(map(id, receiver_history(moved))) == (id(moved), id(boundary))
    assert material_dependencies(boundary)[0] is cut
    assert operation_matches(moved, tool) == ()
    assert operation_matches(moved, cut) == ()
    (matched_boundary,) = operation_matches(moved, boundary)
    assert matched_boundary is boundary
    assert not is_pattern_source(boundary)
    for selected in (tool, cut, boundary, moved):
        with pytest.raises(ForgeError):
            resolve_applied(moved, selected)


@pytest.mark.parametrize("kind", ["attachment", "alignment"])
def test_placement_retains_two_dependencies_but_stops_receiver_history(kind):
    """Given: Two separately authored bodies with cardinal references.
    When: Attach or align the child to its target.
    Then: Expose both dependencies without crossing the placement boundary.
    """
    target = Shape3DIR(BoxIR(20, 20, 4))
    child = Shape3DIR(BoxIR(2, 2, 8))
    target_ref, child_ref = Reference(target, "top"), Reference(child, "bottom")
    geometry = (
        AttachmentIR(target_ref, child_ref)
        if kind == "attachment"
        else AlignmentIR(target_ref, child_ref)
    )
    placed = Shape3DIR(geometry)
    relation = lineage_of(placed)
    assert relation is not None and relation.continuity is Continuity.BOUNDARY
    assert relation.relation is (
        Relation.ATTACH if kind == "attachment" else Relation.ALIGN
    )
    assert tuple(map(id, material_dependencies(placed))) == (id(child), id(target))
    assert tuple(map(id, receiver_history(placed))) == (id(placed),)
    (matched,) = operation_matches(placed, placed)
    assert matched is placed
    assert not is_pattern_source(placed)
    assert operation_matches(placed, target) == ()
    assert operation_matches(placed, child) == ()


def test_feature_pattern_keeps_continuity_and_exact_repeat_identity():
    """Given: A selected cut repeated by a legacy feature pattern.
    When: Inspect the lineage of the resulting receiver.
    Then: Keep the material-only policy and admit the repeat for composition.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    pattern = Shape3DIR(
        BodyPatternIR(cut, "linear", (2,), (5,), (1, 0, 0), operation_refs=(0,))
    )
    relation = lineage_of(pattern)
    assert relation is not None and relation.continuity is Continuity.SAME
    assert resolve_applied(pattern, tool) is cut
    assert pattern.operations.offsets((cut,)) == (1,)
    assert pattern.operations.resolve_refs((1,))[0] is cut
    (matched_pattern,) = operation_matches(pattern, pattern)
    assert matched_pattern is pattern
    assert is_pattern_source(pattern)
    assert resolve_applied(pattern, pattern, eligible=is_pattern_source) is pattern
    assert pattern.operations.offsets((pattern,), eligible=is_pattern_source) == (0,)
    (resolved,) = pattern.operations.resolve_refs((0,), eligible=is_pattern_source)
    assert resolved is pattern
    with pytest.raises(ForgeError):
        resolve_applied(pattern, pattern)
    for offset in (0, -1, True, 2):
        with pytest.raises(ForgeError):
            pattern.operations.resolve_refs((offset,))


def test_intersection_is_ancestry_not_an_applied_feature_seed():
    """Given: A cut followed by an intersection and a move.
    When: Resolve the earlier cut and inspect invalid seed offsets.
    Then: Preserve the receiver chain but exclude intersection and transforms.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    mask = Shape3DIR(BoxIR(10, 10, 10))
    intersect = Shape3DIR(BooleanIR(cut, mask, "intersect"))
    moved = Shape3DIR(Move3DIR(intersect, (1, 0, 0)))
    assert resolve_applied(moved, tool) is cut
    assert moved.operations.offsets((cut,)) == (2,)
    assert moved.operations.resolve_refs((2,))[0] is cut
    (matched_intersection,) = operation_matches(moved, mask)
    assert matched_intersection is intersect
    (matched_move,) = operation_matches(moved, moved)
    assert matched_move is moved
    assert not is_pattern_source(intersect)
    assert not is_pattern_source(moved)
    assert operation_matches(moved, base) == ()
    for selected in (mask, intersect, moved, base):
        with pytest.raises(ForgeError):
            resolve_applied(moved, selected)
    for offset in (0, 1, 3):
        with pytest.raises(ForgeError):
            moved.operations.resolve_refs((offset,))


def test_receiver_walk_rejects_cycles_by_identity():
    """Given: A deliberately corrupted circular IR dependency.
    When: Walk the receiver history.
    Then: Raise a neutral diagnostic instead of hanging or recursing.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    geometry = Move3DIR(cut, (1, 0, 0))
    moved = Shape3DIR(geometry)
    object.__setattr__(geometry, "source", moved)
    with pytest.raises(ForgeError, match="Cyclic receiver history"):
        tuple(receiver_history(moved))


@pytest.mark.parametrize(
    "selectors",
    [
        {"operation_refs": (True,)},
        {"operation_refs": (-1,)},
        {"operation_refs": (1,)},
        {"operation_refs": 0},
        {"operation_refs": [0]},
    ],
)
def test_invalid_or_multiple_operation_selectors(selectors):
    """Given: An applied cut with a receiver-spine source.
    When: Construct an invalid offset or malformed reference collection in IR.
    Then: Reject the inconsistent authored intent before backend use.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    with pytest.raises(ForgeError) as caught:
        BodyPatternIR(cut, "linear", (2,), (5,), (1, 0, 0), **selectors)
    assert caught.value.code == "INVALID_FEATURE"
    assert caught.value.phase == "model_definition"


def test_named_operation_policy_does_not_expand_with_generic_selection():
    """Given: A named modifier, cut and additive join on one receiver.
    When: Inspect named provenance and naming/suppression eligibility.
    Then: Keep naming and suppression rules independent of pattern selection.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    modifier = Shape3DIR(
        EdgeModifierIR(base, 1, Edges.VERTICAL), operation_name="Round"
    )
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(modifier, tool, "cut"), feature_name="Bore")
    join = Shape3DIR(BooleanIR(cut, Shape3DIR(BoxIR(3, 3, 3)), "join"))

    assert cut.operation_names() == ("Round",)
    assert join.operation_names() == ()
    assert can_name(cut) and can_suppress(cut)
    assert not can_name(join) and not can_suppress(join)
    assert resolve_applied(join, join) is join
    assert local_features((join,))[0] is cut
    copy = Shape3DIR(BodyCopyIR(join))
    assert local_features((copy,))[0] is cut
    with pytest.raises(ForgeError):
        resolve_applied(copy, cut)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_operation_identity_is_independent_of_feature_eligibility(kind):
    """Given: A modifier followed by a cut and a receiver move.
    When: Match the exact earlier modifier independently of its use.
    Then: Identify the modifier but retain existing feature restrictions.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    modifier = Shape3DIR(EdgeModifierIR(base, 1, Edges.VERTICAL, kind=kind))
    equal = Shape3DIR(EdgeModifierIR(base, 1, Edges.VERTICAL, kind=kind))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(modifier, tool, "cut"))
    moved = Shape3DIR(Move3DIR(cut, (1, 0, 0)))

    (matched,) = operation_matches(moved, modifier)
    assert matched is modifier
    assert equal == modifier and equal is not modifier
    assert operation_matches(moved, equal) == ()
    assert not can_suppress(modifier)
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        resolve_applied(moved, modifier)
    with pytest.raises(ForgeError):
        moved.operations.offsets((modifier,))
    with pytest.raises(ForgeError):
        moved.operations.resolve_refs((2,))
    assert moved.operations.offsets((cut,)) == (1,)
    assert moved.operations.resolve_refs((1,))[0] is cut
    assert operation_matches(Shape3DIR(BodyCopyIR(moved)), modifier) == ()
    assert is_pattern_source(modifier)
    assert resolve_applied(moved, modifier, eligible=is_pattern_source) is modifier
    assert moved.operations.offsets((modifier,), eligible=is_pattern_source) == (2,)
    (resolved,) = moved.operations.resolve_refs((2,), eligible=is_pattern_source)
    assert resolved is modifier
    pattern = BodyPatternIR(moved, "linear", (2,), (5,), (1, 0, 0), operation_refs=(2,))
    assert pattern.feature_source() is modifier
    assert pattern.to_dict()["operation_refs"] == [2]


def test_operation_matches_expose_ambiguous_operand_without_guessing():
    """Given: The same operand applied twice and an equal unrelated operand.
    When: Match operands and exact result snapshots.
    Then: Report both applications in history order, without equality fallback.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    equal = Shape3DIR(BoxIR(2, 2, 8))
    first = Shape3DIR(BooleanIR(base, tool, "cut"))
    second = Shape3DIR(BooleanIR(first, tool, "cut"))

    latest, earliest = operation_matches(second, tool)
    assert latest is second
    assert earliest is first
    (matched,) = operation_matches(second, first)
    assert matched is first
    assert operation_matches(second, equal) == ()
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        resolve_applied(second, tool)
    assert resolve_applied(second, first) is first


def test_legacy_policy_filters_matches_before_rejecting_ambiguity():
    """Given: The same operand used for a cut and then an intersection.
    When: Match its identity and apply the existing cut/join policy.
    Then: Retain both identity matches but resolve only the eligible cut.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"), feature_name="Bore")
    intersect = Shape3DIR(BooleanIR(cut, tool, "intersect"))

    latest, earliest = operation_matches(intersect, tool)
    assert latest is intersect
    assert earliest is cut
    assert resolve_applied(intersect, tool) is cut
    assert can_suppress(cut)
    assert not can_suppress(intersect)
    pattern = BodyPatternIR(
        intersect, "linear", (2,), (5,), (1, 0, 0), operation_refs=(1,)
    )
    assert pattern.feature_source() is cut
    serialized = pattern.to_dict()
    assert serialized["operation_refs"] == [1]


def test_dual_role_result_and_operand_remains_ambiguous():
    """Given: An earlier cut result later used as an applied operand.
    When: Match that object under the pattern eligibility policy.
    Then: Reject two eligible applications rather than guessing precedence.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    first = Shape3DIR(BooleanIR(base, tool, "cut"))
    later = Shape3DIR(BooleanIR(first, first, "join"))

    latest, earliest = operation_matches(later, first)
    assert latest is later
    assert earliest is first
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        resolve_applied(later, first, eligible=is_pattern_source)


@pytest.mark.parametrize(
    "selectors",
    [
        {"operation_refs": ()},
        {"operation_refs": (0, 0)},
        {"operation_refs": (True, 1)},
        {"operation_refs": (-1, 0)},
        {"operation_refs": (0, 2)},
        {"operation_refs": (0, "1")},
        {"operation_refs": (1, 1)},
        {"operation_refs": (0, 1, 2)},
    ],
)
def test_invalid_group_selectors(selectors):
    """Given: Two applied operations on the same receiver.
    When: Construct invalid group offsets or repeated operations.
    Then: Reject the inconsistent intent before backend execution.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    cutter = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, cutter, "cut"))
    modifier = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    with pytest.raises(ForgeError) as caught:
        BodyPatternIR(modifier, "circular", (3,), (), (0, 0, 1), **selectors)
    assert caught.value.code == "INVALID_FEATURE"


@pytest.mark.parametrize("reverse", [False, True])
def test_shared_operation_refs_round_trip(reverse):
    """Given: A cut, chamfer, and intervening non-feature translation.
    When: Encode the two selected operations in either order and decode them.
    Then: Preserve the exact oldest-first snapshots and their spine offsets.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    cutter = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, cutter, "cut"))
    bevel = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    moved = Shape3DIR(Move3DIR(bevel, (1, 0, 0)))
    selected = (bevel, cut) if reverse else (cut, bevel)

    refs = moved.operations.offsets(selected, eligible=is_pattern_source)
    assert refs == (2, 1)
    first, second = moved.operations.resolve_refs(refs, eligible=is_pattern_source)
    assert first is cut
    assert second is bevel
    assert moved.operations.resolve_refs((1, 2), eligible=is_pattern_source)[0] is cut
    assert moved.operations.offsets((bevel,), eligible=is_pattern_source) == (1,)
    assert moved.operations.resolve_refs((1,), eligible=is_pattern_source)[0] is bevel


@pytest.mark.parametrize("refs", [(), (0, 0), (True,), (-1,), (2,), (0.0,)])
def test_shared_operation_refs_reject_invalid_offsets(refs):
    """Given: A receiver with one applied cut and its chamfer.
    When: Decode malformed, duplicate or out-of-range references.
    Then: Raise the neutral model-definition diagnostic.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    cut = Shape3DIR(BooleanIR(base, Shape3DIR(BoxIR(2, 2, 8)), "cut"))
    bevel = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    with pytest.raises(ForgeError) as caught:
        bevel.operations.resolve_refs(refs, eligible=is_pattern_source)
    assert caught.value.code == "INVALID_FEATURE"
    assert caught.value.phase == "model_definition"


@pytest.mark.parametrize("case", ["empty", "duplicate", "equal", "boundary", "policy"])
def test_shared_operation_offsets_reject_invalid_identity(case):
    """Given: Exact receiver operations, an equal object and a body copy.
    When: Encode an invalid selection or use an ineligible operation policy.
    Then: Reject it without substituting equal geometry or crossing history.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    equal = Shape3DIR(BooleanIR(base, tool, "cut"))
    bevel = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    receiver = Shape3DIR(BodyCopyIR(bevel)) if case == "boundary" else bevel
    targets = {
        "empty": (),
        "duplicate": (cut, cut),
        "equal": (equal,),
        "boundary": (cut,),
        "policy": (bevel,),
    }[case]
    assert equal == cut and equal is not cut
    with pytest.raises(ForgeError) as caught:
        if case == "policy":
            receiver.operations.offsets(targets)
        else:
            receiver.operations.offsets(targets, eligible=is_pattern_source)
    assert caught.value.code == "INVALID_FEATURE"


def test_shared_operation_refs_respect_policy_and_body_boundary():
    """Given: A cut, a chamfer, and a copied receiver.
    When: Decode the modifier with cut-only policy or an offset past the copy.
    Then: Reject both, while the applied-feature policy admits the modifier.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    cut = Shape3DIR(BooleanIR(base, Shape3DIR(BoxIR(2, 2, 8)), "cut"))
    bevel = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    copied = Shape3DIR(BodyCopyIR(bevel))
    with pytest.raises(ForgeError):
        bevel.operations.resolve_refs((0,))
    with pytest.raises(ForgeError):
        copied.operations.resolve_refs((1,), eligible=is_pattern_source)
    assert bevel.operations.resolve_refs((0,), eligible=is_pattern_source)[0] is bevel


@pytest.mark.parametrize("kind", ["primitive", "attachment", "alignment", "cut"])
def test_move_authoring_preserves_existing_placement_boundary(kind):
    """Given: A placed primitive or an ordered material history.
    When: Author literal and symbolic displacements through both paths.
    Then: Preserve placement or exact ordered source, as appropriate.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    child = Shape3DIR(BoxIR(2, 2, 8))
    if kind == "primitive":
        owner = base
    elif kind == "cut":
        owner = Shape3DIR(BooleanIR(base, child, "cut"))
    else:
        target_ref = Reference(base, "top")
        child_ref = Reference(child, "bottom")
        geometry = (
            AttachmentIR(target_ref, child_ref)
            if kind == "attachment"
            else AlignmentIR(target_ref, child_ref)
        )
        owner = Shape3DIR(geometry)
    literal = owner.translated(3, -2, 4)
    if kind == "cut":
        assert isinstance(literal.geometry, Move3DIR)
        assert literal.geometry.source is owner
        assert literal.geometry == Move3DIR(owner, (3, -2, 4))
        assert owner.translated(0, 0, 0) is owner
    else:
        assert literal.geometry is owner.geometry
        assert literal.position == (3, -2, 4)
        if kind == "primitive":
            explicit = Move3DIR(owner, (3, -2, 4))
            assert explicit.source is owner
            assert explicit.offset == (3, -2, 4)
            assert (
                Shape3DIR(explicit).origin_coordinates() == literal.origin_coordinates()
            )
        else:
            with pytest.raises(ForgeError, match="Expected a composite body"):
                Move3DIR(owner, (3, -2, 4))
    offset = ParameterIR("offset_mm", LiteralIR(-5), "mm")
    symbolic = owner.translated(offset, 0, 0)
    assert isinstance(symbolic.geometry, Move3DIR)
    assert symbolic.geometry.source is owner
    assert symbolic.geometry.offset[0] is offset
    assert symbolic.geometry == Move3DIR(owner, (offset, 0, 0))
    with pytest.raises(
        ForgeError, match="Expected nonzero offset|Expected a composite body"
    ):
        Move3DIR(owner, (0, 0, 0))


@pytest.mark.verifies("VER-SHAPE-OPERATION-OBJECTS", id="TEST-SHAPE-OPERATION-OBJECTS")
def test_shape_owns_original_operations_and_operands():
    """Given: A composed shape and independently constructed tool.
    When: Inspect the operation collection and exact participants.
    Then: Retain the original objects, ordered receiver history and tool boundary.
    """
    base = Shape3DIR(BoxIR(30, 20, 6))
    tool = Shape3DIR(BoxIR(3, 3, 10))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    drill = Shape3DIR(HoleIR(cut, 2, 4, (5, 0, 3), (0, 0, -1)))
    pattern = Shape3DIR(
        BodyPatternIR(drill, "linear", (2,), (5,), (1, 0, 0), operation_refs=(0,))
    )
    bevel = Shape3DIR(EdgeModifierIR(pattern, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    moved = Shape3DIR(Move3DIR(bevel, (2, 0, 0)))
    expected = (base, cut, drill, pattern, bevel, moved)
    operations = moved.operations.ordered()
    assert len(operations) == len(expected)
    assert all(
        operation is node.geometry
        for operation, node in zip(operations, expected, strict=True)
    )
    assert all(isinstance(operation, Shape3DOperationIR) for operation in operations)
    assert tuple(map(id, moved.operations.snapshots())) == tuple(
        map(id, reversed(expected))
    )
    assert tuple(map(id, receiver_history(moved))) == tuple(
        map(id, reversed(expected[1:]))
    )
    assert base.producer.operands().items == ()
    assert cut.producer.operands().by_role("receiver")[0] is base
    assert cut.producer.operands().by_role("tool")[0] is tool
    assert drill.producer.operands().by_role("receiver")[0] is cut
    assert pattern.producer.operands().by_role("operation")[0] is drill
    assert bevel.producer.operands().by_role("selection")[0] is bevel.geometry.edges
    assert all(operation is not tool.producer for operation in operations)
    copied = Shape3DIR(BodyCopyIR(moved))
    assert copied.operations.ordered() == (copied.producer,)
    assert copied.producer.operands().by_role("receiver")[0] is moved
    assert len(base.operations.ordered()) == 1
    assert "operations" not in moved.to_dict()


@pytest.mark.verifies("VER-SHAPE-OPERATION-ROLES", id="TEST-SHAPE-OPERATION-ROLES")
def test_operation_roles_do_not_duplicate_partition_producer():
    """Given: A joint cut and both selected roles of a separate partition.
    When: Inspect operand and producer identities.
    Then: Keep target order and one shared partition operation, not two copies.
    """
    first = Shape3DIR(BoxIR(20, 20, 4))
    second = Shape3DIR(BoxIR(20, 20, 4))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    joint = Shape3DIR(JointCutIR((first, second), tool))
    operands = joint.producer.operands()
    assert tuple(map(id, operands.by_role("target"))) == (id(first), id(second))
    assert operands.by_role("tool")[0] is tool
    assert operands.by_role("receiver") == ()
    assert tuple(map(id, material_dependencies(joint))) == (
        id(first),
        id(second),
        id(tool),
    )
    split = Shape3DIR(SplitIR(first, Plane.YZ))
    positive = Shape3DIR(SplitSideIR(split, Keep.POSITIVE))
    negative = Shape3DIR(SplitSideIR(split, Keep.NEGATIVE))
    assert positive.producer is negative.producer is split.geometry
    assert positive.operations.ordered() == (split.geometry,)
    assert negative.operations.ordered() == (split.geometry,)
    assert material_dependencies(positive)[0] is split


@pytest.mark.verifies("VER-SHAPE-GENERIC-PRODUCER", id="TEST-SHAPE-GENERIC-PRODUCER")
def test_shape_accepts_a_new_operation_without_a_concrete_type_list():
    """Given: A neutral producer outside the existing concrete operation families.
    When: Construct and translate its authored Shape3DIR and inspect placement.
    Then: The common contract works without changing Shape3DIR's type dispatch.
    """

    class IndependentProducer(Shape3DOperationIR):
        def to_dict(self):
            return {"type": "independent_producer"}

    operation = IndependentProducer()
    body = Shape3DIR(operation)
    assert body.producer is operation
    assert body.operations.ordered() == (operation,)
    assert body.to_dict()["geometry"] == {"type": "independent_producer"}
    assert body.center_position() == (0, 0, 0)
    moved = body.translated(1, 2, 3)
    assert isinstance(moved.geometry, Move3DIR)
    assert moved.geometry.source is body
    with pytest.raises(ForgeError, match="Composite references"):
        body.orientation_frame()
    with pytest.raises(ForgeError, match="Expected typed geometry"):
        Shape3DIR(object())


def test_operation_policies_dispatch_without_concrete_family_checks():
    """Given: A new neutral producer declaring its own feature policies.
    When: Query the common capability helpers.
    Then: Dispatch to the original object without expanding type lists.
    """

    class IndependentOperation(Shape3DOperationIR):
        def __init__(self, source):
            self.source = source

        def to_dict(self):
            return {"type": "independent_operation"}

        def lineage(self):
            return Lineage(self.source)

        def allows_feature_name(self):
            return True

        def allows_feature_pattern(self):
            return True

    base = Shape3DIR(BoxIR(20, 20, 4))
    body = Shape3DIR(IndependentOperation(base), feature_name="Custom")
    assert can_name(body)
    assert is_pattern_source(body)
    assert not can_suppress(body)
    assert resolve_applied(body, body, eligible=is_pattern_source) is body


def test_restricted_origin_retains_exact_selected_partition_role():
    """Given: A complete partition and an independently selected role.
    When: Move the role and query its continuation restriction.
    Then: Resolve the selected snapshot, not the complete producer.
    """
    base = Shape3DIR(BoxIR(20, 20, 4))
    split = Shape3DIR(SplitIR(base, Plane.YZ))
    side = Shape3DIR(SplitSideIR(split, Keep.POSITIVE))
    moved = Shape3DIR(Move3DIR(side, (2, 0, 0)))
    complete = restricted_origin(split)
    retained = restricted_origin(moved)
    assert complete is not None
    assert complete[0] is RestrictedMaterial.COMPLETE_SPLIT
    assert complete[1] is split
    assert retained is not None
    assert retained[0] is RestrictedMaterial.RETAINED_SPLIT
    assert retained[1] is side
    assert material_dependencies(side)[0] is split


def test_join_operand_history_uses_the_producer_contract():
    """Given: A new eligible independent producer and two original join tools.
    When: Resolve the join operands through a copied and moved definition.
    Then: Preserve exact operand identities and order without a family list.
    """

    class IndependentProducer(Shape3DOperationIR):
        def to_dict(self):
            return {"type": "independent_producer"}

        def allows_join_operand_reference(self):
            return True

    base = Shape3DIR(IndependentProducer())
    first = Shape3DIR(BoxIR(2, 2, 8))
    second = Shape3DIR(Move3DIR(Shape3DIR(BodyCopyIR(base)), (3, 0, 0)))
    joined = Shape3DIR(BooleanIR(base, first, "join"))
    final = Shape3DIR(BooleanIR(joined, second, "join"))
    assert tuple(map(id, final.join_operands())) == tuple(
        map(id, (base, first, second))
    )


def test_pattern_references_include_intervening_operations_in_offsets():
    """Resolve cuts and holes on the complete authored receiver history.

    Given: A Boolean cut, ordinary join, intersection and hole in one history.
    When: Select the original hole, join and earlier cut by receiver offset.
    Then: Preserve the intervening operations and reject the intersection
          as a pattern source without renumbering the eligible operations.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    join = Shape3DIR(BooleanIR(cut, tool, "join"))
    intersect = Shape3DIR(BooleanIR(join, tool, "intersect"))
    hole = Shape3DIR(HoleIR(intersect, 2, 4, (5, 0, 3), (0, 0, -1)))
    assert tuple(map(id, receiver_history(hole))) == (
        id(hole),
        id(intersect),
        id(join),
        id(cut),
    )
    for index, expected in ((0, hole), (2, join), (3, cut)):
        pattern = BodyPatternIR(
            hole, "linear", (2,), (5,), (1, 0, 0), operation_refs=(index,)
        )
        assert pattern.feature_source() is expected
        assert pattern.to_dict()["operation_refs"] == [index]
    with pytest.raises(ForgeError):
        BodyPatternIR(hole, "linear", (2,), (5,), (1, 0, 0), operation_refs=(1,))


def test_pattern_and_mirror_resolve_unknown_neutral_cut_by_same_reference():
    """Resolve an original operation without a concrete producer registration.

    Given: An otherwise unknown cut operation on an existing cut result.
    When: Select both operations through the same receiver collection.
    Then: Pattern and Mirror resolve the same exact ordered snapshots.
    """

    class OtherCut(Shape3DOperationIR):
        def __init__(self, source):
            self.source = source

        def to_dict(self):
            return {"type": "other_cut"}

        def lineage(self):
            return Lineage(self.source, relation=Relation.CUT)

    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    result = Shape3DIR(OtherCut(cut))
    refs = result.operations.offsets((result, cut), eligible=is_pattern_source)
    pattern = BodyPatternIR(
        result, "linear", (2,), (5,), (1, 0, 0), operation_refs=refs
    )
    mirror = FeatureMirrorIR(result, Plane.YZ, refs)
    assert refs == (1, 0)
    assert tuple(map(id, pattern.feature_sources())) == (id(cut), id(result))
    assert tuple(map(id, mirror.feature_sources())) == (id(cut), id(result))


def test_reference_constructors_share_material_restriction_policy():
    """Retain the same material restrictions for face and datum references.

    Given: Ordinary, scaled, partitioned and joint material results.
    When: Construct a Face and a Reference on each original or moved owner.
    Then: Both retain the exact ordinary owner or report the same expected
          scale, split or joint diagnostic.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    for owner in (base, cut):
        assert Face(owner, Faces.TOP).owner is owner
        assert Reference(owner, "top").owner is owner

    scaled = Shape3DIR(ScaleIR(base, 2))
    complete = Shape3DIR(SplitIR(base, Plane.YZ))
    retained = Shape3DIR(SplitIR(base, Plane.YZ, Keep.POSITIVE))
    side = Shape3DIR(SplitSideIR(complete, Keep.NEGATIVE))
    joint = Shape3DIR(JointCutIR((base, cut), tool))
    cases = (
        (scaled, "INVALID_SCALE"),
        (scaled.translated(3, 0, 0), "INVALID_SCALE"),
        (scaled.rotated(0, 0, 30), "INVALID_SCALE"),
        (complete, "INVALID_SPLIT"),
        (retained, "INVALID_SPLIT"),
        (side, "INVALID_SPLIT"),
        (side.translated(3, 0, 0), "INVALID_SPLIT"),
        (joint, "UNSUPPORTED_REFERENCE"),
    )
    for owner, code in cases:
        with pytest.raises(ForgeError) as face:
            Face(owner, Faces.TOP)
        with pytest.raises(ForgeError) as datum:
            Reference(owner, "top")
        assert face.value.code == code
        assert face.value.phase == "model_definition"
        assert face.value.to_dict() == datum.value.to_dict()


def test_operation_name_uses_the_declared_exact_receiver():
    """Keep naming eligibility and uniqueness independent of concrete types.

    Given: A named edge modifier and a neutral operation declaring its receiver.
    When: Assign distinct or repeated operation names on that history.
    Then: The original named snapshots remain addressable, a duplicate
          name fails and an independent primitive cannot receive a name.
    """

    class NamedOperation(Shape3DOperationIR):
        def __init__(self, source):
            self.source = source

        def to_dict(self):
            return {"type": "named_operation"}

        def lineage(self):
            return Lineage(self.source)

        def operation_name_receiver(self):
            return self.source

    base = Shape3DIR(BoxIR(20, 20, 6))
    modifier = EdgeModifierIR(base, 1, Edges.VERTICAL)
    first = Shape3DIR(modifier, operation_name="First")
    assert modifier.operation_name_receiver() is base
    named = NamedOperation(first)
    second = Shape3DIR(named, operation_name="Second")
    assert second.producer is named
    assert second.named_operations()[0][1] is second
    assert second.named_operations()[1][1] is first
    assert second.to_dict()["operation_name"] == "Second"
    with pytest.raises(ForgeError, match="Duplicate operation name"):
        Shape3DIR(named, operation_name="First")
    with pytest.raises(ForgeError, match="exact nonempty modifier operation name"):
        Shape3DIR(base.geometry, operation_name="Invalid")


def test_restricted_result_metadata_uses_exact_receiver_and_role():
    """Validate metadata for scaled and partitioned material results.

    Given: Named scaled results, their transforms and independent Split roles.
    When: Construct the same result with its allowed name or extra metadata.
    Then: Preserve the scaled receiver's name and the unnamed partition
          roles; reject each extra field with the original diagnostic.
    """

    class OtherMove(Shape3DOperationIR):
        def __init__(self, source):
            self.source = source

        def to_dict(self):
            return {"type": "other_move"}

        def lineage(self):
            return Lineage(
                self.source, relation=Relation.TRANSFORM, use=MaterialUse.MOVE
            )

    base = Shape3DIR(BoxIR(20, 20, 6), name="Stock")
    scaled = Shape3DIR(ScaleIR(base, 2), name="Stock")
    complete = Shape3DIR(SplitIR(base, Plane.YZ))
    retained = Shape3DIR(SplitIR(base, Plane.YZ, Keep.POSITIVE))
    side = Shape3DIR(SplitSideIR(complete, Keep.NEGATIVE))
    cases = (
        (scaled, "Stock", "INVALID_SCALE"),
        (scaled.translated(3, 0, 0), "Stock", "INVALID_SCALE"),
        (scaled.rotated(0, 0, 30), "Stock", "INVALID_SCALE"),
        (Shape3DIR(OtherMove(scaled), name="Stock"), "Stock", "INVALID_SCALE"),
        (complete, None, "INVALID_SPLIT"),
        (retained, None, "INVALID_SPLIT"),
        (side, None, "INVALID_SPLIT"),
        (side.translated(3, 0, 0), None, "INVALID_SPLIT"),
    )
    for owner, name, code in cases:
        assert owner.name == name
        assert Shape3DIR(owner.geometry, name=name).geometry is owner.geometry
        with pytest.raises(ForgeError) as renamed:
            Shape3DIR(owner.geometry, name="Other")
        assert renamed.value.code == code
        for fields in (
            {"feature_name": "Feature"},
            {"operation_name": "Operation"},
            {"material": MaterialIR("PETG", 1.27)},
            {"appearance": "#AABBCC"},
            {"feature_suppressed": True},
            {"position": (1, 0, 0)},
        ):
            with pytest.raises(ForgeError) as extra:
                Shape3DIR(owner.geometry, name=name, **fields)
            assert extra.value.code == code
            assert extra.value.phase == "model_definition"


def test_group_offset_queries_each_walk_receiver_once(monkeypatch):
    """Given: A cut and chamfer separated by a non-feature Move.
    When: Encode and decode the two original operation snapshots.
    Then: Walk the exact receiver only once per query and retain both identities.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    tool = Shape3DIR(BoxIR(2, 2, 8))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    moved = Shape3DIR(Move3DIR(cut, (2, 0, 0)))
    bevel = Shape3DIR(EdgeModifierIR(moved, 0.5, Edges.HORIZONTAL, kind="chamfer"))
    original = ShapeOperationCollection.snapshots
    walks = []

    def counted(collection, *, include_creation=True):
        walks.append(collection.result)
        return original(collection, include_creation=include_creation)

    monkeypatch.setattr(ShapeOperationCollection, "snapshots", counted)
    refs = bevel.operations.offsets((bevel, cut), eligible=is_pattern_source)
    assert refs == (2, 0)
    assert len(walks) == 1 and walks[0] is bevel
    earlier, later = bevel.operations.resolve_refs(refs, eligible=is_pattern_source)
    assert earlier is cut and later is bevel
    assert len(walks) == 2 and walks[1] is bevel


def test_placement_and_occurrence_datum_use_one_restriction_walk(monkeypatch):
    """Given: Restricted final results, their valid transforms and a free body.
    When: Request absolute placement and a cardinal occurrence datum.
    Then: Preserve the diagnostics and resolve each restriction only once.
    """
    base = Shape3DIR(BoxIR(20, 20, 6))
    scaled = Shape3DIR(ScaleIR(base, 2))
    complete = Shape3DIR(SplitIR(base, Plane.YZ))
    retained = Shape3DIR(SplitIR(base, Plane.YZ, Keep.POSITIVE))
    side = Shape3DIR(SplitSideIR(complete, Keep.NEGATIVE))
    other = Shape3DIR(SplitSideIR(complete, Keep.POSITIVE))
    cases = (
        (scaled, (), "INVALID_SCALE"),
        (scaled.translated(3, 0, 0), (), "INVALID_SCALE"),
        (scaled.rotated(0, 0, 30), (), "INVALID_SCALE"),
        (complete, (), "INVALID_SPLIT"),
        (retained, (), "INVALID_SPLIT"),
        (retained.translated(3, 0, 0), (), "INVALID_SPLIT"),
        (side, (other,), "INVALID_SPLIT"),
        (side.translated(3, 0, 0), (other,), "INVALID_SPLIT"),
    )
    owned = [
        (shape, ComponentIR("Part", (shape, *siblings)), code)
        for shape, siblings, code in cases
    ]
    ordinary = ComponentIR("Ordinary", (base,))
    assert base.positioned(7, 8, 9).position == (7, 8, 9)
    assert OccurrenceDatum((ordinary,), base, Anchor.TOP).shape is base

    original = ShapeOperationCollection.restricted_origin
    walks = []

    def counted(collection):
        walks.append(collection.result)
        return original(collection)

    monkeypatch.setattr(ShapeOperationCollection, "restricted_origin", counted)
    for shape, component, code in owned:
        walks.clear()
        with pytest.raises(ForgeError) as placement:
            shape.positioned(7, 8, 9)
        assert placement.value.code == code
        assert placement.value.phase == "model_definition"
        assert len(walks) == 1 and walks[0] is shape

        walks.clear()
        with pytest.raises(ForgeError) as datum:
            OccurrenceDatum((component,), shape, Anchor.TOP)
        assert datum.value.code == "INVALID_OCCURRENCE_DATUM"
        assert datum.value.phase == "model_definition"
        assert len(walks) == 1 and walks[0] is shape

        if code == "INVALID_SPLIT":
            for query in (shape.center_position, shape.orientation_frame):
                with pytest.raises(ForgeError) as frame:
                    query()
                assert frame.value.code == code
