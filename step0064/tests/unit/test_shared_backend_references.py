import pytest

from forge import Box, Faces, ForgeError
from forge.backend.references import ObservedFace, select_planar_face


def test_planar_policy_has_no_native_handle_assumptions():
    reference = Box(1, 2, 3).face(Faces.TOP)
    candidates = [
        ObservedFace(("face", 8), None),
        ObservedFace(("face", 9), (0, 0, -1)),
        ObservedFace(("face", 10), (0, 0, 1)),
    ]
    assert select_planar_face(reference, 27, candidates) is candidates[2]


@pytest.mark.parametrize(
    ("normals", "code"),
    [
        ([], "FACE_NOT_FOUND"),
        ([(0, 0, 1), (0, 0, 1)], "AMBIGUOUS_FACE"),
        ([(0, 0, 2)], "BACKEND_INVALID_RESPONSE"),
    ],
)
def test_shared_policy_fails_closed(normals, code):
    reference = Box(1, 2, 3).face(Faces.TOP)
    candidates = [ObservedFace(i, normal) for i, normal in enumerate(normals)]
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", candidates)
    assert caught.value.code == code
