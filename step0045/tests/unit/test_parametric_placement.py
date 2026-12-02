"""Symbolic primitive bounds must translate without evaluation or new parameters."""

import pytest

from forge import Anchor, Axis, Box, Cylinder, Parameter, Sphere, Vector
from forge.backend.solidcraft.translators import ShapeTranslator
from forge.ir.model import ModelIR


@pytest.mark.parametrize("anchor", list(Anchor))
@pytest.mark.parametrize("kind", ["box", "sphere", "cylinder_z", "cylinder_x", "diagonal"])
def test_primitive_symbolic_anchor_matrix(kind, anchor):
    size = Parameter("size_mm", 10)
    if kind == "box":
        shape = Box(size, size, size, anchor=anchor)
        field = "center"
    elif kind == "sphere":
        shape = Sphere(size, anchor=anchor)
        field = "center"
    else:
        axis = {"cylinder_z": Axis.Z, "cylinder_x": Axis.X, "diagonal": Vector(1, 1, 1)}[
            kind
        ]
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
            kind == "cylinder_z" and anchor is Anchor.BOTTOM
            or kind == "cylinder_x" and anchor is Anchor.LEFT
        )
