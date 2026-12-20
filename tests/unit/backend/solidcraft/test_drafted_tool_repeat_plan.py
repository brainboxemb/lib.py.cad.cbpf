"""Exact consuming Draft tool feature spans, with bounded eligibility."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.commands.mirror import FeatureMirrorCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, DraftIR, Shape3DIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, FeatureMirrorIR, Move3DIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces, Plane


def _applied(operation):
    stock = Shape3DIR(BoxIR(44, 60, 12), position=(0, 0, 6), name="Stock")
    blank = Shape3DIR(
        BoxIR(20, 8, 6), position=(12, -15, 7 if operation == "cut" else 14)
    )
    tool = Shape3DIR(
        DraftIR(
            blank,
            3,
            (Faces.FRONT, Faces.BACK),
            ConstructionPlaneIR(Plane.YZ, moves=((2, 0, 0),)),
            (1, 0, 0),
        )
    )
    return Shape3DIR(BooleanIR(stock, tool, operation))


@pytest.mark.verifies("VER-DRAFT-REPEAT-PLAN", id="TEST-DRAFT-REPEAT-PLAN")
@pytest.mark.parametrize("operation", ["join", "cut"])
def test_drafted_repeat_uses_exact_consuming_feature(operation):
    """Given: A direct Draft tool consumed by one Boolean operation.
    When: Repeat the join or cut, and mirror the cut row in either source order.
    Then: Bind only the exact consuming Combine and repeat on the receiver.
    """
    applied = _applied(operation)
    selector = {"operation_refs": (0,)}
    row = Shape3DIR(
        BodyPatternIR(applied, "linear", (3,), (15,), (0, 1, 0), **selector)
    )
    root = row
    if operation == "cut":
        root = Shape3DIR(FeatureMirrorIR(row, Plane.YZ, (1, 0)))
        reverse = Shape3DIR(FeatureMirrorIR(row, Plane.YZ, (0, 1)))
        assert ShapeTranslator().translate_shape(
            root
        ) == ShapeTranslator().translate_shape(reverse)
    plan = ShapeTranslator().translate_shape(root)
    (draft_index,) = [
        i for i, step in enumerate(plan) if isinstance(step.command, DraftCommand)
    ]
    (combine_index,) = [
        i for i, step in enumerate(plan) if isinstance(step.command, CombineCommand)
    ]
    (repeat_index,) = [
        i for i, step in enumerate(plan) if isinstance(step.command, PatternCommand)
    ]
    combine = plan[combine_index]
    assert combine.command.operation == operation
    assert combine.tool == draft_index and combine.target == 0
    assert combine.pattern_source
    repeated = plan[repeat_index]
    assert repeated.target == combine_index
    assert repeated.command.feature_sources == (combine_index,)
    if operation == "cut":
        assert isinstance(plan[-1].command, FeatureMirrorCommand)
        assert plan[-1].target == repeat_index
        assert plan[-1].command.feature_sources == (combine_index, repeat_index)


@pytest.mark.verifies("VER-DRAFT-REPEAT-SCOPE", id="TEST-DRAFT-REPEAT-SCOPE")
@pytest.mark.parametrize(
    "fault", ["earlier", "rectangular", "center", "reverse", "omit"]
)
def test_drafted_join_rejects_unqualified_repeat(fault):
    """Given: A detached drafted join outside the immediate default linear row.
    When: Plan the unsupported applied repetition.
    Then: Refuse before executing rather than silently copy geometry.
    """
    joined = _applied("join")
    intent = BodyPatternIR(
        joined, "linear", (3,), (15,), (0, 1, 0), operation_refs=(0,)
    )
    if fault == "earlier":
        intent = replace(
            intent, source=Shape3DIR(Move3DIR(joined, (0, 1, 0))), operation_refs=(1,)
        )
    elif fault == "rectangular":
        intent = replace(
            intent,
            kind="rectangular",
            counts=(3, 2),
            spacing=(15, 15),
            direction2=(1, 0, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    elif fault == "center":
        intent = replace(intent, alignment=("center",))
    elif fault == "reverse":
        intent = replace(intent, reversed=(True,))
    else:
        intent = replace(intent, suppress=(2,))
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(Shape3DIR(intent))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


@pytest.mark.verifies("VER-DRAFT-REPEAT-SCOPE", id="TEST-DRAFT-MIRROR-SCOPE")
@pytest.mark.parametrize(
    "fault", ["cut-only", "other-plane", "nondefault", "other-repeat"]
)
def test_drafted_cut_mirror_requires_exact_own_row(fault):
    """Given: A direct drafted cut and a nonmatching mirror selection.
    When: Plan a separate-tool mirror outside the specific cut-row contract.
    Then: Reject that source rather than widen the general Combine permission.
    """
    cut = _applied("cut")
    row = BodyPatternIR(cut, "linear", (3,), (15,), (0, 1, 0), operation_refs=(0,))
    if fault == "cut-only":
        mirror = FeatureMirrorIR(cut, Plane.YZ, (0,))
    elif fault == "other-plane":
        mirror = FeatureMirrorIR(Shape3DIR(row), Plane.XZ, (1, 0))
    elif fault == "nondefault":
        mirror = FeatureMirrorIR(
            Shape3DIR(replace(row, alignment=("center",))), Plane.YZ, (1, 0)
        )
    else:
        other = Shape3DIR(BooleanIR(cut, Shape3DIR(BoxIR(2, 2, 2)), "cut"))
        unrelated = Shape3DIR(replace(row, source=other))
        mirror = FeatureMirrorIR(unrelated, Plane.YZ, (2, 0))
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(Shape3DIR(mirror))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
