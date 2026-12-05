"""Backend-only exact floor lineage proof for point-selected plastic support."""

import pytest

from forge.backend.solidcraft.faces import select_face, shell_descendants
from forge.backend.solidcraft.hole_entry import validate_entry
from forge.ir import BoxIR, ShapeIR, ShellIR
from forge.ir.shape import Face
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Faces


@pytest.mark.verifies(
    "VER-SC-PLASTIC-POINT-LINEAGE", id="TEST-SC-PLASTIC-POINT-LINEAGE"
)
def test_plastic_point_selects_exact_coplanar_descendant():
    """Given: Two exact floor descendants and an unrelated coplanar face.
    When: Bind a point using an actual ray face identity.
    Then: Retain the selected descendant without weakening plain Face ambiguity.
    """
    owner = ShapeIR(ShellIR(ShapeIR(BoxIR(80, 50, 30)), 2, (Faces.TOP,)))
    face = Face(owner, Faces.INNER_BOTTOM)
    topology = {
        "body": "Tray",
        "faces": [
            _face(1, "F2:floor#[F3:a]"),
            _face(2, "F2:floor#[F3:b]"),
            _face(3, "F4:unrelated"),
        ],
    }
    candidates = shell_descendants(face, "Tray", topology, "F2:floor")
    assert tuple(item.index for item in candidates) == (1, 2)
    with pytest.raises(ForgeError) as caught:
        select_face(face, "Tray", topology, exact_name="F2:floor")
    assert caught.value.code == "AMBIGUOUS_FACE"
    picked = {
        "frame": "rays",
        "hits": [{"body": "Tray", "point": [10, 5, -13], "face": 2}],
    }
    assert validate_entry("Tray", (10, 5, -13), picked, topology) == 2


@pytest.mark.parametrize(
    "duplicate",
    [False, True],
)
@pytest.mark.verifies(
    "VER-SC-PLASTIC-INVALID-LINEAGE", id="TEST-SC-PLASTIC-INVALID-LINEAGE"
)
def test_invalid_plastic_support(duplicate):
    """Given: Missing or duplicated exact floor identities.
    When: Request the native support candidates.
    Then: Fail explicitly instead of guessing which plane to use.
    """
    owner = ShapeIR(ShellIR(ShapeIR(BoxIR(80, 50, 30)), 2, (Faces.TOP,)))
    face = Face(owner, Faces.INNER_BOTTOM)
    entries = [_face(3, "F4:unrelated")]
    if duplicate:
        entries.extend([_face(1, "F2:floor"), _face(1, "F2:floor")])
    with pytest.raises(ForgeError) as caught:
        shell_descendants(face, "Tray", {"body": "Tray", "faces": entries}, "F2:floor")
    expected = "BACKEND_INVALID_RESPONSE" if duplicate else "FACE_NOT_FOUND"
    assert caught.value.code == expected


def _face(index, name):
    return {
        "index": index,
        "name": name,
        "plane_normal": [0, 0, 1],
        "point": [0, 0, -13],
        "exact": True,
    }
