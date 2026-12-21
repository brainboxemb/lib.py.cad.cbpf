"""Shared operand application and transactional authoring regressions."""

import operator

import pytest

from cbpf import Boss, Box, Hole, Parameter, Vector, feature
from cbpf.frontend.authoring import _SCOPE, collect_component, collect_roots
from cbpf.frontend.primitives3d.hole import PlacedHole
from cbpf.shared.diagnostics import ForgeError


def _state():
    scope = _SCOPE.get()
    assert scope is not None
    return (
        tuple((key, id(value)) for key, value in scope.roots.items()),
        tuple(
            (key, id(value), id(owner)) for key, (value, owner) in scope.owners.items()
        ),
    )


@pytest.mark.parametrize(
    ("apply", "relation"),
    [
        (operator.add, "join"),
        (operator.or_, "join"),
        (operator.sub, "cut"),
        (operator.and_, "intersect"),
    ],
)
def test_boolean_application_keeps_exact_intents(apply, relation):
    """Given: Two independent bodies.
    When: Apply a Boolean relation.
    Then: Keep their exact intents and one final root.
    """
    with collect_roots() as roots:
        receiver = Box(20, 20, 4)
        tool = Box(4, 4, 4)
        result = apply(receiver, tool)
        assert tuple(roots.values()) == (result,)
        geometry = result.to_ir().geometry
        assert geometry.left is receiver.to_ir()
        assert geometry.right is tool.to_ir()
        assert geometry.operation == relation


@pytest.mark.parametrize("create", [lambda: Hole(d=3), lambda: Boss(d=6, h=3)])
def test_placed_operands_keep_distinct_source_identity(create):
    """Given: Two native operands with equal dimensions.
    When: Apply one operand to a receiver.
    Then: Keep distinct source keys and only the material result as root.
    """
    with collect_roots() as roots:
        receiver = Box(20, 20, 4)
        first = create().at(0, 0, 2)
        second = create().at(0, 0, 2)
        assert first == second
        assert first._source_key() is not second._source_key()
        assert tuple(roots.values()) == (receiver,)
        result = receiver + first
        geometry = result.to_ir().geometry
        assert geometry.source is receiver.to_ir()
        assert geometry.authored_source is first._source_key()
        assert tuple(roots.values()) == (result,)
        assert "authored_source" not in result.to_ir().to_dict()


@pytest.mark.parametrize("configured", ["receiver", "tool"])
def test_failed_configured_application_keeps_roots_and_feature(configured):
    """Given: A configured receiver or tool and an active feature.
    When: Catch a failed application and perform a valid cut.
    Then: Preserve root order and capture only the valid cut.
    """
    with collect_roots() as roots:
        size = Parameter("size_mm", 10)
        receiver = Box(size, 20, 4)
        tool = Box(size, 3, 5)
        recovery = Box(2, 2, 5)
        clean = Box(20, 20, 4)
        selected = receiver if configured == "receiver" else tool
        selected.configure(active="Default", columns=(size,), rows={"Default": (10,)})
        before = _state()
        with feature("recover") as cut:
            with pytest.raises(ForgeError) as caught:
                receiver - tool
            assert caught.value.code == "INVALID_CONFIGURATION"
            assert _state() == before
            assert cut._intent is None
            result = clean - recovery
        assert cut._configuration_target() is result.to_ir()
        assert tuple(roots.values()) == (receiver, tool, result)


def test_composed_hole_cannot_partially_capture_feature():
    """Given: A composed hole and an active feature.
    When: Catch the rejected composition and apply one hole.
    Then: Leave state unchanged until the single cut succeeds.
    """
    with collect_roots() as roots:
        body = Box(20, 20, 4)
        drill = Hole(d=2, direction=Vector(0, 0, -1))
        first = drill.at(0, 0, 2)
        group = first + drill.at(4, 0, 2)
        before = _state()
        with feature("one") as cut:
            with pytest.raises(ForgeError) as caught:
                body + group
            assert caught.value.code == "INVALID_FEATURE"
            assert _state() == before
            assert cut._intent is None
            result = body + first
        assert cut._configuration_target() is result.to_ir()
        assert tuple(roots.values()) == (result,)


def test_second_hole_failure_leaves_no_intermediate_root(monkeypatch):
    """Given: A two-hole composition with an injected second-member failure.
    When: Prepare the application and catch the error.
    Then: Keep the original root and permit a subsequent valid cut.
    """
    original = PlacedHole.to_ir
    calls = 0

    def fail_second(self, source):
        nonlocal calls
        calls += 1
        if calls == 2:
            raise ForgeError("INVALID_HOLE", "Injected failure.", "model_definition")
        return original(self, source)

    with collect_roots() as roots:
        body = Box(20, 20, 4)
        drill = Hole(d=2, direction=Vector(0, 0, -1))
        first = drill.at(0, 0, 2)
        group = first + drill.at(4, 0, 2)
        before = _state()
        monkeypatch.setattr(PlacedHole, "to_ir", fail_second)
        with pytest.raises(ForgeError) as caught:
            body + group
        assert caught.value.code == "INVALID_HOLE"
        assert calls == 2
        assert _state() == before
        result = body + first
        assert tuple(roots.values()) == (result,)


@pytest.mark.parametrize("create", [lambda: Hole(d=3), lambda: Boss(d=6, h=3)])
def test_placed_operand_cannot_cross_component_owner(create):
    """Given: A free placed operand authored in another component.
    When: Try applying it in a different component.
    Then: Reject the foreign owner without modifying the roots.
    """
    with collect_roots():
        with collect_component() as roots:
            placed = create().at(0, 0, 2)
            assert not roots
        with collect_component() as roots:
            body = Box(20, 20, 4)
            before = _state()
            with pytest.raises(ForgeError) as caught:
                body + placed
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert _state() == before
            assert tuple(roots.values()) == (body,)


def test_invalid_relations_keep_existing_diagnostics():
    """Given: Placed and unplaced holes and plastic features.
    When: Use unsupported Boolean relations.
    Then: Retain prior diagnostics and NotImplemented behavior.
    """
    body = Box(20, 20, 4)
    drill = Hole(d=3)
    placed = drill.at(0, 0, 2)
    boss = Boss(d=6, h=3)
    with pytest.raises(ForgeError) as caught:
        body + drill
    assert caught.value.code == "INVALID_HOLE"
    with pytest.raises(ForgeError) as caught:
        body - placed
    assert caught.value.code == "INVALID_HOLE"
    with pytest.raises(ForgeError) as caught:
        body + boss
    assert caught.value.code == "INVALID_PLASTIC_FEATURE"
    for operand in (drill, placed, boss, boss.at(0, 0, 2)):
        assert body.__and__(operand) is NotImplemented
        assert body.__or__(operand) is NotImplemented
    assert body.__sub__(boss) is NotImplemented


def test_already_captured_feature_keeps_original_operation():
    """Given: A feature scope with an already captured cut.
    When: Attempt a second otherwise valid cut and catch the error.
    Then: Preserve the captured operation and the unrelated tool root.
    """
    with collect_roots() as roots:
        body = Box(20, 20, 4)
        first = Box(2, 2, 5)
        second = Box(3, 3, 5)
        with feature("one") as cut:
            result = body - first
            before = _state()
            with pytest.raises(ForgeError) as caught:
                result - second
            assert caught.value.code == "INVALID_FEATURE"
            assert _state() == before
            assert cut._intent is result.to_ir()
        assert tuple(roots.values()) == (second, result)


def test_foreign_support_cannot_be_used_to_place_hole():
    """Given: A face reference authored in a different component.
    When: Place a native hole on it within the active owner.
    Then: Reject the foreign support without recording an operand.
    """
    with collect_roots():
        with collect_component():
            foreign = Box(20, 20, 4)
            support = foreign.top
        with collect_component():
            before = _state()
            with pytest.raises(ForgeError) as caught:
                Hole(d=3).on(support)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert _state() == before


def test_registration_failure_restores_shared_owner_dictionary(monkeypatch):
    """Given: A valid application and a failure after root registration.
    When: Catch the commit error inside an active named feature.
    Then: Restore both ordered dictionaries in place and allow recovery.
    """
    import cbpf.frontend.shapes.shape3d as shape_module

    original = shape_module.register

    def fail_after_register(*args, **kwargs):
        original(*args, **kwargs)
        raise ForgeError("INVALID_FEATURE", "Injected failure.", "model_definition")

    with collect_roots() as roots:
        body = Box(20, 20, 4)
        tool = Box(2, 2, 5)
        scope = _SCOPE.get()
        assert scope is not None
        owners = scope.owners
        before = _state()
        with feature("recover") as cut:
            with monkeypatch.context() as patch:
                patch.setattr(shape_module, "register", fail_after_register)
                with pytest.raises(ForgeError) as caught:
                    body - tool
                assert caught.value.code == "INVALID_FEATURE"
            assert _state() == before
            assert scope.roots is roots
            assert scope.owners is owners
            assert cut._intent is None
            result = body - tool
        assert cut._configuration_target() is result.to_ir()
        assert tuple(roots.values()) == (result,)


def test_primitive_registration_failure_restores_owner_and_feature(monkeypatch):
    """Given: A primitive registration that fails after writing its root.
    When: Catch the failure and construct another Box in the same Feature.
    Then: Keep the original root, exact class and recovered feature identity.
    """
    import cbpf.frontend.shapes.shape3d as shape_module

    original = shape_module.register

    def fail_after_register(*args, **kwargs):
        original(*args, **kwargs)
        raise ForgeError("INVALID_FEATURE", "Injected failure.", "model_definition")

    with collect_roots() as roots:
        existing = Box(5, 5, 5)
        before = _state()
        with feature("recover") as created:
            with monkeypatch.context() as patch:
                patch.setattr(shape_module, "register", fail_after_register)
                with pytest.raises(ForgeError, match="Injected failure"):
                    Box(10, 8, 6)
            assert _state() == before
            assert tuple(roots.values()) == (existing,)
            assert created._intent is None
            result = Box(10, 8, 6)
        assert type(result) is Box
        assert created._configuration_target() is result.to_ir()
        assert tuple(roots.values()) == (existing, result)


def test_single_result_transform_registration_is_atomic(monkeypatch):
    """Given: A solid and a transformation registration failure.
    When: The registration writes the result before raising.
    Then: Retain the original root and permit the same transformation again.
    """
    import cbpf.frontend.shapes.shape3d as shape_module

    original = shape_module.register

    def fail_after_register(*args, **kwargs):
        original(*args, **kwargs)
        raise ForgeError("INVALID_FEATURE", "Injected failure.", "model_definition")

    with collect_roots() as roots:
        body = Box(20, 10, 4)
        before = _state()
        with monkeypatch.context() as patch:
            patch.setattr(shape_module, "register", fail_after_register)
            with pytest.raises(ForgeError, match="Injected failure"):
                body.rotate(z=90)
        assert _state() == before
        assert tuple(roots.values()) == (body,)
        result = body.rotate(z=90)
        assert tuple(roots.values()) == (result,)
