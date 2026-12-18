"""Direct component contexts and class-based component construction."""

import pytest

from cbpf import Box, Component, ForgeError, component
from cbpf.frontend.authoring import collect_roots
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


def test_declaration_does_not_author_geometry():
    """Given: A collector and a decorated class declaring a Box.
    When: Declare but do not instantiate the class.
    Then: Only the explicitly created witness is registered.
    """
    with collect_roots() as roots:
        @component
        class Part:
            def build(self):
                Box(1, 2, 3)

        assert not roots
        assert callable(Part)
        witness = Box(2, 3, 4)
        assert tuple(roots.values()) == (witness,)


@pytest.mark.parametrize(
    "body",
    ["scalar", "foreign", "mixed", "empty"],
    ids=[
        "return 123",
        "return foreign",
        "a = Box(1, 2, 3); Box(2, 3, 4); return a",
        "pass",
    ],
)
def test_invalid_build_restores_root(body):
    """Given: A foreign body and a class with an invalid build result.
    When: Invoke the factory and then create a fresh root.
    Then: Reject the result without leaking or consuming any authored body.
    """
    with collect_roots() as roots:
        foreign = Box(1, 1, 1)

        @component
        class Part:
            def build(self):
                if body == "scalar":
                    return 123
                if body == "foreign":
                    return foreign
                if body == "mixed":
                    first = Box(1, 2, 3)
                    Box(2, 3, 4)
                    return first
                return None

        with pytest.raises(ForgeError):
            Part()
        assert tuple(roots.values()) == (foreign,)
        witness = Box(2, 3, 4)
        assert tuple(roots.values()) == (foreign, witness)


def test_failed_build_restores_root():
    """Given: A class that creates a body and raises a build exception.
    When: Invoke the factory and author an unrelated body afterward.
    Then: Propagate the original exception and discard the failed local scope.
    """
    with collect_roots() as roots:
        @component
        class Part:
            def build(self):
                Box(1, 2, 3)
                raise ValueError("failed build")

        with pytest.raises(ValueError, match="failed build"):
            Part()
        assert not roots
        witness = Box(2, 3, 4)
        assert tuple(roots.values()) == (witness,)
