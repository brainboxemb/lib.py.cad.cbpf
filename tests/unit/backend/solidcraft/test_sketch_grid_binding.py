"""SolidCraft observed sketch grid binding, without frontend authoring."""

import pytest

from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.sketch_pattern import LocalSourceIR, RectangularPatternIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.verifies("VER-SKPAT-GRID-BINDING", id="TEST-SKPAT-GRID-BINDING")
def test_grid_binding_uses_observed_positions_not_return_order():
    """Given: A centered neutral circle grid with two omitted corners.
    When: Bind observed circle identities in a different order.
    Then: Resolve the exact original and corner indices and retain omission intent.
    """
    pattern = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        3,
        20,
        3,
        None,
        (1, 0),
        None,
        "center",
        "center",
        False,
        False,
        suppress=((0, 0), (2, 2)),
    )
    grid = translate_pattern(pattern).grid
    assert grid is not None
    assert grid.suppress == ((0, 0), (2, 2))
    records = [
        {"id": f"c{i}{j}", "type": "circle", "center_at": [i * 20, j * 20]}
        for i in (0, 1, -1)
        for j in (0, 1, -1)
    ]
    ids = tuple(record["id"] for record in reversed(records))
    mapping = grid.resolve("c00", ids, {"curves": records})
    assert mapping[0, 0] == "c-1-1"
    assert mapping[2, 2] == "c11"
    assert mapping[1, 1] == "c00"


@pytest.mark.parametrize("axis", [0, 1], ids=["first-axis", "second-axis"])
def test_nonuniform_grid_refuses_ambiguous_station_binding(axis):
    """Given: Two stations within observation tolerance on either grid axis.
    When: Translate the neutral row and bind the observed circle identities.
    Then: Reject ambiguous positions instead of choosing the first match.
    """
    gap = 0.0000005
    pattern = RectangularPatternIR(
        LocalSourceIR("entity", 0),
        2 if axis == 0 else 1,
        None if axis == 0 else 10,
        1 if axis == 0 else 2,
        None,
        (1, 0),
        None if axis == 0 else (0, 1),
        "start",
        "start",
        False,
        False,
        spacing_list=(gap,) if axis == 0 else None,
        spacing_list2=(gap,) if axis == 1 else None,
    )
    grid = translate_pattern(pattern).grid
    assert grid is not None
    position = [gap, 0] if axis == 0 else [0, gap]
    curves = [
        {"id": "seed", "type": "circle", "center_at": [0, 0]},
        {"id": "copy", "type": "circle", "center_at": position},
    ]
    with pytest.raises(ForgeError, match="one authored station") as caught:
        grid.resolve("seed", ("seed", "copy"), {"curves": curves})
    assert caught.value.code == "BACKEND_PATTERN_GRID_MISMATCH"
