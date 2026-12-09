"""Direct parameter expressions, evaluation and declaration identity."""

import pytest

from cbpf.frontend.parameters import (
    Expression,
    Parameter,
    bind_parameter,
    half,
    midpoint,
    num,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.shared.diagnostics import ForgeError


def test_expression_preserves_named_dependencies():
    """Given: Width 60 mm, wall 3 mm and a derived inner dimension.
    When: Evaluate the expressions and inspect the neutral dependency.
    Then: The inner value is 54 mm and the named expression retains its operands.
    """
    width = Parameter("width_mm", 60)
    wall = Parameter("wall_mm", 3)
    inner = Parameter("inner_mm", width - 2 * wall)
    assert num(inner) == 54
    assert isinstance(inner.ir, ParameterIR)
    assert inner.ir.unit == "mm"
    expression = inner.ir.expression.to_dict()
    assert expression["operator"] == "-"
    assert expression["left"] == width.ir.to_dict()
    assert num(half(inner)) == 27
    assert num(midpoint(width, inner)) == 57
    assert num(100 - inner) == 46
    assert num(-wall) == -3


def test_explicit_control_flow_and_units():
    """Given: A unitless count with value five.
    When: Try implicit Boolean and equality evaluation and division by zero.
    Then: Reject the invalid operations and preserve the original count.
    """
    count = Parameter("hole_count", 5)
    assert isinstance(count.ir, ParameterIR)
    assert count.ir.unit == ""
    with pytest.raises(ForgeError, match="Use num"):
        bool(count)
    with pytest.raises(ForgeError, match="Use num"):
        count == 5
    with pytest.raises(ForgeError, match="Division by zero"):
        num(count / 0)
    assert num(count) == 5


def test_explicit_parameter_not_rewrapped():
    """Given: An explicit parameter and an expression derived from it.
    When: Bind them to automatic declaration names.
    Then: Return the original objects without adding another parameter.
    """
    value = Parameter("width_mm", 60)
    assert bind_parameter("width_mm", value) is value
    assert bind_parameter("alias_mm", value) is value
    derived = value / 2
    assert bind_parameter("derived_mm", derived) is derived


def test_num_returns_plain_numbers_without_mutating_expression():
    """Given: A 6 cm parameter and arithmetic expressions.
    When: Evaluate with num.
    Then: Return canonical plain numbers without changing expression identity.
    """
    width = Parameter("width_cm", 6)
    assert type(num(width)) is int
    assert num(width) == 60
    assert type(num(width / 7)) is float
    assert num(2.5) == 2.5
    assert isinstance(width / 2, Expression)
    assert num(width / 2) == 30


def test_shared_root_value_binding_preserves_visibility_and_identity():
    """Given: Existing, derived, numeric, private and fixed root inputs.
    When: Apply the shared publication rule.
    Then: Publish only eligible parameters and preserve their identities.
    """
    from cbpf.frontend.parameters import Parameter, bind_root_value

    declarations = []
    existing = Parameter("width_mm", 10)
    derived = existing * 2
    assert bind_root_value("width_mm", existing, declarations.append) is existing
    assert bind_root_value("derived_mm", derived, declarations.append) is derived
    created = bind_root_value("height_mm", 5, declarations.append)
    assert isinstance(created, Parameter)
    assert declarations == [existing, created]
    assert bind_root_value("_private_mm", 10, declarations.append) == 10
    assert bind_root_value("FIXED_MM", 10, declarations.append) == 10
    assert bind_root_value("ordinary_mm", 10, None) == 10
    assert len(declarations) == 2
