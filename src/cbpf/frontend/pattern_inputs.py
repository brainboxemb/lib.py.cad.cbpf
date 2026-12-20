"""Shared conversion of public rectangular pattern direction arguments."""

from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.scalar import ScalarIR
from cbpf.shared.diagnostics import ForgeError

ScalarPair = tuple[Scalar | None, Scalar | None]
DimensionPair = tuple[float | ScalarIR | None, float | ScalarIR | None]
GapPair = tuple[
    tuple[float | ScalarIR, ...] | None, tuple[float | ScalarIR, ...] | None
]


def rectangular_inputs(
    count: ScalarPair | None,
    spacing: Scalar | ScalarPair | None,
    extent: ScalarPair | None,
    spacing_list: tuple[list[Scalar] | None, list[Scalar] | None] | None,
    copy_at_end: bool | tuple[bool, bool],
    *,
    code: str,
) -> tuple[DimensionPair, DimensionPair, DimensionPair, GapPair, tuple[bool, bool]]:
    """Normalize pairs without introducing generated parameters or distances."""
    pitches = spacing if isinstance(spacing, tuple) else (spacing, spacing)
    ends = copy_at_end if isinstance(copy_at_end, tuple) else (copy_at_end, copy_at_end)
    for name, value in (
        ("count", count),
        ("spacing", pitches),
        ("extent", extent),
        ("spacing_list", spacing_list),
        ("copy_at_end", ends),
    ):
        if value is not None and (not isinstance(value, tuple) or len(value) != 2):
            raise ForgeError(
                code, f"Expected two values for {name}.", "model_definition"
            )
    counts = (None, None) if count is None else count
    extents = (None, None) if extent is None else extent
    gaps = (None, None) if spacing_list is None else spacing_list
    if any(type(value) is not bool for value in ends):
        raise ForgeError(code, "Copy at end must be boolean.", "model_definition")
    if any(value is not None and not isinstance(value, list) for value in gaps):
        raise ForgeError(
            code, "Expected a spacing list per direction.", "model_definition"
        )
    for pitch, span, gap in zip(pitches, extents, gaps, strict=True):
        if pitch is None and span is None and gap is None:
            raise ForgeError(
                code, "Specify a distance for each direction.", "model_definition"
            )
    return (
        _dimensions(counts),
        _dimensions(pitches),
        _dimensions(extents),
        (
            None if gaps[0] is None else tuple(dimension_value(v) for v in gaps[0]),
            None if gaps[1] is None else tuple(dimension_value(v) for v in gaps[1]),
        ),
        ends,
    )


def _dimensions(values: ScalarPair) -> DimensionPair:
    first, second = values
    return (
        None if first is None else dimension_value(first),
        None if second is None else dimension_value(second),
    )
