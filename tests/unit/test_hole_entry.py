import pytest

from forge import ForgeError
from forge.backend.solidcraft.hole_entry import entry_rays, validate_entry


def test_native_entry_requires_observed_face_interior():
    point = (10, 4, 5)
    face = {
        "index": 2,
        "name": "observed-top",
        "plane_normal": [0, 0, 1],
        "point": list(point),
    }
    topology = {"body": "Plate", "faces": [face]}
    hit = {"body": "Plate", "face": 2, "point": list(point)}
    picks = {"frame": "rays", "hits": [hit]}
    assert len(entry_rays(point, topology)) == 1
    validate_entry("Plate", point, picks, topology)
    hit["edge"] = 0
    with pytest.raises(ForgeError, match="ambiguous"):
        validate_entry("Plate", point, picks, topology)


def test_native_entry_rejects_missing_actual_intersection():
    point = (10, 4, 5)
    topology = {
        "body": "Plate",
        "faces": [{"index": 2, "plane_normal": [0, 0, 1], "point": list(point)}],
    }
    picks = {"frame": "rays", "hits": [None]}
    with pytest.raises(ForgeError) as caught:
        validate_entry("Plate", point, picks, topology)
    assert caught.value.code == "HOLE_ENTRY_NOT_FOUND"


def test_entry_rays_only_use_observed_planes_at_requested_point():
    topology = {
        "faces": [
            {"plane_normal": [0, 0, 1], "point": [0, 0, 5]},
            {"plane_normal": [1, 0, 0], "point": [30, 0, 0]},
        ]
    }
    assert entry_rays((10, 4, 5), topology) == [
        {"origin": [10, 4, 5.001], "dir": [0, 0, -1]}
    ]
    assert len(entry_rays((30, 4, 5), topology)) == 2
