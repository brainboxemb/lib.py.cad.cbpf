"""Independent public plane authoring and neutral reflection tests."""

import math

import pytest

from cbpf import Box, ForgeError, Parameter, Plane, Rectangle2D, Sketch
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import ScalarIR, scalar_value


@pytest.mark.verifies("VER-FRAME-REUSABLE-INTENT", id="TEST-FRAME-REUSABLE-INTENT")
def test_reusable_plane_immutable_symbolic_frame():
    """Given: A standard XZ plane and editable owner-axis transform values.
    When: Chain moves and noncommuting rotations and reflect a box origin.
    Then: Preserve the original value, correct basis and mm/deg dependencies.
    """
    height = Parameter("height_mm", 7)
    angle = Parameter("angle_deg", 30)
    moved = Plane.XZ.move(x=2, y=3, z=height)
    tilted = moved.rotate(x=angle).rotate(z=45)
    with Sketch("Tilted", plane=tilted) as sketch:
        Rectangle2D(12, 6)
    prism = sketch.extrude(4)
    intent = sketch.to_ir()
    assert moved.rotations == ()
    assert Plane.XZ.value == "XZ"
    assert intent.standard_origin() == (2, 3, height.ir)
    q = math.sqrt(0.5)
    frame = intent.standard_basis()
    assert frame.x == pytest.approx((q, q, 0))
    assert frame.y == pytest.approx((q / 2, -q / 2, math.sqrt(3) / 2))
    assert frame.z == pytest.approx((q * math.sqrt(3) / 2, -q * math.sqrt(3) / 2, -0.5))
    source = Box(4, 2, 6).move(x=10, y=2, z=1)
    mirrored = source.mirror(tilted)
    normal = (q * math.sqrt(3) / 2, -q * math.sqrt(3) / 2, -0.5)
    distance = 8 * normal[0] - normal[1] - 6 * normal[2]
    expected = tuple(v - 2 * distance * n for v, n in zip((10, 2, 1), normal))
    with pytest.raises(ForgeError, match="cannot resolve a symbolic coordinate"):
        mirrored.to_ir().origin_position()
    assert source.to_ir().origin_position() == (10, 2, 1)
    model = ModelIR((prism.to_ir(), mirrored.to_ir()))
    assert {p.name: p.unit for p in model.parameters} == {
        "height_mm": "mm",
        "angle_deg": "deg",
    }
    assert tuple(
        map(scalar_value, mirrored.to_ir().origin_coordinates())
    ) == pytest.approx(expected)

    reflected = mirrored.to_ir().origin_coordinates()
    resolved = resolve_parameters(
        (),
        extra_scalars=tuple(
            (value, "mm") for value in reflected if isinstance(value, ScalarIR)
        ),
    )
    assert {p.name: p.unit for p in resolved} == {
        "height_mm": "mm",
        "angle_deg": "deg",
    }


@pytest.mark.verifies("VER-FRAME-REUSABLE-INTENT", id="TEST-FRAME-REUSABLE-DIAGONAL")
@pytest.mark.parametrize(
    ("angle", "expected"),
    [(45, (2, 10, 1)), (-45, (-2, -10, 1)), (0, (10, -2, 1))],
)
def test_reusable_plane_diagonal_mirror_origin(angle, expected):
    """Given: An asymmetrically placed solid and signed diagonal planes.
    When: Reflect across the transformed XZ plane.
    Then: The exact reflected origin matches the independent coordinates.
    """
    body = Box(4, 2, 6).move(x=10, y=2, z=1)
    mirrored = body.mirror(Plane.XZ.rotate(z=angle))
    assert mirrored.to_ir().origin_position() == pytest.approx(expected)


@pytest.mark.verifies("VER-FRAME-REUSABLE-INTENT", id="TEST-FRAME-REUSABLE-INVALID")
@pytest.mark.parametrize("value", [True, float("nan"), float("inf"), "angle"])
def test_invalid_reusable_plane_value(value):
    """Given: An invalid literal plane argument.
    When: Author a transformation.
    Then: Reject it during public model definition.
    """
    with pytest.raises(ForgeError):
        Plane.XY.rotate(x=value)


@pytest.mark.verifies("VER-FRAME-REUSABLE-INTENT", id="TEST-FRAME-REUSABLE-CONFLICT")
@pytest.mark.parametrize(
    "kwargs", [{"offset": 1}, {"origin": (1, 2, 3)}, {"rotation": (0, 0, 5)}]
)
def test_reusable_plane_rejects_duplicate_frame(kwargs):
    """Given: An already transformed plane.
    When: Also supply a legacy explicit frame argument.
    Then: Reject the ambiguous composition.
    """
    with pytest.raises(ForgeError):
        Sketch(plane=Plane.XY.move(z=4), **kwargs)
