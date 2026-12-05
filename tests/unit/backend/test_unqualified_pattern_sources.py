"""Unqualified feature references cannot degrade to whole-body native copies."""

import pytest

from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.ir.primitives3d import BoxIR
from forge.ir.shape import BodyPatternIR, BooleanIR, ShapeIR
from forge.shared.diagnostics import ForgeError


def test_new_selector_fails_closed_before_native_lowering():
    """Given: A neutral applied join selected by a receiver-spine offset.
    When: Plan the pattern before native realization support is implemented.
    Then: Report an explicit backend error instead of a whole-body pattern.
    """
    base = ShapeIR(BoxIR(30, 20, 6))
    tool = ShapeIR(BoxIR(3, 3, 8))
    applied = ShapeIR(BooleanIR(base, tool, "join"))
    pattern = ShapeIR(
        BodyPatternIR(applied, "linear", (2,), (15,), (1, 0, 0), operation_ref=0)
    )

    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate_shape(pattern)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
