import pytest

import cbpf
from cbpf import Box, ForgeError, Parameter, cadmath, num
from cbpf.backend.solidcraft.translators.parameters import native_scalar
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
    assert function(*values) == pytest.approx(expected)
    parameter = Parameter("value", values[0])
    expression = function(parameter, *values[1:])
    assert num(expression) == pytest.approx(expected)
    assert expression.ir.to_dict()["type"] == "function"


def test_function_roles_and_native_expressions():
    width = Parameter("width_mm", 60)
    factor = Parameter("scale_ratio", 4)
    shape = Box(cadmath.min(width, 50), 20, width / cadmath.sqrt(factor))
    model = ModelIR((shape.to_ir(),))
    assert [p.unit for p in model.parameters] == ["mm", ""]
    expr = cadmath.min(width, 50)
    assert native_scalar(expr.ir) == "min(width_mm, 50 mm)"


def test_atan_role_is_angle():
    ratio = Parameter("rise_ratio", 1)
    model = ModelIR((Box(20, 10, 4).rotate(z=cadmath.atan(ratio)).to_ir(),))
    assert model.parameters[0].unit == ""


def test_sqrt_requires_unitless_input():
    with pytest.raises(ForgeError):
        ModelIR((Box(cadmath.sqrt(Parameter("width_mm", 16)), 10, 4).to_ir(),))


@pytest.mark.parametrize(("value", "expected"), [(2.5, 3), (-2.5, -3), (2.49, 2)])
def test_round_matches_cad_tie_convention(value, expected):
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
