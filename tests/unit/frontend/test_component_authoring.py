"""Direct component contexts and class-based component construction."""

import pytest

import cbpf.frontend.construction.component as construction
from cbpf import Box, Component, ForgeError, Rectangle2D, component
from cbpf.frontend.authoring import collect_roots, register
from cbpf.ir import ComponentIR


def test_component_direct_context():
    """Given: A named component context with two authored boxes.
    When: Complete the component and inspect its neutral representation.
    Then: The component contains both body definitions.
    """
    with Component("Part") as part:
        first = Box(1, 2, 3)
        second = Box(2, 3, 4)
        temporary_roots = part._roots
    intent = part.to_ir()
    assert isinstance(intent, ComponentIR)
    assert len(intent.objects) == 2
    assert intent.objects[0] is first.to_ir()
    assert intent.objects[1] is second.to_ir()
    assert not temporary_roots
    assert not part._roots
    assert part._scope is None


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

        with pytest.raises(ForgeError) as caught:
            Part()
        expected = (
            "INVALID_COMPONENT_CONTEXT"
            if body == "empty"
            else "INVALID_COMPONENT_BUILD"
        )
        assert caught.value.code == expected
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


@pytest.mark.parametrize(
    ("case", "code"),
    [
        ("empty", "INVALID_COMPONENT_CONTEXT"),
        ("reuse", "INVALID_COMPONENT_CONTEXT"),
        ("move-in", "CROSS_COMPONENT_REFERENCE"),
        ("move-out", "CROSS_COMPONENT_REFERENCE"),
        ("attach-foreign", "CROSS_COMPONENT_REFERENCE"),
        ("profile", "INVALID_COMPONENT_CONTEXT"),
        ("empty-name", "INVALID_COMPONENT_NAME"),
        ("body-component", None),
    ],
)
def test_invalid_component_context(case, code):
    """Given: A root body and component with invalid context or operand use.
    When: Apply the specified public operation directly.
    Then: Reject it without losing or leaking parent roots.
    """
    with collect_roots() as roots:
        outside = Box(1, 2, 3)
        if case in {"reuse", "move-out", "body-component"}:
            with Component("A") as part:
                inside = Box(1, 2, 3)
        before = tuple(map(id, roots.values()))
        with pytest.raises(ForgeError if code else TypeError) as caught:
            if case == "empty":
                with Component("A"):
                    pass
            elif case == "reuse":
                with part:
                    Box(1, 2, 3)
            elif case == "move-in":
                with Component("A"):
                    outside.move(x=3)
            elif case == "move-out":
                inside.move(x=3)
            elif case == "attach-foreign":
                with Component("A"):
                    Box(1, 2, 3).on(outside.top)
            elif case == "profile":
                with Component("A"):
                    Rectangle2D(1, 2)
            elif case == "empty-name":
                with Component(""):
                    Box(1, 2, 3)
            else:
                outside + part
        if code:
            assert caught.value.code == code
        assert tuple(map(id, roots.values())) == before


def test_failed_scope_restores_root():
    """Given: An existing body and a component that fails during construction.
    When: Exit the failed component and author another root.
    Then: Retain the original parent scope and no failed component geometry.
    """
    with collect_roots() as roots:
        first = Box(1, 2, 3)
        with pytest.raises(ValueError, match="failed scope"):
            with Component("Failed") as failed:
                escaped = Box(1, 2, 3)
                temporary_roots = failed._roots
                raise ValueError("failed scope")
        assert not temporary_roots
        assert not failed._roots
        assert failed._scope is None
        with pytest.raises(ForgeError, match="Complete the Component context"):
            failed.to_ir()
        with pytest.raises(ForgeError) as caught:
            escaped.move(x=1)
        assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
        assert tuple(roots.values()) == (first,)
        second = Box(4, 5, 6)
        assert tuple(roots.values()) == (first, second)


def test_invalid_component_completion_releases_temporary_roots():
    """Given: A component containing an unsupported planar root.
    When: Validate the definition on context exit.
    Then: Reject publication, release temporary roots and preserve parent roots.
    """
    with collect_roots() as roots:
        witness = Box(1, 2, 3)
        with pytest.raises(ForgeError, match="Only solid or component roots"):
            with Component("Invalid") as failed:
                Rectangle2D(2, 3)
                temporary_roots = failed._roots
        assert tuple(roots.values()) == (witness,)
        assert not temporary_roots
        assert failed._scope is None
        assert not failed._roots
        with pytest.raises(ForgeError, match="Complete the Component context"):
            failed.to_ir()


def test_component_registration_failure_does_not_publish_definition(monkeypatch):
    """Given: A completed local definition and an unrelated parent root.
    When: Registration of the definition fails after changing the parent.
    Then: Restore parent roots and discard the failed completed definition.
    """
    with collect_roots() as roots:
        witness = Box(1, 2, 3)

        def fail(result):
            register(result)
            raise RuntimeError("registration failed")

        monkeypatch.setattr(construction, "register", fail)
        with pytest.raises(RuntimeError, match="registration failed"):
            with Component("Failed") as failed:
                Box(2, 3, 4)
                temporary_roots = failed._roots
        assert tuple(roots.values()) == (witness,)
        assert not temporary_roots
        assert failed._scope is None
        with pytest.raises(ForgeError, match="Complete the Component context"):
            failed.to_ir()
