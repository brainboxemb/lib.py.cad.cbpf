"""Independent public plane authoring and neutral reflection tests."""

import math

import pytest

from cbpf import Box, ForgeError, Parameter, Plane, Rectangle2D, Sketch
from cbpf.backend.solidcraft.translators.construction_plane import plane_commands
from cbpf.frontend.construction_plane import plane_intent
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


def test_reusable_plane_retains_individual_move_arguments():
    """Given: Two editable translations and an intervening rotation.
    When: Convert the public reference and use it in a sketch.
    Then: Retain both length expressions and the rotation independently.
    """
    height = Parameter("height_mm", 7)
    clearance = Parameter("clearance_mm", 2)
    original = Plane.XZ.move(x=2, z=height)
    tilted = original.rotate(y=30).move(y=3, z=clearance)
    plane = plane_intent(tilted)
    assert plane.moves == ((2, 0, height.ir), (0, 3, clearance.ir))
    assert plane.moves[0][2] is height.ir
    assert plane.moves[1][2] is clearance.ir
    assert plane.rotations == ((0, 30, 0),)
    assert tuple(map(scalar_value, plane.origin)) == (2, 3, 9)
    assert plane_intent(original).moves == ((2, 0, height.ir),)
    assert plane.to_dict() == {
        "type": "construction_plane",
        "base": "XZ",
        "moves": [[2, 0, height.ir.to_dict()], [0, 3, clearance.ir.to_dict()]],
        "rotations": [[0, 30, 0]],
    }
    combined = plane_intent(
        Plane.XZ.move(x=2, y=3, z=height + clearance).rotate(y=30)
    )
    assert combined.moves != plane.moves
    assert combined.frame_key() == plane.frame_key()
    assert plane_commands(combined, "Plane") == plane_commands(plane, "Plane")
    with Sketch("Shared", plane=tilted) as sketch:
        Rectangle2D(12, 6)
    assert sketch.to_ir().plane.moves == plane.moves
    model = ModelIR((sketch.to_ir(),))
    assert [(item.name, item.unit) for item in model.parameters] == [
        ("height_mm", "mm"),
        ("clearance_mm", "mm"),
    ]
