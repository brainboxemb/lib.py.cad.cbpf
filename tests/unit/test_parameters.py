import ast

import pytest

import cbpf as forge
from cbpf.frontend.parameters import (
    Expression,
    Parameter,
    bind_parameter,
    half,
    midpoint,
    num,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.model_parser import parameter_candidates
from cbpf.model_preprocessor import BINDING_NAME, preprocess_model
from cbpf.shared.diagnostics import ForgeError


def test_expression_preserves_named_dependencies():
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


def test_preprocessor_keeps_ordinary_python_scopes():
    source = """
width_mm = 60
wall_mm: float = 3
inner_mm = width_mm - 2 * wall_mm
CLEARANCE = 2
_count = 5
_offset = half(width_mm)
enabled = True
items = [1, 2]
def helper(d):
    local = 10
    return d + local
for i in range(2):
    counter = i
result = helper(inner_mm)
"""
    tree = ast.parse(source, filename="model.py")
    assert len(parameter_candidates(tree)) == 6
    context = {BINDING_NAME: bind_parameter, "half": half}
    exec(compile(preprocess_model(tree), "model.py", "exec"), context)
    assert isinstance(context["inner_mm"], Expression)
    assert not isinstance(context["inner_mm"], Parameter)
    assert not isinstance(context["result"], Parameter)
    assert num(context["inner_mm"]) == 54
    assert num(context["result"]) == 64
    assert type(context["CLEARANCE"]) is int
    assert type(context["_count"]) is int
    assert isinstance(context["_offset"], Expression)
    assert context["enabled"] is True
    assert context["items"] == [1, 2]
    assert type(context["counter"]) is int
    assert type(context["i"]) is int


def test_explicit_parameter_not_rewrapped():
    value = Parameter("width_mm", 60)
    assert bind_parameter("width_mm", value) is value
    assert bind_parameter("alias_mm", value) is value
    derived = value / 2
    assert bind_parameter("derived_mm", derived) is derived


def test_preprocessor_evaluates_rhs_once():
    calls = []

    def next_value():
        calls.append(1)
        return 12

    context = {BINDING_NAME: bind_parameter, "next_value": next_value}
    tree = preprocess_model(ast.parse("width_mm = next_value()"))
    exec(compile(tree, "model.py", "exec"), context)
    assert calls == [1]
    assert num(context["width_mm"]) == 12


def test_num_returns_plain_numbers_without_mutating_expression():
    width = Parameter("width_cm", 6)
    assert type(num(width)) is int
    assert num(width) == 60
    assert type(num(width / 7)) is float
    assert num(2.5) == 2.5
    assert isinstance(width / 2, Expression)
    assert num(width / 2) == 30


def test_no_legacy_numeric_snapshot_alias():
    assert not hasattr(forge, "pv")
    assert "pv" not in forge.__all__
