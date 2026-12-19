"""Unqualified feature references cannot degrade to whole-body native copies."""

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.primitives3d.plastic import BossIR, PlasticIR
from cbpf.ir.shape import (
    BodyMoveIR,
    BodyPatternIR,
    BooleanIR,
    EdgeModifierIR,
    Shape3DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-SCOPE", id="TEST-SOLPAT-ADDITIVE-SCOPE")
@pytest.mark.parametrize("kind", ["box", "linear-cylinder", "earlier-cylinder", "boss"])
def test_new_selector_fails_closed_before_native_lowering(kind):
    """Given: A valid neutral source outside the new native capability.
    When: Plan the applied feature pattern on its exact receiver.
    Then: Report an explicit backend error instead of a whole-body pattern.
    """
    base = Shape3DIR(BoxIR(30, 20, 6))
    if kind == "boss":
        applied = Shape3DIR(PlasticIR(base, BossIR(3, 5), (0, 0, 3)))
    else:
        primitive = BoxIR(3, 3, 8) if kind == "box" else CylinderIR(3, 5)
        tool = Shape3DIR(primitive, position=(-5, -5, 3))
        applied = Shape3DIR(BooleanIR(base, tool, "join"))

    if kind == "linear-cylinder":
        geometry = BodyPatternIR(
            applied, "linear", (2,), (15,), (1, 0, 0), operation_refs=(0,)
        )
    else:
        receiver = (
            Shape3DIR(BodyMoveIR(applied, (1, 0, 0)))
            if kind == "earlier-cylinder"
            else applied
        )
        geometry = BodyPatternIR(
            receiver,
            "rectangular",
            (2, 2),
            (15, 10),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(1,) if kind == "earlier-cylinder" else (0,),
        )
    pattern = Shape3DIR(geometry)
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(pattern)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


@pytest.mark.verifies("VER-SOLPAT-MODIFIER-SCOPE", id="TEST-SOLPAT-MODIFIER-SCOPE")
@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_modifier_source_is_identified_but_not_realized(kind):
    """Given: An exact edge modifier result selected by a neutral pattern.
    When: Plan the earlier modifier after an intervening body move.
    Then: Reject unsupported realization before executing a CAD command.
    """
    base = Shape3DIR(BoxIR(30, 20, 6))
    applied = Shape3DIR(EdgeModifierIR(base, 1, Edges.VERTICAL, kind=kind))
    receiver = Shape3DIR(BodyMoveIR(applied, (1, 0, 0)))
    geometry = BodyPatternIR(
        receiver,
        "linear",
        (2,),
        (15,),
        (1, 0, 0),
        operation_refs=(1,),
    )
    assert geometry.feature_source() is applied
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(Shape3DIR(geometry))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


@pytest.mark.verifies("VER-SOLPAT-GROUP-SCOPE", id="TEST-SOLPAT-GROUP-ADDITIVE-SCOPE")
@pytest.mark.parametrize("kind", ["box", "linear-cylinder", "earlier-cylinder"])
def test_group_cannot_bypass_additive_scope(kind):
    """Given: A group containing a join outside the supported additive scope.
    When: Plan the group together with a separate cut.
    Then: Reject before executing a SolidCraft command.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    cutter = Shape3DIR(CylinderIR(2, 20), position=(-15, 0, 0))
    cut = Shape3DIR(BooleanIR(base, cutter, "cut"))
    tool = Shape3DIR(
        BoxIR(3, 3, 8) if kind == "box" else CylinderIR(3, 5),
        position=(0, 0, 5),
    )
    joined = Shape3DIR(BooleanIR(cut, tool, "join"))
    receiver = joined
    refs = (1, 0)
    if kind == "earlier-cylinder":
        receiver = Shape3DIR(EdgeModifierIR(joined, 0.5, Edges.VERTICAL))
        refs = (2, 1)
    if kind == "linear-cylinder":
        pattern = BodyPatternIR(
            receiver, "linear", (2,), (15,), (1, 0, 0), operation_refs=refs
        )
    else:
        pattern = BodyPatternIR(
            receiver,
            "rectangular",
            (2, 2),
            (15, 10),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=refs,
        )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(Shape3DIR(pattern))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


@pytest.mark.verifies("VER-SOLPAT-GROUP-SCOPE", id="TEST-SOLPAT-GROUP-COMPOSED-SCOPE")
def test_group_rejects_unsupported_composite_tool():
    """Given: A composite cutter outside the supported primitive union.
    When: Plan both applied operations as one rectangular group.
    Then: Reject the unsupported tool without substituting a body copy.
    """
    base = Shape3DIR(BoxIR(60, 40, 8))
    first = Shape3DIR(CylinderIR(2, 20), position=(-15, 0, 0))
    second = Shape3DIR(BoxIR(3, 3, 5), position=(-15, 0, 3))
    tool = Shape3DIR(BooleanIR(first, second, "join"))
    cut = Shape3DIR(BooleanIR(base, tool, "cut"))
    receiver = Shape3DIR(EdgeModifierIR(cut, 0.5, Edges.VERTICAL))
    pattern = BodyPatternIR(
        receiver,
        "rectangular",
        (2, 2),
        (15, 10),
        (1, 0, 0),
        direction2=(0, 1, 0),
        alignment=("start", "start"),
        reversed=(False, False),
        operation_refs=(1, 0),
    )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(Shape3DIR(pattern))
    assert caught.value.code == "INVALID_BODY_COPY"
    assert "Patterned composite cuts" in str(caught.value)
    assert caught.value.phase == "backend_translation"
