"""Public body and occurrence rotation intent and shared call forms."""

import pytest

from cbpf import (
    Anchor,
    Axis,
    Box,
    Component,
    Cone,
    Cylinder,
    ForgeError,
    Sphere,
    Torus,
)
from cbpf.frontend.authoring import collect_roots
from cbpf.ir import BodyRotateIR, ModelIR, PlacementIR
from cbpf.ir.shape import Move3DIR


def test_rotation_preserves_authored_origin_and_name():
    """Given: A named, bottom-left anchored box moved to X=100.
    When: Rotate the box, inspect its root and then place it absolutely.
    Then: The new root, name and rotation IR are exact; the source origin is unchanged.
    """
    with collect_roots() as roots:
        source = Box(10, 20, 30, anchor=Anchor.BOTTOM_LEFT, name="Plate").move(x=100)
        rotated = source.rotate(y=90)
        assert tuple(roots.values()) == (rotated,)
    assert rotated.name == "Plate"
    assert rotated.to_ir().geometry == BodyRotateIR(source.to_ir(), (0, 90, 0))
    assert rotated.to_ir().origin_position() == (100, 0, 0)
    assert source.to_ir().origin_position() == (100, 0, 0)
    assert rotated.at(20, 30, 40).to_ir().origin_position() == (20, 30, 40)


def test_zero_rotation_is_noop():
    """Given: A 10 × 20 × 30 box.
    When: Rotate without specifying an angle.
    Then: The original IR object is retained.
    """
    source = Box(10, 20, 30)
    assert source.rotate().to_ir() is source.to_ir()


@pytest.mark.parametrize("value", [float("inf"), float("nan"), "45", True])
def test_invalid_angles(value):
    """Given: A box and a nonfinite, string or boolean X angle.
    When: Request an X-axis rotation.
    Then: Reject the angle with the finite numeric degrees diagnostic.
    """
    with pytest.raises(ForgeError, match="finite numeric degrees"):
        Box(10, 20, 30).rotate(x=value)


@pytest.mark.parametrize("kind", ["shape", "component", "occurrence"])
@pytest.mark.parametrize(
    ("args", "kwargs"),
    [
        ((Axis.Z,), {}),
        ((), {"angle": 45}),
        ((Axis.Z, 45), {"x": 0}),
        ((Axis.Z, 45), {"z": 45}),
        ((30, 45), {}),
        (("Z", 45), {}),
    ],
)
def test_invalid_rotation_call_forms(kind, args, kwargs):
    """Given: A body, definition or linked occurrence and malformed rotation arguments.
    When: Call the rotation API with each argument combination.
    Then: Reject with the shared diagnostic without changing the owner.
    """
    with collect_roots() as roots:
        receiver = _rotation_receiver(kind)
        before = tuple(map(id, roots.values()))
        with pytest.raises(ForgeError, match="axis and angle together") as caught:
            receiver.rotate(*args, **kwargs)
        assert caught.value.code == "INVALID_ROTATION"
        assert tuple(map(id, roots.values())) == before


def test_positional_xyz_is_not_accepted():
    """Given: A box and three positional angles.
    When: Call rotate with the positional XYZ form.
    Then: Raise TypeError.
    """
    with pytest.raises(TypeError):
        Box(10, 20, 30).rotate(30, 45, 90)


def _rotation_receiver(kind):
    if kind == "shape":
        return Box(10, 20, 30)
    with Component("Part") as part:
        Box(1, 2, 3)
    linked = part.copy()
    return part if kind == "component" else linked


@pytest.mark.parametrize("kind", ["component", "occurrence"])
@pytest.mark.parametrize("axis", [Axis.X, Axis.Y, Axis.Z])
def test_equivalent_placement_rotation_forms(kind, axis):
    """Given: A completed definition or linked occurrence and a principal axis.
    When: Author equivalent positional, named axis-angle and XYZ rotations.
    Then: Retain the same receiver, exact action and serialized model.
    """
    intents = []
    coordinate = axis.name.lower()
    for args, kwargs in (
        ((axis, 45), {}),
        ((), {"axis": axis, "angle": 45}),
        ((), {coordinate: 45}),
    ):
        with collect_roots() as roots:
            receiver = _rotation_receiver(kind)
            assert receiver.rotate(*args, **kwargs) is receiver
            *objects, action = roots.values()
            assert isinstance(action, PlacementIR)
            assert action.target is receiver.to_ir()
            assert action.operation == "rotate"
            assert action.xyz == tuple(45 if key == coordinate else 0 for key in "xyz")
            model = ModelIR(tuple(obj.to_ir() for obj in objects) + (action,))
            intents.append(model.to_dict())
    assert intents[0] == intents[1] == intents[2]
    assert intents[0]["objects"][-1]["target"] == (0 if kind == "component" else 1)


@pytest.mark.parametrize("kind", ["component", "occurrence"])
@pytest.mark.parametrize(
    ("args", "kwargs"), [((Axis.Z, True), {}), ((), {"z": float("nan")})]
)
def test_invalid_placement_rotation_angles(kind, args, kwargs):
    """Given: A completed definition or occurrence and an invalid literal angle.
    When: Request a rigid rotation.
    Then: Reject the angle without registering any action.
    """
    with collect_roots() as roots:
        receiver = _rotation_receiver(kind)
        before = tuple(map(id, roots.values()))
        with pytest.raises(ForgeError):
            receiver.rotate(*args, **kwargs)
        assert tuple(map(id, roots.values())) == before


@pytest.mark.parametrize(
    "factory",
    [
        lambda: Box(10, 12, 8, name="Part"),
        lambda: Cylinder(d=6, h=10, name="Part"),
        lambda: Cone(d=6, h=10, name="Part"),
        lambda: Sphere(5, name="Part"),
        lambda: Torus(major=10, minor=2, name="Part"),
    ],
)
def test_public_primitive_moves_keep_exact_source(factory):
    """Given: A named analytic primitive.
    When: Author two relative translations and one zero displacement.
    Then: Keep both operations, original source, name and computed center.
    """
    with collect_roots() as roots:
        source = factory()
        first = source.move(x=5)
        second = first.move(y=3, z=2)
        assert tuple(roots.values()) == (second,)
        assert second.move().to_ir() is second.to_ir()
    original = source.to_ir()
    first_ir = first.to_ir()
    second_ir = second.to_ir()
    assert isinstance(first_ir.geometry, Move3DIR)
    assert isinstance(second_ir.geometry, Move3DIR)
    assert first_ir.geometry.source is original
    assert second_ir.geometry.source is first_ir
    assert first_ir.geometry.offset == (5, 0, 0)
    assert second_ir.geometry.offset == (0, 3, 2)
    assert second_ir.operations.ordered() == (
        original.geometry,
        first_ir.geometry,
        second_ir.geometry,
    )
    assert second_ir.primitive_geometry() is original.geometry
    assert second_ir.center_position() == (5, 3, 2)
    assert original.center_position() == (0, 0, 0)
    assert second.name == "Part"
