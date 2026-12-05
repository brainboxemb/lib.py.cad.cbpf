"""Unqualified feature references cannot degrade to whole-body native copies."""

import pytest

from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.primitives3d import BoxIR, CylinderIR
from forge.ir.primitives3d.plastic import BossIR, PlasticIR
from forge.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR, ShapeIR
from forge.shared.diagnostics import ForgeError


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
