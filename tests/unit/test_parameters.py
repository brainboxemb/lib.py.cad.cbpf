import ast

import cbpf as forge
from cbpf.compilation.parser import parameter_candidates
from cbpf.compilation.preprocessor import BINDING_NAME, preprocess_model
from cbpf.frontend.parameters import (
    Expression,
    Parameter,
    bind_parameter,
    half,
    num,
)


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


def test_no_legacy_numeric_snapshot_alias():
    assert not hasattr(forge, "pv")
    assert "pv" not in forge.__all__
