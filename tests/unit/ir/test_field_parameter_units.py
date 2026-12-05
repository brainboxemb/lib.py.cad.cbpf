"""Field-owned scalar roles are independent of concrete geometry types."""

from dataclasses import dataclass, field

import pytest

from forge.ir.parameter import ParameterIR
from forge.ir.parameter_units import resolve_parameters
from forge.ir.scalar import LiteralIR, ScalarIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class _ScalarHolder:
    value: ScalarIR


@dataclass(frozen=True)
class _NewGeometry:
    length: _ScalarHolder
    sweep: _ScalarHolder = field(metadata={"unit_role": "deg"})
    count: _ScalarHolder = field(metadata={"unit_role": ""})


def test_new_geometry_declares_its_own_units_and_order():
    """Given: A dataclass unknown to the resolver with three scalar roles.
    When: Collect parameters from its nested fields.
    Then: The declared roles and original traversal order are preserved.
    """
    length = ParameterIR("length", LiteralIR(12))
    angle = ParameterIR("angle", LiteralIR(45))
    count = ParameterIR("count", LiteralIR(3))
    geometry = _NewGeometry(
        _ScalarHolder(length), _ScalarHolder(angle), _ScalarHolder(count)
    )
    sources: dict[str, ParameterIR] = {}
    parameters = resolve_parameters(geometry, sources=sources)
    assert [(p.name, p.unit) for p in parameters] == [
        ("length", "mm"),
        ("angle", "deg"),
        ("count", ""),
    ]
    assert sources["length"] is length
    assert sources["angle"] is angle
    assert sources["count"] is count


def test_shared_nested_object_is_revisited_under_another_role():
    """Given: One scalar holder reused as a length and an angle.
    When: Resolve the shared object under both field roles.
    Then: The conflicting declaration is rejected rather than skipped.
    """
    holder = _ScalarHolder(ParameterIR("quantity", LiteralIR(3)))
    count = _ScalarHolder(ParameterIR("count", LiteralIR(2)))
    with pytest.raises(ForgeError, match="requires"):
        resolve_parameters(_NewGeometry(holder, holder, count))


def test_shared_same_role_does_not_duplicate_declarations():
    """Given: One nested scalar holder reached repeatedly as a length.
    When: Resolve a tuple containing the same holder twice.
    Then: Only one declaration is emitted.
    """
    holder = _ScalarHolder(ParameterIR("length", LiteralIR(12)))
    assert resolve_parameters((holder, holder)) == (
        ParameterIR("length", LiteralIR(12), "mm"),
    )


def test_distinct_equal_named_declarations_are_not_deduplicated():
    """Given: Distinct declarations with identical names and initial values.
    When: Traverse two different holders.
    Then: The existing name conflict is reported.
    """
    left = _ScalarHolder(ParameterIR("length", LiteralIR(12)))
    right = _ScalarHolder(ParameterIR("length", LiteralIR(12)))
    with pytest.raises(ForgeError, match="length"):
        resolve_parameters((left, right))


def test_geometry_cycle_fails_instead_of_silently_disappearing():
    """Given: A dataclass with an authored cyclic object reference.
    When: Traverse its fields.
    Then: The invalid cycle is reported.
    """

    @dataclass
    class Node:
        child: object = None

    node = Node()
    node.child = node
    with pytest.raises(ForgeError, match="Cyclic geometry"):
        resolve_parameters(node)


def test_invalid_metadata_is_not_treated_as_a_length():
    """Given: A geometry field declaring an unsupported dimensional role.
    When: Traverse the field.
    Then: The invalid role is rejected explicitly.
    """

    @dataclass
    class Geometry:
        value: ScalarIR = field(metadata={"unit_role": "unknown"})

    with pytest.raises(ForgeError, match="Invalid unit role"):
        resolve_parameters(Geometry(ParameterIR("length", LiteralIR(12))))
