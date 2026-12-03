"""Ordinary enum members remain Python values at every authoring boundary."""

from enum import Enum, IntEnum
from pathlib import Path

import pytest

from forge.forge import Forge
from forge.frontend.parameters import bind_parameter
from forge.ir.shape import EdgeModifierIR

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "component_enum.py"
_SOURCE = FIXTURE.read_text(encoding="utf-8").split("\nmodel = ")[0]


@pytest.mark.parametrize(
    ("call", "modifier"),
    [
        ("CornerBracket()", "fillet"),
        ("CornerBracket(CornerType.CHAMFER)", "chamfer"),
        ("CornerBracket(inner_corner_type=CornerType.SHARP)", None),
    ],
)
def test_enum_selects_only_reachable_feature(call, modifier):
    model = Forge().load_model(f"{_SOURCE}\nmodel = {call}\n")
    (component,) = model.objects
    (body,) = component.objects
    if modifier is None:
        assert not isinstance(body.geometry, EdgeModifierIR)
        assert not model.parameters
    else:
        assert isinstance(body.geometry, EdgeModifierIR)
        assert body.geometry.operation == modifier
        assert {p.name: p.evaluate() for p in model.parameters} == {
            "inner_corner_size_mm": 4
        }


@pytest.mark.parametrize("base", [Enum, IntEnum])
def test_numeric_enum_is_never_an_automatic_parameter(base):
    choice = base("Choice", {"FIRST": 1, "SECOND": 2}).FIRST
    for name in ("choice", "choice_mm", "CHOICE_MM"):
        assert bind_parameter(name, choice) is choice


@pytest.mark.parametrize("base", ["Enum", "IntEnum"])
def test_numeric_members_in_inherited_fields_and_nested_calls(base):
    model = Forge().load_model(
        f"""
from enum import {base}
from forge import Box, component

class Choice({base}):
    FIRST = 1
    SECOND = 2

choice = Choice.SECOND
CHOICE_MM = Choice.FIRST
assert choice is Choice.SECOND
assert CHOICE_MM is Choice.FIRST

class Base:
    choice = Choice.FIRST
    enabled = True
    label = "fixed"

@component
class Child(Base):
    def build(self):
        assert self.enabled is True
        assert self.label == "fixed"
        match self.choice:
            case Choice.FIRST:
                return Box(10, 10, 10)
            case Choice.SECOND:
                assert self.choice is Choice.SECOND
                return Box(20, 10, 10)
            case _:
                raise AssertionError("Unexpected enum")

@component
class Parent:
    choice = Choice.FIRST
    def build(self):
        Child(self.choice)
        Child(choice=Choice.FIRST).at(x=50)

model = Parent(choice)
assert Base.choice is Choice.FIRST
assert Child.__wrapped__.choice is Choice.FIRST
assert Parent.__wrapped__.choice is Choice.FIRST
"""
    )
    assert not model.parameters
    (parent,) = model.objects
    first, second = parent.objects
    assert first.objects[0].geometry.length == 20
    assert second.objects[0].geometry.length == 10


def test_explicit_constructor_preserves_enum_identity():
    model = Forge().load_model(
        """
from enum import IntEnum
from forge import Box, component

class Choice(IntEnum):
    FIRST = 1
    SECOND = 2

@component
class Plate:
    def __init__(self, choice=Choice.FIRST, width_mm=60):
        assert choice is Choice.SECOND
        self.width = width_mm

    def build(self):
        return Box(self.width, 40, 10)

model = Plate(choice=Choice.SECOND, width_mm=80)
"""
    )
    assert {p.name: p.evaluate() for p in model.parameters} == {"width_mm": 80}
