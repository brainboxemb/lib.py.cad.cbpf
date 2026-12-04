import pytest

from forge import Anchor, Axis, Box, Cylinder, Edges, Face, Faces, ForgeError, Hole
from forge.backend.solidcraft.faces import select_face
from forge.frontend.authoring import collect_roots


def test_face_is_neutral_and_does_not_consume_root():
    with collect_roots() as roots:
        plate = Box(60, 40, 10)
        face = plate.face(Faces.TOP)
        assert isinstance(face, Face)
        assert face.owner is plate.to_ir()
        assert face.selector is Faces.TOP
        assert list(roots.values()) == [plate]
        assert plate.top.owner is face.owner
    with pytest.raises(ForgeError, match="cardinal Faces"):
        plate.face(Anchor.TOP)


def test_native_pick_is_not_centroid():
    face = Box(60, 40, 10).face(Faces.TOP)
    response = {
        "body": "Observed",
        "faces": [
            {
                "index": 41,
                "plane_normal": [0, 0, 1],
                "point": [10, 5, 5],
                "centroid": [0, 0, 5],
                "exact": True,
            },
            {"index": 23, "plane_normal": None},
        ],
    }
    bound = select_face(face, "Observed", response)
    assert bound.body == "Observed"
    assert bound.index == 41
    assert bound.point == (10, 5, 5)
    assert bound.normal == (0, 0, 1)
    assert bound.exact


@pytest.mark.parametrize(
    ("faces", "code"),
    [
        ([], "FACE_NOT_FOUND"),
        ([{"index": 0, "plane_normal": None}], "FACE_NOT_FOUND"),
        (
            [
                {"index": 0, "plane_normal": [0, 0, 1]},
                {"index": 1, "plane_normal": [0, 0, 1]},
            ],
            "AMBIGUOUS_FACE",
        ),
        (
            [{"index": 0, "plane_normal": [0, 0, 1], "point": None}],
            "FACE_PICK_UNAVAILABLE",
        ),
        ([{"index": 0, "plane_normal": [0, 0, 2]}], "BACKEND_INVALID_RESPONSE"),
    ],
)
def test_face_resolution_failures(faces, code):
    with pytest.raises(ForgeError) as caught:
        select_face(
            Box(1, 2, 3).face(Faces.TOP),
            "Observed",
            {"body": "Observed", "faces": faces},
        )
    assert caught.value.code == code


def test_native_body_identity_required():
    with pytest.raises(ForgeError, match="requested body"):
        select_face(
            Box(1, 2, 3).face(Faces.TOP),
            "Expected",
            {"body": "Wrong", "faces": []},
        )


def test_local_hole_selection_uses_actual_modified_receiver():
    plate = Box(60, 40, 10).fillet(2, edges=Edges.VERTICAL)
    reference = Hole(d=6).on(plate.top).face
    assert reference.owner is plate.to_ir()
    bound = select_face(
        reference,
        "Observed",
        {
            "body": "Observed",
            "faces": [
                {
                    "index": 4,
                    "plane_normal": [0, 0, 1],
                    "point": [10, 5, 5],
                    "exact": True,
                }
            ],
        },
    )
    assert bound.index == 4


def test_local_cylinder_axis_is_not_component_top():
    body = Cylinder(d=10, h=20, axis=Axis.X)
    reference = Hole(d=4).on(body.top).face
    bound = select_face(
        reference,
        "Observed",
        {
            "body": "Observed",
            "faces": [
                {
                    "index": 2,
                    "plane_normal": [1, 0, 0],
                    "point": [10, 0, 0],
                    "exact": True,
                }
            ],
        },
    )
    assert bound.index == 2


def test_unqualified_composite_reference_is_backend_failure():
    body = Box(60, 40, 10) + Box(20, 20, 5).move(z=7.5)
    reference = Hole(d=4).on(body.right).face
    with pytest.raises(ForgeError) as caught:
        select_face(reference, "Observed", {"body": "Observed", "faces": []})
    assert caught.value.phase == "backend_execution"
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
