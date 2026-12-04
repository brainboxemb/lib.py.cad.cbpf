"""Public sketch profile selection validation without a native runtime."""

import pytest

from forge import Circle2D, ForgeError, Sketch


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
