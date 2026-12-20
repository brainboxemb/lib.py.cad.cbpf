"""Equivalent existing pattern quantities across the three neutral domains."""

import pytest

from cbpf.ir import (
    BodyPatternIR,
    BoxIR,
    Circle2DIR,
    ComponentIR,
    ModelIR,
    OccurrencePatternIR,
    Shape3DIR,
    SketchIR,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.pattern_quantities import linear_row
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.scalar import BinaryIR, LiteralIR
from cbpf.ir.sketch_pattern import (
    CircularPatternIR,
    LocalSourceIR,
    RectangularPatternIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
@pytest.mark.parametrize("count", [1, 2, 500])
def test_original_inclusive_count_is_shared(domain, count):
    """Given: A literal original-inclusive row in each domain.
    When: Author one, two or the maximum 500 instances.
    Then: Preserve the authored count and pitch.
    """
    row = _row(domain, count, 15)
    data = row.to_dict(0) if domain == "occurrence" else row.to_dict()
    assert data["counts" if domain == "shape" else "count"] == (
        [count] if domain == "shape" else count
    )
    assert data["spacing"] == ([15] if domain == "shape" else 15)


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
@pytest.mark.parametrize("count", [True, 0, -1, 1.5, 501, float("nan"), float("inf")])
def test_invalid_count_is_rejected_in_each_domain(domain, count):
    """Given: An invalid original-inclusive count.
    When: Construct any of the three direct IR rows.
    Then: Reject with its existing domain diagnostic.
    """
    with pytest.raises(ForgeError) as caught:
        _row(domain, count, 15)
    if domain == "occurrence" and count not in (1.5, 501):
        assert caught.value.code == "INVALID_DIMENSION"
        assert caught.value.details["dimension"] == "count"
    else:
        assert (
            caught.value.code
            == {
                "shape": "INVALID_SHAPE_PATTERN",
                "sketch": "INVALID_SKETCH_PATTERN",
                "occurrence": "INVALID_OCCURRENCE_PATTERN",
            }[domain]
        )


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
@pytest.mark.parametrize("pitch", [True, 0, float("nan"), float("inf")])
def test_invalid_pitch_is_rejected_in_each_domain(domain, pitch):
    """Given: A nonphysical scalar pitch.
    When: Construct a row in any domain.
    Then: Reject rather than lower it to a command.
    """
    with pytest.raises(ForgeError) as caught:
        _row(domain, 3, pitch)
    if domain == "occurrence":
        assert caught.value.code == "INVALID_DIMENSION"
        assert caught.value.details["dimension"] == "spacing"
        if type(pitch) is not bool:
            assert "finite and nonzero" in str(caught.value)


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
@pytest.mark.parametrize("symbolic", [False, True])
def test_signed_pitch_is_shared(domain, symbolic):
    """Given: A negative literal or named pitch.
    When: Construct any of the three equivalent rows.
    Then: Preserve the signed value or exact expression.
    """
    pitch = ParameterIR("pitch_mm", LiteralIR(-15), "mm") if symbolic else -15
    row = _row(domain, 3, pitch)
    actual = row.spacing[0] if domain == "shape" else row.spacing
    if symbolic:
        assert actual is pitch
    else:
        assert actual == -15


@pytest.mark.parametrize("domain", ["shape", "sketch"])
def test_grid_limit_and_circular_minimum_are_preserved(domain):
    """Given: Equivalent rectangular and angular quantity contracts.
    When: Author the grid limit, an oversized grid and count-one circle.
    Then: Accept exactly the grid limit and refuse both invalid quantities.
    """
    assert _row(domain, 25, 15, count2=20) is not None
    with pytest.raises(ForgeError):
        _row(domain, 25, 15, count2=21)
    with pytest.raises(ForgeError):
        if domain == "shape":
            BodyPatternIR(Shape3DIR(BoxIR(6, 4, 4)), "circular", (1,), (), (0, 0, 1))
        else:
            CircularPatternIR(
                LocalSourceIR("entity", 0), 1, (0, 0), 180, "start", False
            )


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
def test_expression_errors_keep_their_own_diagnostic(domain):
    """Given: A division-by-zero count expression.
    When: Validate any of the three rows.
    Then: Keep the scalar error rather than replace it with a pattern error.
    """
    count = BinaryIR("/", LiteralIR(1), LiteralIR(0))
    with pytest.raises(ForgeError) as caught:
        _row(domain, count, 15)
    assert caught.value.code == "SCALAR_DIVISION_BY_ZERO"


@pytest.mark.parametrize("domain", ["shape", "sketch", "occurrence"])
@pytest.mark.parametrize("sign", [1, -1])
def test_symbolic_quantities_preserve_units_and_identity(domain, sign):
    """Given: One named count and pitch authored in centimeters.
    When: Author each existing row.
    Then: Preserve expression identities, serialized values and unit roles.
    """
    count = ParameterIR("count_count", LiteralIR(3), "")
    pitch = ParameterIR("pitch_cm", LiteralIR(sign * 1.5), "cm")
    row = _row(domain, count, pitch)
    if domain == "shape":
        assert row.counts[0] is count and row.spacing[0] is pitch
        model = ModelIR((Shape3DIR(row),))
        data = row.to_dict()
        assert data["counts"] == [count.to_dict()]
        assert data["spacing"] == [pitch.to_dict()]
    else:
        assert row.count is count and row.spacing is pitch
        if domain == "sketch":
            model = ModelIR((SketchIR("Row", Plane.XY, (Circle2DIR(4),), (row,)),))
            data = row.to_dict()
        else:
            model = ModelIR((row.source, row))
            data = row.to_dict(0)
        assert data["count"] == count.to_dict()
        assert data["spacing"] == pitch.to_dict()
    assert {p.name: (p.unit, p.evaluate()) for p in model.parameters} == {
        "count_count": ("", 3),
        "pitch_cm": ("cm", sign * 15),
    }


@pytest.mark.parametrize(
    "counts, pitch, pitch2, reverse2, seed, omitted",
    [
        ((4, 3), -12, None, False, (3, 2), (0, 0)),
        ((4, 3), -12, 8, False, (3, 0), (0, 2)),
        ((4, 3), 12, -8, False, (0, 2), (3, 0)),
        ((4, 3), -12, 8, True, (3, 2), (0, 0)),
        ((1, 3), -12, 8, False, (0, 0), (0, 2)),
    ],
)
def test_signed_sketch_seed_is_not_an_omission_but_can_be_selected(
    counts, pitch, pitch2, reverse2, seed, omitted
):
    """Given: A mixed or inherited signed grid and its physical original.
    When: Omit or select the original through the existing neutral operations.
    Then: Reject omission and allow profile selection of the same original.
    """

    def row(suppress=()):
        return RectangularPatternIR(
            LocalSourceIR("entity", 0),
            counts[0],
            pitch,
            counts[1],
            pitch2,
            (1, 0),
            None,
            "start",
            "start",
            False,
            reverse2,
            suppress=suppress,
        )

    with pytest.raises(ForgeError, match="original seed") as caught:
        row((seed,))
    assert caught.value.code == "INVALID_SKETCH_PATTERN"
    assert caught.value.phase == "model_definition"
    sketch = SketchIR("Grid", Plane.XY, (Circle2DIR(4),), (row((omitted,)),))
    selection = PatternProfileSelectionIR(0, (seed,))
    assert selection.selected_indices(sketch) == (seed,)
    with pytest.raises(ForgeError, match="suppressed grid position") as caught:
        PatternProfileSelectionIR(0, (omitted,)).selected_indices(sketch)
    assert caught.value.code == "INVALID_PROFILE_SELECTION"


def _row(domain, count, spacing, *, count2=None):
    if domain == "shape":
        pitches = (spacing,) if count2 is None else (spacing, spacing)
        return BodyPatternIR(
            Shape3DIR(BoxIR(6, 4, 4)),
            "linear" if count2 is None else "rectangular",
            (count,) if count2 is None else (count, count2),
            pitches,
            (1, 0, 0),
            direction2=None if count2 is None else (0, 1, 0),
            alignment=("start",) if count2 is None else ("start", "start"),
            reversed=(False,) if count2 is None else (False, False),
        )
    if domain == "sketch":
        return RectangularPatternIR(
            LocalSourceIR("entity", 0),
            count,
            spacing,
            1 if count2 is None else count2,
            None if count2 is None else spacing,
            (1, 0),
            None if count2 is None else (0, 1),
            "start",
            "start",
            False,
            False,
        )
    part = ComponentIR("Part", (Shape3DIR(BoxIR(6, 4, 4)),))
    return OccurrencePatternIR(part, count, spacing, (1, 0, 0))


@pytest.mark.parametrize(
    "count,spacing,extent,gaps,end,alignment,reverse,stations,pitch",
    [
        (4, 30, None, None, False, "start", False, (0, 30, 60, 90), 30),
        (4, -30, None, None, False, "center", True, (0, 30, -30, 60), -30),
        (4, None, 90, None, False, "start", False, (0, 30, 60, 90), 30),
        (1, None, 90, None, False, "end", True, (0,), 0),
        (5, None, None, (10, 20, 30), False, "start", False, (0, 10, 30, 60, 70), None),
        (
            5,
            None,
            None,
            (10, 20, 30),
            False,
            "center",
            True,
            (0, -10, 10, -30, 30),
            None,
        ),
        (None, 30, 80, None, False, "start", False, (0, 30, 60), None),
        (None, 30, 80, None, True, "end", False, (0, -30, -60, -80), None),
        (None, 30, 80, None, True, "center", True, (0, -30, 30, -40, 40), None),
        (
            None,
            10.1,
            30.3 - 1e-10,
            None,
            True,
            "start",
            False,
            (0, 10.1, 20.2, 30.3),
            None,
        ),
    ],
)
def test_initial_linear_row_stations(
    count, spacing, extent, gaps, end, alignment, reverse, stations, pitch
):
    """Given: Each distance choice and a literal independent station oracle.
    When: Evaluate the initial original-first row.
    Then: Preserve logical order and return pitch only for uniform modes.
    """
    offsets, actual_pitch = linear_row(
        count, spacing, extent, gaps, end, alignment, reverse, code="INVALID_ROW"
    )
    assert offsets == pytest.approx(stations)
    assert actual_pitch == pitch


@pytest.mark.parametrize(
    "count,spacing,extent,gaps,end,alignment",
    [
        (None, 30, None, None, False, "start"),
        (None, None, 90, None, False, "start"),
        (4, 30, 90, None, False, "start"),
        (4, None, None, (), False, "start"),
        (1, None, None, (10, 0), False, "start"),
        (4, 10, None, (10,), False, "start"),
        (4, None, None, (10,), True, "start"),
        (None, -10, 80, None, False, "start"),
        (None, 30, 20, None, False, "start"),
        (None, 30, 40, None, False, "center"),
        (None, 1, 500, None, False, "start"),
        (None, 1, 499.5, None, True, "start"),
        (None, 10, 80, None, 1, "start"),
    ],
)
def test_invalid_initial_linear_row(count, spacing, extent, gaps, end, alignment):
    """Given: Invalid distances, a conflicting mode or excessive cardinality.
    When: Evaluate the initial row.
    Then: Refuse the definition with the consuming domain diagnostic.
    """
    with pytest.raises(ForgeError) as caught:
        linear_row(
            count, spacing, extent, gaps, end, alignment, False, code="INVALID_ROW"
        )
    assert caught.value.code == "INVALID_ROW"
    assert caught.value.phase == "model_definition"


def test_initial_linear_row_symbolic_distances():
    """Given: Symbolic count, gap and extent with independent initial values.
    When: Evaluate cyclic and derived stations.
    Then: Use physical lengths without replacing the authored parameters.
    """
    count = ParameterIR("count_count", LiteralIR(5), "")
    gap = ParameterIR("gap_cm", LiteralIR(1), "cm")
    extent = ParameterIR("extent_mm", LiteralIR(25), "mm")
    cyclic, _ = linear_row(
        count, None, None, (gap, 20, 30), False, "start", False, code="INVALID_ROW"
    )
    derived, _ = linear_row(
        None, gap, extent, None, True, "start", False, code="INVALID_ROW"
    )
    assert cyclic == (0, 10, 30, 60, 70)
    assert derived == (0, 10, 20, 25)
    assert count.evaluate() == 5
    assert gap.evaluate() == 10
    assert extent.evaluate() == 25
