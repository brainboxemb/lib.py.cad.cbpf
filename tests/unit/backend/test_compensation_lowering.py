"""Neutral compensation expression lowering at the backend boundary."""

import pytest

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import BinaryIR, FunctionIR, LiteralIR


@pytest.mark.verifies("VER-COMPENSATION-LOWERING", id="TEST-COMPENSATION-LOWERING")
def test_bounded_compensation_native_expression():
    """Given: Neutral length expressions for a clamped and explicit correction.
    When: Translate them using the existing scalar translator.
    Then: Keep exact native parameter names, clamp operations and units.
    """
    nominal = ParameterIR("nominal_mm", LiteralIR(10), "mm")
    clearance = ParameterIR("clearance_mm", LiteralIR(0.1), "mm")
    relative = BinaryIR("*", nominal, LiteralIR(0.005))
    lower = FunctionIR("max", (relative, LiteralIR(0.15)))
    bounded = FunctionIR("min", (lower, LiteralIR(0.2)))
    grown = BinaryIR("+", nominal, BinaryIR("*", LiteralIR(2), bounded))
    shrunk = BinaryIR("-", nominal, BinaryIR("*", LiteralIR(1), clearance))
    assert native_scalar(grown) == (
        "(nominal_mm + (2 * min(max((nominal_mm * 0.005), 0.15 mm), 0.2 mm)))"
    )
    assert native_scalar(shrunk) == "(nominal_mm - (1 * clearance_mm))"
