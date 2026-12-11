"""Verify public sketch profile selection intent and validation."""

import pytest

from cbpf import Circle2D, ForgeError, Sketch


@pytest.mark.parametrize(
    ("indices", "exclude"),
    [
        ([], False),
        ([(0, 0), (0, 0)], False),
        ([(3, 0)], False),
        ([(-1, 0)], False),
        ([(True, 0)], False),
        ([(2, 0)], False),
        ([(0, 0), (1, 0)], True),
    ],
    ids=[
        "empty-request",
        "duplicate",
        "out-of-range",
        "negative",
        "boolean-index",
        "suppressed",
        "empty-complement",
    ],
)
@pytest.mark.verifies("VER-PROFSEL-INVALID-GRID", id="TEST-PROFSEL-INVALID-GRID")
def test_invalid_grid_selection(indices, exclude):
    """Given: A three-circle grid with the last generated circle suppressed.
    When: Extrude with an invalid subset or complement.
    Then: Reject the invalid selection before any backend execution.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        grid = sketch.rectangular_pattern(
            seed, count=(3, 1), spacing=20, suppress=[(2, 0)]
        )
    selection = grid.exclude(indices) if exclude else grid.select(indices)
    with pytest.raises(ForgeError):
        sketch.extrude(10, profiles=selection)


@pytest.mark.parametrize(
    "points", [[], [(0, 0), (0, 0)], [(float("nan"), 0)], [(True, 0)]]
)
@pytest.mark.verifies("VER-PROFSEL-INVALID-POINTS", id="TEST-PROFSEL-INVALID-POINTS")
def test_invalid_points(points):
    """Reject invalid point selection coordinates.

    Given: A circle sketch and empty, duplicate, nonfinite or boolean point inputs.
    When: Request an extrusion using each selection.
    Then: ForgeError rejects all four invalid selections.
    """
    with Sketch() as sketch:
        Circle2D(d=8)
    with pytest.raises(ForgeError):
        sketch.extrude(10, profiles=points)


@pytest.mark.verifies("VER-PROFSEL-GRID-INTENT", id="TEST-PROFSEL-GRID-INTENT")
def test_pattern_subset_and_complement():
    """Resolve the requested subset and its complement in a rectangular grid.

    Given: A three-position grid with spacing 20.
    When: Select or exclude the first index.
    Then: The selected tuple contains the first index or the other two indices.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        grid = sketch.rectangular_pattern(seed, count=(3, 1), spacing=20)
    source = sketch.to_ir()
    assert grid.select([(0, 0)])._intent.selected_indices(source) == ((0, 0),)
    assert grid.exclude([(0, 0)])._intent.selected_indices(source) == (
        (1, 0),
        (2, 0),
    )


@pytest.mark.verifies("VER-PROFSEL-FOREIGN-GRID", id="TEST-PROFSEL-FOREIGN-GRID")
def test_other_sketch_is_rejected():
    """Reject selection of a grid owned by another sketch.

    Given: Two sketches, with a rectangular grid owned by the first.
    When: Extrude the second with the first sketch's grid selection.
    Then: ForgeError rejects the foreign selection.
    """
    with Sketch():
        seed = Circle2D(d=8)
        # Pattern source remains owner-local.
    with Sketch() as first:
        seed = Circle2D(d=8)
        grid = first.rectangular_pattern(seed, count=(3, 1), spacing=20)
    with Sketch() as second:
        Circle2D(d=8)
    with pytest.raises(ForgeError):
        second.extrude(10, profiles=grid.select([(0, 0)]))
