"""Translate neutral pattern alignment to SolidCraft's native vocabulary."""


def native_alignment(alignment: str) -> str:
    """Map original placement without changing direction or spacing."""
    return {"start": "right", "center": "center", "end": "left"}[alignment]


def native_grid_skips(
    shape: tuple[int, int],
    alignment: tuple[str, ...],
    reversed: tuple[bool, ...],
    suppress: tuple[tuple[int, int], ...],
) -> list[int]:
    """Convert physical grid indices to original-inclusive SolidCraft slots."""
    first, second = (
        _axis_slots(n, align, reverse)
        for n, align, reverse in zip(shape, alignment, reversed, strict=True)
    )
    return sorted(1 + first[i] * shape[1] + second[j] for i, j in suppress)


def _axis_slots(count: int, alignment: str, reversed: bool) -> tuple[int, ...]:
    """Match SolidCraft PatternAlignment::multiplier, original slot zero."""
    if alignment == "center":
        offsets = [
            (i + 1) // 2 if i % 2 else -(i // 2) for i in range(count)
        ]
    else:
        sign = 1 if alignment == "start" else -1
        offsets = [sign * i for i in range(count)]
    if reversed:
        offsets = [-offset for offset in offsets]
    return tuple(sorted(range(count), key=lambda slot: offsets[slot]))
