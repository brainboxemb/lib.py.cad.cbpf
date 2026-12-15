"""Map the authored first-direction distance choice to SolidCraft fields."""

from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.scalar import ScalarIR


def distance_parameters(
    count: float | ScalarIR | None,
    spacing: float | ScalarIR | None,
    extent: float | ScalarIR | None,
    spacing_list: tuple[float | ScalarIR, ...] | None,
    copy_at_end: bool,
    *,
    count_key: str,
    spacing_key: str,
) -> dict[str, object]:
    """Preserve expressions and omit quantities that the modeler derives."""
    params: dict[str, object] = {}
    if count is not None:
        params[count_key] = native_scalar(count, "")
    if spacing is not None:
        params[spacing_key] = native_scalar(spacing)
    if spacing_list is not None:
        params.update(
            distance1="count_list",
            spacing_list1=[native_scalar(gap) for gap in spacing_list],
        )
    elif extent is not None:
        params.update(
            distance1="spacing_extent" if count is None else "count_extent",
            extent1=native_scalar(extent),
        )
        if copy_at_end:
            params["copy_at_end1"] = True
    return params
