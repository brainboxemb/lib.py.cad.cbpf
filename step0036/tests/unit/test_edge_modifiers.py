"""Selector and modifier contracts independent of the CAD engine."""

import pytest

from forge import Box, Edges, Faces, ForgeError
from forge.backend.solidcraft.edges import select_edges


def test_fillet_preserves_source_and_selection():
    source = Box(80, 50, 15, name="Plate")
    result = source.fillet(2, edges=Edges.from_faces(Faces.TOP)).to_ir().to_dict()
    assert result["name"] == "Plate"
    assert result["geometry"]["edges"]["faces"] == ["top"]
    assert result["geometry"]["source"] == source.to_ir().to_dict()


@pytest.mark.parametrize("radius", [0, -1, float("nan"), True])
def test_invalid_radius(radius):
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(radius)


def test_empty_selection_rejected():
    with pytest.raises(ForgeError):
        Box(80, 50, 15).fillet(2, edges=[])


def test_select_edges_excludes_seams_and_includes_hole_rim():
    faces = [
        {"name": "top", "exact": True, "plane_normal": [0, 0, 1]},
        {"name": "x", "exact": True, "plane_normal": [1, 0, 0]},
        {"name": "y", "exact": True, "plane_normal": [0, 1, 0]},
        {"name": "hole", "exact": True, "plane_normal": None},
    ]
    edges = [
        {"index": 5, "name": "x|y", "start": [1, 1, 0], "end": [1, 1, 10], "length": 10},
        {"index": 6, "name": "hole", "start": [0, 0, 0], "end": [0, 0, 10], "length": 10},
        {"index": 7, "name": "top|hole"},
        {"index": 8, "name": "top|x"},
    ]
    assert select_edges(Edges.VERTICAL, edges, faces) == (5,)
    assert select_edges(Edges.from_faces(Faces.TOP), edges, faces) == (7, 8)
    with pytest.raises(ForgeError):
        select_edges(Edges.from_faces(Faces.BOTTOM), edges, faces)
