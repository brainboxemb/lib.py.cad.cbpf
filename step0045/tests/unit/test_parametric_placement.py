"""Symbolic primitive bounds must translate without evaluation or new parameters."""

import pytest

from forge import (
    Anchor,
    Axis,
    Box,
    Cylinder,
    ForgeError,
    Hole,
    Parameter,
    Sphere,
    Vector,
)
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR
from forge.ir.scalar import scalar_value


@pytest.mark.parametrize("anchor", list(Anchor))
@pytest.mark.parametrize(
    "kind", ["box", "sphere", "cylinder_z", "cylinder_x", "diagonal"]
)
def test_primitive_symbolic_anchor_matrix(kind, anchor):
    size = Parameter("size_mm", 10)
    if kind == "box":
        shape = Box(size, size, size, anchor=anchor)
        field = "center"
    elif kind == "sphere":
        shape = Sphere(size, anchor=anchor)
        field = "center"
    else:
        axis = {
            "cylinder_z": Axis.Z,
            "cylinder_x": Axis.X,
            "diagonal": Vector(1, 1, 1),
        }[kind]
        shape = Cylinder(d=size, h=size, axis=axis, anchor=anchor)
        field = "base"
    model = ModelIR((shape.to_ir(),))
    assert [parameter.name for parameter in model.parameters] == ["size_mm"]
    (plan,) = ShapeTranslator().translate(model)
    coordinates = plan.command.to_dict()["params"][field]
    if kind in {"box", "sphere"}:
        for side, coordinate in zip(anchor.vector, coordinates, strict=True):
            if side == 0:
                assert coordinate == 0
            else:
                assert isinstance(coordinate, str) and "size_mm" in coordinate
    else:
        assert any(isinstance(v, str) and "size_mm" in v for v in coordinates) or (
            kind == "cylinder_z"
            and anchor is Anchor.BOTTOM
            or kind == "cylinder_x"
            and anchor is Anchor.LEFT
        )


def test_symbolic_center_retains_correct_initial_extent():
    length = Parameter("length_mm", 40)
    width = Parameter("width_mm", 30)
    height = Parameter("height_mm", 10)
    for anchor in Anchor:
        shape = Box(length, width, height, anchor=anchor)
        coordinates = shape.to_ir().primitive_center_coordinates()
        assert tuple(scalar_value(value) for value in coordinates) == (
            -20 * anchor.vector[0],
            -15 * anchor.vector[1],
            -5 * anchor.vector[2],
        )


def test_symbolic_reference_orientation_does_not_read_numeric_bounds():
    plate = Box(60, 40, Parameter("height_mm", 10), anchor=Anchor.BOTTOM)
    result = plate - Hole(d=6).on(plate.top)
    plan = ShapeTranslator().translate(ModelIR((result.to_ir(),)))
    assert plan[-1].hole_face is not None
    assert plan[-1].hole_face.owner is plate.to_ir()


def test_numeric_only_relative_placement_reports_backend_limitation():
    plate = Box(60, 40, Parameter("height_mm", 10), anchor=Anchor.BOTTOM)
    child = Box(10, 10, 5)
    attached = child.attach(plate.top, child.bottom)
    model = ModelIR((attached.to_ir(),))
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert caught.value.phase == "backend_translation"
    assert "relative reference frame" in str(caught.value)
