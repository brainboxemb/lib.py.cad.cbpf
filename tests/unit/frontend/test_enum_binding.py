"""Numeric enum members retain their Python identity during parameter binding."""

from enum import Enum, IntEnum

import pytest

from cbpf.frontend.parameters import bind_parameter


@pytest.mark.parametrize("base", [Enum, IntEnum])
def test_numeric_enum_is_never_an_automatic_parameter(base):
    """Given: A numeric Enum or IntEnum member.
    When: Bind it using ordinary, dimensioned and uppercase names.
    Then: Every binding retains the original member identity.
    """
    choice = base("Choice", {"FIRST": 1, "SECOND": 2}).FIRST
    for name in ("choice", "choice_mm", "CHOICE_MM"):
        assert bind_parameter(name, choice) is choice
