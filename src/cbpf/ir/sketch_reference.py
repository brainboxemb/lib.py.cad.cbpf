"""Owner-local references for authored sketch relationships."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import ArcThroughSegmentIR, ContourIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR, TangentArcSegmentIR
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from cbpf.ir.sketch import SketchEntityIR, SketchIR

ReferenceKind = Literal["curve", "vertex", "center", "origin", "axis_x", "axis_y"]
_DATUMS = ("origin", "axis_x", "axis_y")


@dataclass(frozen=True)
class SketchReferenceIR:
    """Identify authored geometry relative to its containing sketch.

    Entity indices refer to original entities, not generated patterns.
    A geometric reference without an entity refers to the sole open chain.
    Datum references have neither an entity nor a member.
    """

    kind: ReferenceKind
    entity: int | None = None
    member: int | None = None

    def __post_init__(self) -> None:
        """Validate the relative address before inspecting its owner."""
        if self.kind not in ("curve", "vertex", "center", *_DATUMS):
            raise _invalid("Unknown sketch reference kind.")
        for index in (self.entity, self.member):
            if index is not None and (type(index) is not int or index < 0):
                raise _invalid("Expected a nonnegative reference index.")
        if self.kind in _DATUMS and (
            self.entity is not None or self.member is not None
        ):
            raise _invalid("A sketch datum has no entity or member.")

    def to_dict(self) -> dict[str, object]:
        """Serialize the relative address without backend identities."""
        result: dict[str, object] = {"kind": self.kind}
        if self.entity is not None:
            result["entity"] = self.entity
        if self.member is not None:
            result["member"] = self.member
        return result


def sketch_reference(
    sketch: SketchIR,
    source: SketchEntityIR | OpenChainIR | None,
    kind: ReferenceKind,
    member: int | str | None = None,
) -> SketchReferenceIR:
    """Bind the exact owned source, optionally by its authored member name."""
    entity = None
    if source is not None and source is not sketch.open_chain:
        matches = [i for i, item in enumerate(sketch.entities) if item is source]
        if len(matches) != 1:
            raise _invalid("Expected exactly one owned sketch entity.")
        entity = matches[0]
    if (source is None) != (kind in _DATUMS):
        raise _invalid("Expected a sketch datum or an owned geometric source.")
    if isinstance(member, str):
        if isinstance(source, ContourIR):
            elements = source.vertices if kind == "vertex" else source.segments
            names = tuple(item.name for item in elements)
        elif isinstance(source, OpenChainIR) and kind in ("curve", "center"):
            names = tuple(item.name for item in source.segments)
        else:
            raise _invalid("This source has no authored member names.")
        if member not in names:
            raise _invalid("Unknown authored sketch member.")
        member = names.index(member)
    reference = SketchReferenceIR(kind, entity, member)
    resolve_sketch_reference(sketch, reference)
    return reference


def resolve_sketch_reference(
    sketch: SketchIR, reference: SketchReferenceIR
) -> SketchEntityIR | OpenChainIR | None:
    """Validate a relative address against its owner and return the source."""
    if reference.kind in _DATUMS:
        return None
    source: SketchEntityIR | OpenChainIR | None
    if reference.entity is None:
        source = sketch.open_chain
    elif reference.entity < len(sketch.entities):
        source = sketch.entities[reference.entity]
    else:
        raise _invalid("Unknown sketch entity index.")
    member = reference.member
    if isinstance(source, (ContourIR, OpenChainIR)):
        if reference.kind == "vertex":
            count = (
                len(source.vertices)
                if isinstance(source, ContourIR)
                else len(source.points)
            )
            if member is None or member >= count:
                raise _invalid("Unknown sketch vertex index.")
            if (
                isinstance(source, ContourIR)
                and source.vertices[member].radius is not None
            ):
                raise _invalid("A rounded theoretical vertex is not a curve endpoint.")
        else:
            if member is None or member >= len(source.segments):
                raise _invalid("Unknown authored sketch segment index.")
            if reference.kind == "center" and not isinstance(
                source.segments[member], (ArcThroughSegmentIR, TangentArcSegmentIR)
            ):
                raise _invalid("Only an arc segment has a center.")
        return source
    if isinstance(source, (Circle2DIR, Ellipse2DIR)):
        if member is not None or reference.kind not in ("curve", "center"):
            raise _invalid(
                "A closed round curve has no authored vertex or segment index."
            )
        return source
    raise _invalid("Unsupported or absent sketch reference source.")


def endpoint_reference(
    sketch: SketchIR, curve: SketchReferenceIR, *, end: bool
) -> SketchReferenceIR:
    """Normalize adjacent endpoints to their shared authored vertex."""
    source = resolve_sketch_reference(sketch, curve)
    if (
        curve.kind != "curve"
        or not isinstance(source, (ContourIR, OpenChainIR))
        or curve.member is None
        or type(end) is not bool
    ):
        raise _invalid("Expected a connected curve and a start or end choice.")
    member = curve.member + int(end)
    if isinstance(source, ContourIR):
        member %= len(source.vertices)
    reference = SketchReferenceIR("vertex", curve.entity, member)
    resolve_sketch_reference(sketch, reference)
    return reference


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_SKETCH_REFERENCE", message, "model_definition")
