"""Direct component contexts and class-based component construction."""

import pytest

from cbpf import Box, Component, ForgeError, component
from cbpf.ir import ComponentIR


def test_component_direct_context():
    """Given: A named component context with two authored boxes.
    When: Complete the component and inspect its neutral representation.
    Then: The component contains both body definitions.
    """
    with Component("Part") as part:
        Box(1, 2, 3)
        Box(2, 3, 4)
    assert isinstance(part.to_ir(), ComponentIR)
    assert len(part.to_ir().objects) == 2


def test_constructor_and_single_shape():
    """Given: A component class with a constructor argument and one box.
    When: Create an instance with a length of 40 and create two more instances.
    Then: The name and authored length agree, and instances are independent.
    """

    @component
    class Plate:
        def __init__(self, length=20):
            self.length = length

        def build(self):
            return Box(self.length, 10, 5)

    part = Plate(length=40)
    assert isinstance(part, Component)
    assert part.to_ir().name == "Plate"
    assert part.to_ir().objects[0].geometry.length == 40
    assert Plate.__name__ == "Plate"
    assert Plate() is not Plate()


def test_invalid_class():
    """Given: The built-in object class without a component build method.
    When: Apply the component decorator.
    Then: Reject the unsupported class with the expected diagnostic.
    """
    with pytest.raises(ForgeError, match="expects a class"):
        component(object)
