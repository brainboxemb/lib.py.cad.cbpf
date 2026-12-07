"""Final-design drawing intent does not mutate reusable component geometry."""

import pytest

from cbpf.forge import Forge
from cbpf.shared.diagnostics import ForgeError

_SOURCE = """
from cbpf import Box, component, DrawingView, DrawingNote, DrawingDimension

@component
class Plate:
    def build(self):
        return Box(80, 50, 8)
"""


@pytest.mark.verifies("VER-DRAWING-SOURCE-TARGET", id="TEST-DRAWING-SOURCE-TARGET")
def test_final_drawing_declaration():
    """Given: A component with a final drawing declaration.
    When: Compile implicit and explicit final roots.
    Then: Both preserve the same exact drawing target without altering geometry.
    """
    declaration = """
Plate().with_drawing(
    name="SamplePlate",
    views={"iso": DrawingView(visual_style="shaded")},
    notes=(DrawingNote("mm", (12, 30)),),
    dimensions=(DrawingDimension.faces("front", (-40, 0, 0), (40, 0, 0)),),
)
"""
    forge = Forge()
    implicit = forge.load_model(_SOURCE + declaration)
    explicit = forge.load_model(_SOURCE + "model = " + declaration.lstrip())
    assert implicit.to_dict() == explicit.to_dict()
    assert len(implicit.objects) == 1
    assert implicit.drawings[0].target is implicit.objects[0]
    assert "drawings" not in implicit.objects[0].to_dict()
    assert implicit.drawings[0].artifact_stem == "SamplePlate"


def test_assembly_drawing_targets_exact_occurrence():
    """Given: Two occurrences sharing a component definition.
    When: Declare a drawing of the second occurrence.
    Then: The IR retains its exact root identity rather than its definition.
    """
    model = Forge().load_model(
        _SOURCE
        + """
first = Plate()
other = first.copy(name="Other")
model = (first + other).with_drawing(other, name="Other drawing")
"""
    )
    assert model.drawings[0].target is model.objects[1]
    assert model.to_dict()["drawings"][0]["target"] == 1


def test_drawing_in_component_build_rejected():
    """Given: A drawing declaration inside a reusable assembly build.
    When: Compile the final model.
    Then: Reject presentation in a reusable definition.
    """
    with pytest.raises(ForgeError, match="final document"):
        Forge().load_model(
            _SOURCE
            + """
from cbpf import assembly

@assembly
class Invalid:
    def build(self):
        return Plate().with_drawing()

model = Invalid()
"""
        )
