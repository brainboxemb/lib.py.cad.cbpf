"""Unqualified feature references cannot degrade to whole-body native copies."""

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.primitives3d import BoxIR, CylinderIR
from cbpf.ir.primitives3d.plastic import BossIR, PlasticIR
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR, EdgeModifierIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-SCOPE", id="TEST-SOLPAT-ADDITIVE-SCOPE")
@pytest.mark.parametrize("kind", ["box", "linear-cylinder", "earlier-cylinder", "boss"])
def test_new_selector_fails_closed_before_native_lowering(kind):
    """Given: A valid neutral source outside the new native capability.
    When: Plan the applied feature pattern on its exact receiver.
    Then: Report an explicit backend error instead of a whole-body pattern.
    """
    base = ShapeIR(BoxIR(30, 20, 6))
    if kind == "boss":
        applied = ShapeIR(PlasticIR(base, BossIR(3, 5), (0, 0, 3)))
    else:
        primitive = BoxIR(3, 3, 8) if kind == "box" else CylinderIR(3, 5)
        tool = ShapeIR(primitive, position=(-5, -5, 3))
        applied = ShapeIR(BooleanIR(base, tool, "join"))

    if kind == "linear-cylinder":
        geometry = BodyPatternIR(
            applied, "linear", (2,), (15,), (1, 0, 0), operation_ref=0
        )
    else:
        receiver = (
            ShapeIR(BodyMoveIR(applied, (1, 0, 0)))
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
            operation_ref=1 if kind == "earlier-cylinder" else 0,
        )
    pattern = ShapeIR(geometry)
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(pattern)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"


@pytest.mark.verifies("VER-SOLPAT-MODIFIER-SCOPE", id="TEST-SOLPAT-MODIFIER-SCOPE")
@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_modifier_source_is_identified_but_not_realized(kind):
    """Given: An exact edge modifier result selected by a neutral pattern.
    When: Plan the rectangular feature pattern in the SolidCraft adapter.
    Then: Reject unsupported realization before executing a CAD command.
    """
    base = ShapeIR(BoxIR(30, 20, 6))
    applied = ShapeIR(EdgeModifierIR(base, 1, Edges.VERTICAL, kind=kind))
    geometry = BodyPatternIR(
        applied,
        "rectangular",
        (2, 2),
        (15, 10),
        (1, 0, 0),
        direction2=(0, 1, 0),
        alignment=("start", "start"),
        reversed=(False, False),
        operation_ref=0,
    )
    assert geometry.feature_source() is applied
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(ShapeIR(geometry))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
