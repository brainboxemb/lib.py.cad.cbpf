"""Drawing values are validated independently of frontend and CAD."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, Shape3DIR
from cbpf.ir.drawing import DrawingDimension, DrawingIR, DrawingNote, DrawingView
from cbpf.shared.diagnostics import ForgeError


def test_drawing_exact_root_identity():
    """Given: Two equal but distinct component definitions.
    When: Attach a drawing to the first, then select the second.
    Then: Reject the different identity, not merely compare geometry.
    """
    first = ComponentIR("Plate", (Shape3DIR(BoxIR(80, 50, 8)),))
    other = ComponentIR("Plate", (Shape3DIR(BoxIR(80, 50, 8)),))
    drawing = DrawingIR(first, "Plate drawing")
    assert (
        ModelIR((first,), drawings=(drawing,)).to_dict()["drawings"][0]["target"] == 0
    )
    with pytest.raises(ForgeError, match="exact final root"):
        ModelIR((other,), drawings=(drawing,))


def test_drawing_duplicate_artifact_paths():
    """Given: Two names normalizing to the same output basename.
    When: Construct the final model.
    Then: Reject the duplicate artifact path.
    """
    first = ComponentIR("Plate", (Shape3DIR(BoxIR(80, 50, 8)),))
    with pytest.raises(ForgeError, match="Duplicate drawing"):
        ModelIR((first,), drawings=(DrawingIR(first, "A B"), DrawingIR(first, "A-B")))


@pytest.mark.parametrize(
    "construct",
    [
        lambda: DrawingView(at=(0, float("inf"))),
        lambda: DrawingView(visual_style="unknown"),
        lambda: DrawingView(tangent_edges=1),
        lambda: DrawingNote("", (0, 0)),
        lambda: DrawingDimension.faces("front", (0, 0, 0), (1, 0, 0), decimals=7),
        lambda: DrawingDimension.radial("side", (0, 0, 0)),
    ],
)
def test_invalid_drawing_value(construct):
    """Given: One invalid native drawing presentation value.
    When: Construct the neutral value.
    Then: Reject it before backend execution.
    """
    with pytest.raises(ForgeError, match="."):
        construct()


def test_drawing_tangent_edge_intent():
    """Given: Inherited, explicit true and explicit false drawing settings.
    When: Serialize the neutral drawing and its views.
    Then: Preserve booleans and omit only the unset new fields.
    """
    target = ComponentIR("Plate", (Shape3DIR(BoxIR(40, 20, 10)),))
    inherited = DrawingIR(target, "Default", views=(("front", DrawingView()),))
    encoded = inherited.to_dict(0)
    assert "tangent_edges" not in encoded
    assert "tangent_edges" not in encoded["views"]["front"]
    explicit = DrawingIR(
        target,
        "Explicit",
        tangent_edges=False,
        views=(("front", DrawingView(tangent_edges=True)),),
    ).to_dict(0)
    assert explicit["tangent_edges"] is False
    assert explicit["views"]["front"]["tangent_edges"] is True
    with pytest.raises(ForgeError, match="Tangent edges"):
        DrawingIR(target, "Invalid", tangent_edges="show")


@pytest.mark.parametrize("style", [None, "built-in", "compact", "iso-7200"])
def test_drawing_title_block_styles(style):
    """Given: A supported explicit title block or the template default.
    When: Serialize the drawing declaration.
    Then: Preserve the selected style and named cells.
    """
    target = ComponentIR("Plate", (Shape3DIR(BoxIR(40, 20, 10)),))
    cells = (("identification_number", "part-01"), ("document_status", "Reference"))
    encoded = DrawingIR(
        target, "Plate drawing", title_block_style=style, title_block=cells
    ).to_dict(0)
    assert encoded["title_block_style"] == style
    assert encoded["title_block"] == dict(cells)


def test_drawing_unknown_title_block_style():
    """Given: An unsupported title block style.
    When: Construct the drawing declaration.
    Then: Reject the unknown style before creating a drawing.
    """
    target = ComponentIR("Plate", (Shape3DIR(BoxIR(40, 20, 10)),))
    with pytest.raises(ForgeError, match="Unknown title block style"):
        DrawingIR(target, "Plate drawing", title_block_style="unknown")
