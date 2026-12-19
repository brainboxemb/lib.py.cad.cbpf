"""Read authored contour definitions through the shared operation history."""

from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import ContourIR, ProfileMoveIR, SketchIR


def contours(shape: Shape3DIR) -> tuple[ContourIR, ...]:
    """Resolve all original profile sources without guessing their identities."""
    path = shape.operations.source_path("profile", include_definition=True)
    if not path:
        return ()
    result: list[ContourIR] = []
    for source in path[-1].producer.operands().by_role("profile"):
        if isinstance(source, SketchIR):
            result.extend(
                item for item in source.entities if isinstance(item, ContourIR)
            )
        else:
            while isinstance(source, ProfileMoveIR):
                source = source.source
            if isinstance(source, ContourIR):
                result.append(source)
    return tuple(result)
