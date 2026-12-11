"""Direct validation of solid pattern counts, alignment and source identity."""

import pytest

from cbpf import Box, Cylinder, ForgeError, Hole, feature


@pytest.mark.verifies("VER-SOLPAT-FOREIGN-FEATURE", id="TEST-SOLPAT-FOREIGN-FEATURE")
def test_wrong_feature_owner():
    """Given: A named cut on one plate and a separate box.
    When: Pattern the cut on the separate box.
    Then: Reject the unrelated feature.
    """
    plate = Box(200, 80, 10)
    cutter = Cylinder(d=8, h=20)
    with feature("hole") as hole:
        plate = plate - cutter
    with pytest.raises(ForgeError):
        Box(20, 10, 5).linear_pattern(feature=hole, count=4, spacing=30)


@pytest.mark.verifies("VER-SOLPAT-EMPTY-FEATURE", id="TEST-SOLPAT-EMPTY-FEATURE")
def test_empty_feature():
    """Given: A named feature context containing no operation.
    When: Complete the empty context.
    Then: Reject it with ForgeError.
    """
    with pytest.raises(ForgeError):
        with feature("empty"):
            pass


@pytest.mark.parametrize("old", ["left", "right", "invalid"])
@pytest.mark.verifies(
    "VER-SOLPAT-INVALID-ALIGNMENT", id="TEST-SOLPAT-INVALID-ALIGNMENT"
)
def test_old_solid_alignment_is_rejected(old):
    """Given: A box and two obsolete or one invalid alignment value.
    When: Author a linear body pattern.
    Then: Reject each unsupported alignment.
    """
    with pytest.raises(ForgeError):
        Box(10, 6, 4).linear_pattern(count=4, spacing=30, alignment=old)


@pytest.mark.parametrize("count", [0, -1, 1.5, 501])
def test_pattern_count_one_does_not_relax_other_cardinality_checks(count):
    """Given: A body and invalid counts of zero, minus one, 1.5 or 501.
    When: Author a linear pattern and a grid with first count one.
    Then: Both patterns reject every invalid count.
    """
    with pytest.raises(ForgeError):
        Box(10, 6, 4).linear_pattern(count=count, spacing=20)
    with pytest.raises(ForgeError):
        Box(10, 6, 4).rectangular_pattern(count=(1, count), spacing=20)


@pytest.mark.verifies("VER-SOLPAT-INVALID-SOURCES", id="TEST-SOLPAT-INVALID-SOURCES")
def test_unapplied_unrelated_and_multiply_applied_source_are_rejected():
    """Given: Unapplied, unrelated or repeatedly applied cutters and holes.
    When: Select each ambiguous source for a linear feature pattern.
    Then: Reject each selection with the exact single-applied-cut diagnostic.
    """
    plate = Box(100, 60, 10)
    cutter = Cylinder(d=6, h=20)
    for receiver in (plate, Box(100, 60, 10) - Cylinder(d=6, h=20)):
        with pytest.raises(ForgeError, match="exactly one applied cut"):
            receiver.linear_pattern(cutter, count=2, spacing=20)
    applied_twice = (plate - cutter) - cutter
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied_twice.linear_pattern(cutter, count=2, spacing=20)
    hole = Hole(d=6).at(0, 0, 5)
    applied_twice = (plate + hole) + hole
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied_twice.linear_pattern(hole, count=2, spacing=20)


@pytest.mark.parametrize(
    "alignment,reverse,original",
    [
        ("start", False, (0, 0)),
        ("start", True, (3, 2)),
        ("end", False, (3, 2)),
        ("end", True, (0, 0)),
        ("center", False, (1, 1)),
        ("center", True, (2, 1)),
        (("center", "end"), (True, False), (2, 2)),
    ],
)
@pytest.mark.verifies("VER-SOLPAT-OMISSION-INVALID", id="TEST-SOLPAT-OMISSION-INVALID")
def test_feature_grid_cannot_omit_original(alignment, reverse, original):
    """Given: A rectangular applied hole pattern with different original placements.
    When: Omit the physical initial grid index occupied by the original.
    Then: Reject the request during model definition.
    """
    base = Box(120, 100, 8)
    hole = Hole(d=6).on(base.top)
    plate = base + hole
    with pytest.raises(ForgeError, match="original seed") as caught:
        plate.rectangular_pattern(
            hole,
            count=(4, 3),
            spacing=12,
            alignment=alignment,
            reversed=reverse,
            suppress=[original],
        )
    assert caught.value.code == "INVALID_SHAPE_PATTERN"
    assert caught.value.phase == "model_definition"


@pytest.mark.parametrize(
    "indices", [[(1, 1), (1, 1)], [(4, 1)], [(-1, 0)], [(True, 1)]]
)
def test_feature_grid_rejects_invalid_indices(indices):
    """Given: An applied hole on a 4 by 3 grid.
    When: Specify duplicate, outside or non-integer physical indices.
    Then: Reject the invalid omission without creating a pattern.
    """
    base = Box(120, 100, 8)
    hole = Hole(d=6).on(base.top)
    plate = base + hole
    with pytest.raises(ForgeError) as caught:
        plate.rectangular_pattern(hole, count=(4, 3), spacing=12, suppress=indices)
    assert caught.value.code == "INVALID_SHAPE_PATTERN"


def test_whole_body_pattern_omission_is_not_implicit_feature_repetition():
    """Given: A whole-body pattern with no applied operation source.
    When: Request omitted instances.
    Then: Reject the unqualified body-omission scope.
    """
    with pytest.raises(ForgeError, match="rectangular feature pattern"):
        Box(8, 8, 8).rectangular_pattern(
            count=(3, 2), spacing=12, suppress=[(1, 0)]
        )
