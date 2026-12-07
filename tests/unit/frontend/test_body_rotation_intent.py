"""Offline public body rotation intent and argument validation."""

import pytest

from cbpf import Anchor, Axis, Box, ForgeError
from cbpf.frontend.authoring import collect_roots
from cbpf.ir import BodyRotateIR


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
def test_invalid_rotation_call_forms(args, kwargs):
    """Given: A box and incomplete, conflicting or invalid axis-angle arguments.
    When: Call the rotation API with each argument combination.
    Then: Reject each call with the axis-and-angle diagnostic.
    """
    with pytest.raises(ForgeError, match="axis and angle together"):
        Box(10, 20, 30).rotate(*args, **kwargs)


def test_positional_xyz_is_not_accepted():
    """Given: A box and three positional angles.
    When: Call rotate with the positional XYZ form.
    Then: Raise TypeError.
    """
    with pytest.raises(TypeError):
        Box(10, 20, 30).rotate(30, 45, 90)
