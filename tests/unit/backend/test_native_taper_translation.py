"""Neutral native taper translation independent of public authoring."""

import pytest

from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.ir import ExtrudeIR, Rectangle2DIR, SketchIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.shared.geometry import Direction, Plane


@pytest.mark.verifies("VER-EXTRUDE-TAPER-TRANSLATE", id="TEST-EXTRUDE-TAPER-TRANSLATE")
@pytest.mark.parametrize("explicit", [False, True])
def test_native_taper_fields(explicit):
    """Given: A neutral rectangle or one explicit sketch and angular parameter.
    When: Translate finite negative extrusion with literal and symbolic taper.
    Then: Preserve the angle dependency and omit only ordinary literal zero.
    """
    rectangle = Rectangle2DIR(60, 40)
    source = SketchIR("Profile", Plane.XY, (rectangle,)) if explicit else rectangle
    angle = ParameterIR("draft_deg", LiteralIR(0), "deg")
    for taper, expected in ((angle, "draft_deg"), (-5, -5), (0, None)):
        geometry = ExtrudeIR(source, 10, Direction.NEGATIVE, taper_deg=taper)
        command = ExtrudeTranslator().translate(geometry).command.bind_sketch(1, ())
        params = command.to_dict()["params"]
        assert params["direction"] == "negative"
        if expected is None:
            assert "taper" not in params
        else:
            assert params["taper"] == expected
