"""Native expression lowering uses the same neutral dimensional context."""

from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import BinaryIR, FunctionIR, LiteralIR


def test_literal_divisor_translation_respects_output_role():
    """Given: A quotient with a known length and an untyped literal.
    When: Translate it as a length and as a native count expression.
    Then: Only the ratio receives a dimensioned denominator.
    """
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    quotient = BinaryIR("/", length, LiteralIR(100))
    assert native_scalar(quotient) == "(length_mm / 100)"
    assert native_scalar(FunctionIR("floor", (quotient,)), "") == (
        "floor((length_mm / 100 mm))"
    )


def test_literal_ratio_translation_with_known_length():
    """Given: A length multiplied by a bounded min/length quotient.
    When: Lower the resulting length.
    Then: The ratio's divisor receives the known length role.
    """
    length = ParameterIR("length_mm", LiteralIR(5), "mm")
    clipped = FunctionIR("min", (length, LiteralIR(10)))
    ratio = BinaryIR("/", clipped, LiteralIR(10))
    assert native_scalar(BinaryIR("*", length, ratio)) == (
        "(length_mm * (min(length_mm, 10 mm) / 10 mm))"
    )
