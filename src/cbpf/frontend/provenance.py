"""Read authored contour definitions through the shared operation history."""

from cbpf.ir.operations.profile import contour_definition
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import Shape2DIR, SketchIR


def contours(shape: Shape3DIR) -> tuple[Shape2DIR, ...]:
    """Resolve all original profile sources without guessing their identities."""
    path = shape.operations.source_path("profile", include_definition=True)
    if not path:
        return ()
    result: list[Shape2DIR] = []
    for source in path[-1].producer.operands().by_role("profile"):
        if isinstance(source, SketchIR):
            result.extend(
                item for item in source.entities if contour_definition(item) is not None
            )
        elif isinstance(source, Shape2DIR) and contour_definition(source) is not None:
            result.append(source)
    return tuple(result)
