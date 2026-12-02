import pytest

from forge import ForgeError
from forge.backend.solidcraft.hole_entry import entry_rays, validate_entry


def test_native_entry_requires_observed_face_interior():
    point = (10, 4, 5)
    face = {"index": 2, "name": "observed-top", "plane_normal": [0, 0, 1]}
    topology = {"body": "Plate", "faces": [face]}
    hit = {"body": "Plate", "face": 2, "point": list(point)}
    picks = {"frame": "rays", "hits": [hit, None, None, None, None, None]}
    assert len(entry_rays(point)) == 6
    validate_entry("Plate", point, picks, topology)
    hit["edge"] = 0
    with pytest.raises(ForgeError, match="ambiguous"):
        validate_entry("Plate", point, picks, topology)


def test_native_entry_rejects_missing_actual_intersection():
    point = (10, 4, 5)
    topology = {"body": "Plate", "faces": []}
    picks = {"frame": "rays", "hits": [None] * 6}
    with pytest.raises(ForgeError) as caught:
        validate_entry("Plate", point, picks, topology)
    assert caught.value.code == "HOLE_ENTRY_NOT_FOUND"
