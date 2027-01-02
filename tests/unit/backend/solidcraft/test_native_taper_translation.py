"""Neutral native taper translation independent of public authoring."""

import pytest

from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.ir import Circle2DIR, ExtrudeIR, Rectangle2DIR, SketchIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.profile_selection import PointProfileSelectionIR
from cbpf.ir.scalar import LiteralIR
from cbpf.shared.geometry import Direction, Plane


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


@pytest.mark.verifies("VER-EXTRUDE-TAPER-TRANSLATE", id="TEST-EXTRUDE-TAPER-SELECTION")
def test_taper_preserves_selected_sketch_regions():
    """Given: A neutral sketch with nested contours and a selected material region.
    When: Translate its finite extrusion with a signed taper.
    Then: The same sketch, selection point and signed angle reach the command.
    """
    sketch = SketchIR("Profile", Plane.XY, (Rectangle2DIR(60, 40), Circle2DIR(10)))
    selection = PointProfileSelectionIR(((-20, 0),))
    geometry = ExtrudeIR(sketch, 10, profiles=selection, taper_deg=-5)
    plan = ExtrudeTranslator().translate(geometry)
    assert plan.sketch is sketch
    params = plan.command.bind_sketch(1, ()).to_dict()["params"]
    assert params["profiles"] == [{"point": [-20, 0]}]
    assert params["taper"] == -5
