"""Public Draft intent and validation without a CAD system."""

import pytest

from cbpf import Axis, Box, Faces, ForgeError, Parameter, Plane, Vector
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
