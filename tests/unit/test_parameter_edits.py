"""Neutral edit validation and native command lowering."""

import pytest

from cbpf.backend.solidcraft.translators.parameters import translate_parameter_edit
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.scalar import BinaryIR, LiteralIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-PARAM-SET-IR", id="TEST-PARAM-SET-IR")
def test_parameter_edits_keep_units_and_batch_expressions():
    """Given: Two inputs, including a noncanonical display unit.
    When: Set one from the other and change the driver in the same batch.
    Then: Validate final values atomically and lower native expressions.
    """
    length = ParameterIR("length_cm", LiteralIR(25), "cm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    edit = ParameterEditIR(
        (
            ("length_cm", BinaryIR("*", width, LiteralIR(2))),
            ("width_mm", LiteralIR(30)),
        )
    )
    model = ModelIR(
        (ShapeIR(BoxIR(length, width, 4)),), parameter_edits=(edit,)
    )
    assert [p.evaluate() for p in model.parameters] == [250, 27]
    assert model.parameter_edit_values == ((("length_cm", 60), ("width_mm", 30)),)
    assert translate_parameter_edit(edit, model.parameters).to_dict() == {
        "command": "parameters.change",
        "params": {"changes": {"length_cm": "(width_mm * 2)", "width_mm": "30 mm"}},
    }


@pytest.mark.verifies("VER-PARAM-SET-IR", id="TEST-PARAM-SET-UNIT")
def test_numeric_edit_uses_declared_display_unit():
    """Given: An existing centimeter input.
    When: Set a literal value of five.
    Then: Native receives 5 cm, with an expected canonical 50 mm."""
    length = ParameterIR("length_cm", LiteralIR(25), "cm")
    edit = ParameterEditIR((("length_cm", LiteralIR(5)),))
    model = ModelIR((ShapeIR(BoxIR(length, 27, 4)),), parameter_edits=(edit,))
    assert model.parameter_edit_values == ((("length_cm", 50),),)
    assert translate_parameter_edit(edit, model.parameters).to_dict() == {
        "command": "parameters.change",
        "params": {"changes": {"length_cm": "5 cm"}},
    }


@pytest.mark.verifies("VER-PARAM-SET-INVALID", id="TEST-PARAM-SET-CYCLE")
def test_cyclic_batch_rejected_before_backend():
    """Given: Two independent parameters.
    When: A batch makes each depend on the other.
    Then: Reject the final expression graph, not its intermediate values."""
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    width = ParameterIR("width_mm", LiteralIR(27), "mm")
    edit = ParameterEditIR((("length_mm", width), ("width_mm", length)))
    with pytest.raises(ForgeError, match="Cyclic parameter edit"):
        ModelIR((ShapeIR(BoxIR(length, width, 4)),), parameter_edits=(edit,))
