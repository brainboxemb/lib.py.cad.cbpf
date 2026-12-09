"""Frontend edge modifier IR and argument validation."""

import pytest

from cbpf import FRONT, LEFT, Anchor, Axis, Box, Edges, Faces, ForgeError, Vector


def test_fillet_preserves_source_and_selection():
    """Given: A named plate and a top-face selector.
    When: Author a fillet and serialize its IR.
    Then: Retain the plate name, exact source and selected face.
    """
    source = Box(80, 50, 15, name="Plate")
    result = source.fillet(2, edges=Edges.from_faces(Faces.TOP)).to_ir().to_dict()
    assert result["name"] == "Plate"
    assert result["geometry"]["edges"]["faces"] == ["top"]
    assert result["geometry"]["source"] == source.to_ir().to_dict()


@pytest.mark.parametrize("radius", [0, -1, float("nan"), True])
def test_invalid_radius(radius):
    """Given: A zero, negative, nonfinite or Boolean radius.
    When: Author a fillet.
    Then: Reject the invalid radius.
    """
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(radius)


def test_empty_selection_rejected():
    """Given: An empty edge selection.
    When: Author a fillet.
    Then: Reject the selection.
    """
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(2, edges=[])


def test_consumer_cardinal_pair_and_direction_ir():
    """Given: Cardinal faces, a direction vector and invalid anchors.
    When: Author or validate edge selections.
    Then: Preserve the face pair and normalized direction; reject invalid anchors.
    """
    selection = Box(80, 50, 15).fillet(2, edges=FRONT + LEFT).to_ir().to_dict()
    assert selection["geometry"]["edges"]["kind"] == "pair"
    assert set(selection["geometry"]["edges"]["faces"]) == {"front", "left"}
    assert Edges.parallel(Vector(4, 0, 0)) == Edges.parallel(Axis.X)
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(2, edges=Anchor.TOP)
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(2, edges=Anchor.FRONT_TOP_LEFT)


@pytest.mark.parametrize(
    "options",
    [
        {"distance2": 0},
        {"distance2": -1},
        {"flip": True},
        {"flip": 1, "distance2": 2},
    ],
)
def test_invalid_chamfer_options(options):
    """Given: Invalid asymmetric distance and flip combinations.
    When: Author a chamfer.
    Then: Reject the invalid options.
    """
    with pytest.raises(ForgeError):
        Box(80, 50, 15).chamfer(1, **options)


def test_asymmetric_chamfer_intent():
    """Given: A box and an asymmetric chamfer with a face pair.
    When: Serialize the chamfer IR.
    Then: Preserve both distances, flip and edge selection.
    """
    body = Box(80, 50, 15)
    result = body.chamfer(2, distance2=4, flip=True, edges=FRONT + LEFT)
    geometry = result.to_ir().to_dict()["geometry"]
    assert geometry["kind"] == "chamfer"
    assert geometry["size"] == 2
    assert geometry["distance2"] == 4
    assert geometry["flip"] is True
    assert geometry["edges"]["kind"] == "pair"


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
@pytest.mark.parametrize("value", [1, None, "true"])
def test_tangent_chain_requires_boolean(kind, value):
    """Given: Fillet and chamfer with non-Boolean chain values.
    When: Author each edge modifier.
    Then: Reject every invalid chain value.
    """
    with pytest.raises(ForgeError):
        getattr(Box(80, 50, 15), kind)(1, tangent_chain=value)
