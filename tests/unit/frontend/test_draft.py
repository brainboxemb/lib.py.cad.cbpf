"""Public Draft intent and validation without a CAD system."""

import pytest

from cbpf import (
    Axis,
    Box,
    Direction,
    Edges,
    Faces,
    ForgeError,
    Parameter,
    Plane,
    Polygon2D,
    Sketch,
    Vector,
)
from cbpf.ir import DraftIR, ModelIR


@pytest.mark.verifies("VER-DRAFT-INTENT", id="TEST-DRAFT-INTENT")
def test_draft_retains_angle_and_neutral_plane():
    """Given: A box, angle parameter and translated plane parameter.
    When: Author Draft with the reversed pull direction.
    Then: The receiver and both typed scalar dependencies are preserved.
    """
    source = Box(20, 12, 6)
    result = source.draft(
        Parameter("draft_deg", 5),
        faces=(Faces.FRONT, Faces.BACK),
        neutral_plane=Plane.YZ.move(x=Parameter("neutral_mm", -10)),
        pull=-Axis.X,
    )
    intent = result.to_ir().geometry
    assert isinstance(intent, DraftIR)
    assert intent.source is source.to_ir()
    assert intent.faces == (Faces.FRONT, Faces.BACK)
    assert intent.pull == (-1, 0, 0)
    model = ModelIR((result.to_ir(),))
    assert {p.name: p.unit for p in model.parameters} == {
        "draft_deg": "deg",
        "neutral_mm": "mm",
    }


@pytest.mark.parametrize(
    "angle,faces,plane,pull",
    [
        (0, Faces.FRONT, Plane.YZ, None),
        (90, Faces.FRONT, Plane.YZ, None),
        (-90, Faces.FRONT, Plane.YZ, None),
        (True, Faces.FRONT, Plane.YZ, None),
        (float("nan"), Faces.FRONT, Plane.YZ, None),
        (5, (), Plane.YZ, None),
        (5, (Faces.FRONT, Faces.FRONT), Plane.YZ, None),
        (5, Faces.INNER_FRONT, Plane.YZ, None),
        (5, "front", Plane.YZ, None),
        (5, Faces.FRONT, Plane.YZ.rotate(z=10), None),
        (5, Faces.FRONT, Plane.YZ, Axis.Y),
        (5, Faces.FRONT, Plane.YZ, Vector(0, 0, 0)),
    ],
)
@pytest.mark.verifies("VER-DRAFT-INVALID", id="TEST-DRAFT-INVALID")
def test_invalid_draft(angle, faces, plane, pull):
    """Given: An invalid Draft angle, face, plane or pull direction.
    When: Construct the public operation.
    Then: ForgeError prevents invalid authored intent.
    """
    with pytest.raises(ForgeError):
        Box(20, 12, 6).draft(angle, faces=faces, neutral_plane=plane, pull=pull)


@pytest.mark.verifies("VER-DRAFT-PROFILE-INTENT", id="TEST-DRAFT-PROFILE-INTENT")
def test_draft_profile_references_preserve_exact_source_and_serialization():
    """Given: A named contour in an offset sketch and its extrusion.
    When: Draft two straight flanks using original segment references.
    Then: Preserve the receiver, names, angle and plane in neutral intent.
    """
    with Sketch("Section", plane=Plane.YZ, offset=24) as section:
        profile = Polygon2D(
            [
                ("base", (-6, 0)),
                ("right", (6, 0)),
                ("top", (3, 6)),
                ("left", (-3, 6)),
            ]
        )
    body = section.extrude(Parameter("length_mm", 12), dir=Direction.NEGATIVE)
    result = body.draft(
        Parameter("draft_deg", -5),
        faces=(profile.segments["left"], body.segments["right"]),
        neutral_plane=Plane.YZ.move(x=Parameter("neutral_mm", 24)),
        pull=-Axis.X,
    )
    intent = result.to_ir().geometry
    assert isinstance(intent, DraftIR)
    assert intent.source is body.to_ir()
    assert intent.faces == ("left", "right")
    assert intent.to_dict()["faces"] == [{"segment": "left"}, {"segment": "right"}]
    assert intent.pull == (-1, 0, 0)
    assert {p.name: p.unit for p in ModelIR((result.to_ir(),)).parameters} == {
        "length_mm": "mm",
        "draft_deg": "deg",
        "neutral_mm": "mm",
    }


@pytest.mark.verifies("VER-DRAFT-PROFILE-INVALID", id="TEST-DRAFT-PROFILE-INVALID")
@pytest.mark.parametrize(
    "fault", ["foreign", "duplicate", "vertex", "raw", "history", "rounded", "both"]
)
def test_draft_invalid_profile_references(fault):
    """Given: One contour with named segments and an independent equal contour.
    When: Request a foreign, duplicate, raw or unsupported named selection.
    Then: Reject it before the backend can select a different face.
    """
    points = [("a", (0, 0)), ("b", (20, 0)), ("c", (20, 10)), ("d", (0, 10))]
    profile = Polygon2D(points)
    body = profile.extrude(10)
    reference = body.segments["b"]
    if fault == "foreign":
        selection = Polygon2D(points).segments["b"]
    elif fault == "duplicate":
        selection = (reference, profile.segments["b"])
    elif fault == "vertex":
        selection = body.vertices["b"]
    elif fault == "raw":
        selection = ("b",)
    elif fault == "history":
        body = body.fillet(1, edges=Edges.VERTICAL)
        selection = reference
    elif fault == "rounded":
        body = Polygon2D(
            [("a", (0, 0, 1)), ("b", (20, 0)), ("c", (20, 10)), ("d", (0, 10))]
        ).extrude(10)
        selection = body.segments["b"]
    else:
        body = profile.extrude(10, dir=Direction.BOTH)
        selection = body.segments["b"]
    with pytest.raises(ForgeError) as caught:
        body.draft(5, faces=selection, neutral_plane=Plane.XY)
    assert caught.value.code == "INVALID_DRAFT"
