"""Connect public face references to backend-independent observed face selection."""

import pytest

from cbpf import (
    Axis,
    Box,
    Cylinder,
    Faces,
    ForgeError,
    Hole,
    Plane,
    Rectangle2D,
    Sketch,
)
from cbpf.backend.core.references import ObservedFace, select_planar_face


def test_planar_policy_has_no_native_handle_assumptions():
    """Given: A public top face and opaque tuple handles for three observations.
    When: Resolve the planar reference against the observed faces.
    Then: Select only the face with the positive Z normal.
    """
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
    """Given: Missing, ambiguous or invalid observed normals for a top face.
    When: Resolve the public reference.
    Then: Raise the stated diagnostic instead of choosing a fallback.
    """
    reference = Box(1, 2, 3).face(Faces.TOP)
    candidates = [ObservedFace(i, normal) for i, normal in enumerate(normals)]
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", candidates)
    assert caught.value.code == code


@pytest.mark.parametrize("distance", [-5, 5])
@pytest.mark.parametrize("selector", [Faces.TOP, Faces.BOTTOM])
def test_signed_extrusion_cap_selection_uses_observed_normal(distance, selector):
    """Given: A signed XY extrusion and a hole attached to its top or bottom.
    When: Resolve the retained local face against observed cap normals.
    Then: The chosen handle agrees with the requested physical cap.
    """
    with Sketch("Profile", plane=Plane.XY) as sketch:
        Rectangle2D(60, 40)
    body = sketch.extrude(distance)
    datum = body.top if selector is Faces.TOP else body.bottom
    hole = body + Hole(d=6).on(datum)
    reference = hole.to_ir().geometry.face
    assert reference.local
    low, high = min(0, distance), max(0, distance)
    candidates = [
        ObservedFace("side", (1, 0, 0)),
        ObservedFace("bottom", (0, 0, -1), (12, 3, low)),
        ObservedFace("top", (0, 0, 1), (-4, 8, high)),
    ]
    assert select_planar_face(reference, "body", candidates).handle == selector.value


@pytest.mark.parametrize("selector", [Faces.TOP, Faces.BOTTOM])
@pytest.mark.parametrize("missing", [False, True])
def test_extrusion_cap_fails_closed(selector, missing):
    """Given: A negative extrusion and missing or duplicate matching cap faces.
    When: Resolve the hole's retained face reference.
    Then: FACE_NOT_FOUND or AMBIGUOUS_FACE is reported as appropriate.
    """
    with Sketch("Profile", plane=Plane.XY) as sketch:
        Rectangle2D(60, 40)
    body = sketch.extrude(-5)
    datum = body.top if selector is Faces.TOP else body.bottom
    reference = (body + Hole(d=6).on(datum)).to_ir().geometry.face
    normal = (0, 0, 1) if selector is Faces.TOP else (0, 0, -1)
    candidates = (
        []
        if missing
        else [
            ObservedFace("first", normal, (0, 0, 0)),
            ObservedFace("second", normal, (10, 0, 0)),
        ]
    )
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", candidates)
    assert caught.value.code == ("FACE_NOT_FOUND" if missing else "AMBIGUOUS_FACE")


def test_non_xy_local_extrusion_remains_unqualified():
    """Given: An XZ extrusion with a local top reference and explicit front face.
    When: Resolve each reference against the observed topology.
    Then: The unsupported local reference fails; the explicit front succeeds.
    """
    with Sketch("Profile", plane=Plane.XZ) as sketch:
        Rectangle2D(60, 40)
    body = sketch.extrude(5)
    reference = (body + Hole(d=6).on(body.top)).to_ir().geometry.face
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", [])
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    explicit = body.face(Faces.FRONT)
    candidates = [ObservedFace("front", (0, -1, 0))]
    assert select_planar_face(explicit, "body", candidates) is candidates[0]


@pytest.mark.verifies("VER-SHAPE-TOP-PROJECTION", id="TEST-SHAPE-TOP-PROJECTION")
def test_local_top_projects_actual_plane_points_and_explicit_face_stays_strict():
    """Given: A rotated owner and two matching observed plane normals.
    When: Resolve its local top and an explicit right face.
    Then: Local top selects the highest plane; explicit right is ambiguous.
    """
    owner = Cylinder(d=20, h=10, axis=Axis.X) + Box(5, 5, 5)
    reference = Hole(d=3).on(owner.top).face
    candidates = [
        ObservedFace("low", (1, 0, 0), (5, 0, 100)),
        ObservedFace("high", (1, 0, 0), (12, 0, -100)),
        ObservedFace("other", (0, 0, 1), (100, 0, 50)),
    ]
    assert select_planar_face(reference, "body", candidates).handle == "high"
    explicit = owner.face(Faces.RIGHT)
    with pytest.raises(ForgeError) as caught:
        select_planar_face(explicit, "body", candidates)
    assert caught.value.code == "AMBIGUOUS_FACE"


@pytest.mark.parametrize(
    ("point", "code"),
    [(None, "FACE_PICK_UNAVAILABLE"), ((0, 0, 10), "AMBIGUOUS_FACE")],
)
def test_composite_top_fails_closed(point, code):
    """Given: Two candidate top faces with missing or tied projected heights.
    When: Resolve the composite local top against the observations.
    Then: Raise the exact unavailable or ambiguity diagnostic.
    """
    owner = Box(30, 30, 10) + Box(10, 10, 5)
    reference = Hole(d=3).on(owner.top).face
    candidates = [
        ObservedFace(1, (0, 0, 1), (0, 0, 10)),
        ObservedFace(2, (0, 0, 1), point),
    ]
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", candidates)
    assert caught.value.code == code
