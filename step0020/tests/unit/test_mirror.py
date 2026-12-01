import pytest

from forge import Box, ForgeError, Plane
from forge.frontend.authoring import collect_roots
from forge.ir import BodyMirrorIR, BodyMoveIR, ShapeIR


@pytest.mark.parametrize(
    ("plane", "expected"),
    [(Plane.XY, (2, 3, -4)), (Plane.XZ, (2, -3, 4)), (Plane.YZ, (-2, 3, 4))],
)
def test_mirror_origin_and_immutable_source(plane, expected) -> None:
    source = Box(10, 20, 30).move(2, 3, 4)
    mirrored = source.mirror(plane)
    assert mirrored.to_ir() == ShapeIR(BodyMirrorIR(source.to_ir(), plane))
    assert mirrored.to_ir().origin_position() == expected
    assert source.to_ir().origin_position() == (2, 3, 4)
    assert mirrored.move(x=1).to_ir() == ShapeIR(
        BodyMoveIR(mirrored.to_ir(), (1, 0, 0))
    )


def test_mirror_replaces_root() -> None:
    with collect_roots() as roots:
        source = Box(10, 20, 30)
        reflected = source.mirror(Plane.YZ)
        assert tuple(roots.values()) == (reflected,)


def test_invalid_mirror_plane() -> None:
    with pytest.raises(ForgeError, match="named Plane"):
        Box(10, 20, 30).mirror("XY")
