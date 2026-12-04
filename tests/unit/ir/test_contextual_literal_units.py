"""Neutral scalar unit resolution for ordinary numeric literals."""

import pytest

from forge.ir.parameter import DimensionedLiteralIR, ParameterIR
from forge.ir.parameter_units import operand_units, resolve_parameters
from forge.ir.scalar import BinaryIR, FunctionIR, LiteralIR
from forge.shared.diagnostics import ForgeError


def test_plain_divisor_uses_required_result_role():
    """Given: A known length and a plain numeric divisor.
    When: Resolve the quotient in length and count contexts.
    Then: Scaling keeps the divisor unitless; a ratio uses millimeters.
    """
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    quotient = BinaryIR("/", length, LiteralIR(100))
    assert operand_units(quotient, "mm") == ("mm", "")
    assert operand_units(quotient, "") == ("mm", "mm")


@pytest.mark.parametrize("role", ["mm", "deg"])
def test_plain_numerator_can_match_known_dimension(role):
    """Given: A plain number divided by an explicitly dimensioned operand.
    When: Resolve a unitless quotient.
    Then: Both operands have the known canonical role.
    """
    quantity = ParameterIR("quantity", LiteralIR(10), role)
    quotient = BinaryIR("/", LiteralIR(100), quantity)
    assert operand_units(quotient, "") == (role, role)


def test_ratio_can_scale_a_known_length():
    """Given: A min expression divided by a plain fixed length.
    When: Multiply that quotient by an explicit length.
    Then: Only the quotient supplies the dimensionless factor.
    """
    length = ParameterIR("length_mm", LiteralIR(5), "mm")
    clipped = FunctionIR("min", (length, LiteralIR(10)))
    ratio = BinaryIR("/", clipped, LiteralIR(10))
    product = BinaryIR("*", length, ratio)
    assert operand_units(product, "mm") == ("mm", "")
    assert operand_units(ratio, "") == ("mm", "mm")
    assert [item.name for item in resolve_parameters(product)] == ["length_mm"]


def test_two_ambiguous_quotients_are_not_guessed():
    """Given: Two literal-divisor quotients with known length numerators.
    When: Their product is required to be a length.
    Then: No arbitrary choice of dimensionless factor is made.
    """
    length = ParameterIR("length_mm", LiteralIR(5), "mm")
    ratio = BinaryIR("/", length, LiteralIR(10))
    with pytest.raises(ForgeError, match="Multiplication needs"):
        operand_units(BinaryIR("*", ratio, ratio), "mm")


@pytest.mark.parametrize("unit", ["deg", ""])
def test_explicit_incompatible_divisor_is_not_reinterpreted(unit):
    """Given: A length and a divisor with an explicitly incompatible unit.
    When: Use the quotient as a dimensionless count.
    Then: The dimensional conflict is still rejected.
    """
    length = ParameterIR("length_mm", LiteralIR(250), "mm")
    divisor = DimensionedLiteralIR(10, unit)
    quotient = BinaryIR("/", length, divisor)
    count = FunctionIR("floor", (quotient,))
    product = BinaryIR("*", count, LiteralIR(10))
    with pytest.raises(ForgeError, match="requires"):
        resolve_parameters(product)
