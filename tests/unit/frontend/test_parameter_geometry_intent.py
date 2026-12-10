"""Parameter units and symbolic dimensions in authored geometry."""

import math

import pytest

from cbpf import Anchor, Box, ForgeError, Parameter, Rectangle2D, num
from cbpf.ir.model import ModelIR
from cbpf.ir.scalar import scalar_value


def test_radians_use_canonical_degrees_in_rotation():
    """Given: A rotation parameter of pi/2 radians.
    When: Use it to rotate a box and inspect the resulting model.
    Then: The canonical value is 90 degrees and the declared unit remains rad.
    """
    angle = Parameter("angle_rad", math.pi / 2)
    model = ModelIR((Box(20, 10, 4).rotate(z=angle).to_ir(),))
    assert num(angle) == pytest.approx(90)
    assert model.parameters[0].unit == "rad"


def test_infer_unit_and_reject_incompatible_unit():
    """Given: An unqualified width and a separate angle declaration.
    When: Use each as a box dimension.
    Then: Infer millimeters for the width and reject the angle as a length.
    """
    width = Parameter("width", 60)
    model = ModelIR((Box(width, 20, 10).to_ir(),))
    assert model.parameters[0].unit == "mm"
    with pytest.raises(ForgeError, match="requires"):
        ModelIR((Box(Parameter("angle_deg", 45), 20, 10).to_ir(),))


def test_distinct_declarations_cannot_alias():
    """Given: Two distinct width declarations with the same name.
    When: Use both in one box and construct the model.
    Then: Reject the conflicting parameter identities.
    """
    with pytest.raises(ForgeError) as caught:
        ModelIR((Box(Parameter("width", 60), Parameter("width", 40), 10).to_ir(),))
    assert caught.value.code == "PARAMETER_NAME_CONFLICT"


def test_symbolic_angle_cannot_be_a_length():
    """Given: A length parameter in millimeters.
    When: Use the parameter as a rotation angle.
    Then: Reject the incompatible unit.
    """
    with pytest.raises(ForgeError, match="requires"):
        ModelIR((Box(20, 10, 4).rotate(z=Parameter("angle_mm", 30)).to_ir(),))


def test_symbolic_center_retains_correct_initial_extent():
    """Given: A 40 by 30 by 10 mm parameterized box and every anchor.
    When: Evaluate the primitive center coordinates.
    Then: Each coordinate equals minus half its extent times the anchor direction.
    """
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


def test_direct_symbolic_rectangle():
    """Given: A rectangle with an editable width.
    When: Extrude it and construct the model.
    Then: The width declaration remains reachable.
    """
    width = Parameter("width_mm", 60)
    model = ModelIR((Rectangle2D(width, 40).extrude(10).to_ir(),))
    assert model.parameters[0].name == "width_mm"
