"""Test scalar authoring, evaluation and public frontend ownership."""

import pytest

import cbpf
from cbpf import Box, ForgeError, Parameter, cadmath, num
from cbpf.frontend import parameters
from cbpf.frontend.parameters import expressions
from cbpf.frontend.parameters.compensation import Compensation, grow, shrink
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize(
    ("function", "values", "expected"),
    [
        (cadmath.min, (6, 2, 4), 2),
        (cadmath.max, (6, 2, 4), 6),
        (cadmath.sqrt, (9,), 3),
        (cadmath.abs, (-4,), 4),
        (cadmath.round, (3.4,), 3),
        (cadmath.floor, (3.8,), 3),
        (cadmath.atan, (1,), 45),
    ],
)
def test_literal_and_symbolic_math(function, values, expected):
    """Given: A numeric operation and its expected result.
    When: Evaluate the operation with literal and parameter inputs.
    Then: Both results agree and the parameter expression retains a function node.
    """
    assert function(*values) == pytest.approx(expected)
    parameter = Parameter("value", values[0])
    expression = function(parameter, *values[1:])
    assert num(expression) == pytest.approx(expected)
    assert expression.ir.to_dict()["type"] == "function"


def test_atan_role_is_angle():
    """Given: A dimensionless rise ratio used in a box rotation.
    When: Collect the parameters from the authored model.
    Then: The ratio remains dimensionless.
    """
    ratio = Parameter("rise_ratio", 1)
    model = ModelIR((Box(20, 10, 4).rotate(z=cadmath.atan(ratio)).to_ir(),))
    assert model.parameters[0].unit == ""


def test_sqrt_requires_unitless_input():
    """Given: A length parameter passed to the square root function.
    When: Construct a model using the expression as a box dimension.
    Then: Model validation rejects the dimensional square root input.
    """
    with pytest.raises(ForgeError):
        ModelIR((Box(cadmath.sqrt(Parameter("width_mm", 16)), 10, 4).to_ir(),))


@pytest.mark.parametrize(("value", "expected"), [(2.5, 3), (-2.5, -3), (2.49, 2)])
def test_round_matches_cad_tie_convention(value, expected):
    """Given: A positive tie, negative tie, or non-tie rounding input.
    When: Round the literal and the corresponding parameter expression.
    Then: Both results follow the expected CAD rounding convention.
    """
    assert cadmath.round(value) == expected
    assert num(cadmath.round(Parameter("value", value))) == expected


def test_public_scalar_exports_have_one_frontend_owner():
    """Given: The public modeling facade and its scalar authoring package.
    When: Access the exported CAD math and parameter objects.
    Then: The public names are the actual frontend objects, not wrappers.
    """
    assert cadmath is parameters.cadmath
    assert cadmath.__name__ == "cbpf.frontend.parameters.cadmath"
    assert Parameter is expressions.Parameter
    assert num is expressions.num
    assert cbpf.half is expressions.half
    assert cbpf.midpoint is expressions.midpoint
    assert cbpf.Compensation is Compensation
    assert cbpf.grow is grow
    assert cbpf.shrink is shrink
    assert set(cadmath.__all__) == {
        "min",
        "max",
        "sqrt",
        "abs",
        "round",
        "floor",
        "atan",
    }


def test_no_legacy_numeric_snapshot_alias():
    """Given: The public CBPF facade.
    When: Inspect its attributes and exported names.
    Then: The obsolete pv alias is absent from both.
    """
    assert not hasattr(cbpf, "pv")
    assert "pv" not in cbpf.__all__
