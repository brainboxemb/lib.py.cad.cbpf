"""Explicit standard sketch frames and neutral native lowering."""

import math

import pytest

from forge import ForgeError, Parameter, Plane, Rectangle2D, Sketch
from forge.backend.solidcraft.translators.sketch import SketchTranslator
from forge.ir.model import ModelIR


@pytest.mark.verifies("VER-FRAME-INTENT", id="TEST-FRAME-INTENT")
def test_explicit_origin_and_rotation():
    """Preserve authored symbolic origin and independent right-handed axes."""
    elevation = Parameter("elevation_mm", 8)
    with Sketch(
        "Tilted", Plane.XY, origin=(2, 3, elevation), rotation=(0, 45, 0)
    ) as sketch:
        Rectangle2D(12, 6)
    intent = sketch.to_ir()
    model = ModelIR((intent,))
    assert [item.name for item in model.parameters] == ["elevation_mm"]
    assert intent.to_dict()["rotation"] == [0, 45, 0]
    assert intent.standard_origin() == (2, 3, elevation.ir)
    q = math.sqrt(0.5)
    frame = intent.standard_basis()
    assert frame.x == pytest.approx((q, 0, -q))
    assert frame.y == pytest.approx((0, 1, 0))
    assert frame.z == pytest.approx((q, 0, q))
    create = SketchTranslator().translate(intent)[0].to_dict()
    assert create["command"] == "sketch.create"
    assert create["params"]["frame"] == "component"
    plane = create["params"]["plane"]
    assert plane["origin"] == [2, 3, "elevation_mm"]
    assert plane["x_dir"] == pytest.approx((q, 0, -q))
    assert plane["y_dir"] == pytest.approx((0, 1, 0))


@pytest.mark.parametrize(
    ("plane", "expected"),
    [(Plane.XY, (0, 0, -7)), (Plane.XZ, (0, 7, 0)), (Plane.YZ, (-7, 0, 0))],
)
@pytest.mark.verifies("VER-FRAME-LEGACY-OFFSET", id="TEST-FRAME-LEGACY-OFFSET")
def test_legacy_negative_offset(plane, expected):
    with Sketch(plane=plane, offset=-7) as sketch:
        Rectangle2D(2, 3)
    intent = sketch.to_ir()
    assert intent.standard_origin() == expected
    assert "origin" not in intent.to_dict()
    assert "rotation" not in intent.to_dict()


@pytest.mark.parametrize(
    "kwargs",
    [
        {"origin": (1, 2)},
        {"origin": (True, 0, 0)},
        {"rotation": (0, 0, float("nan"))},
        {"rotation": (0, 0, True)},
        {"origin": (0, 0, 1), "offset": 1},
        {"rotation": (0, 0, 45), "offset": 1},
    ],
)
@pytest.mark.verifies("VER-FRAME-INVALID", id="TEST-FRAME-INVALID")
def test_invalid_explicit_frame(kwargs):
    with pytest.raises(ForgeError):
        Sketch(**kwargs)
