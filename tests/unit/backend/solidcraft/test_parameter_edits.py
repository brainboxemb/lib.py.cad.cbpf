"""Translate neutral parameter-edit batches into SolidCraft commands."""

import pytest

from cbpf.backend.solidcraft.translators.parameters import translate_parameter_edit
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.scalar import BinaryIR, LiteralIR


@pytest.mark.verifies("VER-PARAM-SET-IR", id="TEST-PARAM-SET-IR")
def test_parameter_edits_keep_units_and_batch_expressions():
    """Translate a dependent edit and its driver as one batch.

    Given: Two inputs, including a noncanonical display unit.
    When: Set one from the other and change the driver in the same batch.
    Then: Resolve the final values atomically and retain both expressions in
          the parameters.change command.
    """
    length = ParameterIR("length_cm", LiteralIR(25), "cm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    edit = ParameterEditIR(
        (
            ("length_cm", BinaryIR("*", width, LiteralIR(2))),
            ("width_mm", LiteralIR(30)),
        )
    )
    model = ModelIR((Shape3DIR(BoxIR(length, width, 4)),), parameter_edits=(edit,))
    assert [p.evaluate() for p in model.parameters] == [250, 27]
    assert model.parameter_edit_values == ((("length_cm", 60), ("width_mm", 30)),)
    assert translate_parameter_edit(edit, model.parameters).to_dict() == {
        "command": "parameters.change",
        "params": {"changes": {"length_cm": "(width_mm * 2)", "width_mm": "30 mm"}},
    }


@pytest.mark.verifies("VER-PARAM-SET-IR", id="TEST-PARAM-SET-UNIT")
def test_numeric_edit_uses_declared_display_unit():
    """Keep the declared unit of a literal edit.

    Given: An existing centimeter input.
    When: Set a literal value of five.
    Then: The command contains 5 cm and the canonical value is 50 mm."""
    length = ParameterIR("length_cm", LiteralIR(25), "cm")
    edit = ParameterEditIR((("length_cm", LiteralIR(5)),))
    model = ModelIR((Shape3DIR(BoxIR(length, 27, 4)),), parameter_edits=(edit,))
    assert model.parameter_edit_values == ((("length_cm", 50),),)
    assert translate_parameter_edit(edit, model.parameters).to_dict() == {
        "command": "parameters.change",
        "params": {"changes": {"length_cm": "5 cm"}},
    }
