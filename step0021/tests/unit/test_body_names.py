import pytest

from forge import Box, Cylinder, ForgeError, Plane, Rectangle2D, Sphere
from forge.frontend.authoring import collect_roots
from forge.ir import BodyCopyIR, BodyRenameIR


def test_authored_names_without_backend():
    assert Box(10, 20, 30).name is None
    assert Cylinder(d=5, h=10, name="Pin").name == "Pin"
    assert Sphere(5, name="Ball").name == "Ball"
    assert Rectangle2D(10, 20).extrude(5, name="Plate").name == "Plate"


def test_name_propagation():
    source = Box(10, 20, 30, name="Plate")
    result = source - Cylinder(d=4, h=40, name="Tool")
    assert result.name == "Plate"
    assert result.move(x=1).mirror(Plane.YZ).name == "Plate"


def test_copy_and_rename_root_semantics():
    with collect_roots() as roots:
        source = Box(10, 20, 30, name="Left")
        copy = source.copy(name="Right")
        assert tuple(roots.values()) == (source, copy)
        assert isinstance(copy.to_ir().geometry, BodyCopyIR)
        assert copy.to_ir().geometry.source is source.to_ir()
        renamed = copy.rename("Other")
        assert tuple(roots.values()) == (source, renamed)
        assert isinstance(renamed.to_ir().geometry, BodyRenameIR)
        assert copy.name == "Right"
        assert renamed.name == "Other"
        assert source.name == "Left"


@pytest.mark.parametrize("name", ["", " ", "a" * 129, 3])
def test_invalid_body_name(name):
    with pytest.raises(ForgeError, match="body name"):
        Box(10, 20, 30, name=name)


def test_stale_copy_source_rejected():
    with collect_roots():
        source = Box(10, 20, 30)
        source.move(x=10)
        with pytest.raises(ForgeError, match="current body root"):
            source.copy()
