"""Verify the SolidCraft point-selection command from public sketch authoring."""

import pytest

from cbpf import Circle2D, Rectangle2D, Sketch
from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator


@pytest.mark.verifies("VER-PROFSEL-POINT-WIRE", id="TEST-PROFSEL-POINT-WIRE")
def test_point_selection():
    """Translate the authored point in a nested sketch profile.

    Given: A 60 by 40 rectangle containing a circle of diameter 8.
    When: Extrude using point (-20, 0) and bind the sketch command.
    Then: The SolidCraft profile field contains exactly that point.
    """
    with Sketch() as sketch:
        Rectangle2D(60, 40)
        Circle2D(d=8)
    shape = sketch.extrude(10, profiles=[(-20, 0)])
    plan = ExtrudeTranslator().translate(shape.to_ir().geometry)
    command = plan.command.bind_sketch(1, ())
    assert command.to_dict()["params"]["profiles"] == [{"point": [-20, 0]}]
