"""Pure backend validation of observed absolute hole entry."""

import pytest

from cbpf.backend.solidcraft.hole_entry import entry_rays, validate_entry
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-DRILL-ENTRY-INTERIOR", id="TEST-DRILL-ENTRY-INTERIOR")
def test_native_entry_requires_observed_face_interior():
    """Given: A unique observed planar face and its actual interior ray hit.
    When: Validate the hit, then supply boundary or incomplete observations.
    Then: Exact interior passes; boundaries and incomplete replies fail.
    """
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
    assert validate_entry("Plate", point, picks, topology) == 2
    for boundary in ({"edge": 0}, {"edge": {"index": 0}}, {"vertex": {"index": 1}}):
        boundary_picks = {"frame": "rays", "hits": [{**hit, **boundary}]}
        with pytest.raises(ForgeError, match="ambiguous"):
            validate_entry("Plate", point, boundary_picks, topology)

    # Desktop world-ray replies can look like an interior hit while omitting
    # exact edge/vertex identities. Neither viewport frame is sufficient.
    for frame in ("window", "model"):
        with pytest.raises(ForgeError) as caught:
            validate_entry("Plate", point, {**picks, "frame": frame}, topology)
        assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    with pytest.raises(ForgeError) as caught:
        validate_entry(
            "Plate", point, {**picks, "warnings": ["body Plate: ray failed"]}, topology
        )
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"


@pytest.mark.verifies("VER-DRILL-ENTRY-MISSING", id="TEST-DRILL-ENTRY-MISSING")
def test_native_entry_rejects_missing_actual_intersection():
    """Given: A candidate plane with no observed intersection.
    When: Validate the requested absolute entry.
    Then: The exact missing-entry diagnostic is raised.
    """
    point = (10, 4, 5)
    topology = {
        "body": "Plate",
        "faces": [{"index": 2, "plane_normal": [0, 0, 1], "point": list(point)}],
    }
    picks = {"frame": "rays", "hits": [None]}
    with pytest.raises(ForgeError) as caught:
        validate_entry("Plate", point, picks, topology)
    assert caught.value.code == "HOLE_ENTRY_NOT_FOUND"


@pytest.mark.verifies("VER-DRILL-ENTRY-RAYS", id="TEST-DRILL-ENTRY-RAYS")
def test_entry_rays_only_use_observed_planes_at_requested_point():
    """Given: Two observed perpendicular planes.
    When: Generate entry rays at one-plane and two-plane points.
    Then: Only incident planes yield candidate rays.
    """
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
