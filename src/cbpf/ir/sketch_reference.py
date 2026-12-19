"""Owner-local references for authored sketch relationships."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from cbpf.ir.operations.history import (
    OperandCollection,
    OperandReference,
    OperationIR,
)
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.primitives2d.contour import ArcThroughSegmentIR, ContourIR, LineSegmentIR
from cbpf.ir.primitives2d.ellipse import Ellipse2DIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR, TangentArcSegmentIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.plane import Plane

if TYPE_CHECKING:
    from cbpf.ir.geometry import Shape2DIR
    from cbpf.ir.shape import Shape3DIR
    from cbpf.ir.sketch import Entity2DIR, SketchIR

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


@dataclass(frozen=True)
class SketchProjectionIR(OperationIR):
    """One exact original curve of an independently retained source extrusion."""

    source: Shape3DIR
    reference: SketchReferenceIR

    def __post_init__(self) -> None:
        """Refuse source geometry outside the initial one-curve projection scope."""
        from cbpf.ir.extrude import ExtrudeIR
        from cbpf.ir.geometry import Shape2DIR
    from cbpf.ir.shape import Shape3DIR
        from cbpf.ir.sketch import SketchIR

        if (
            not isinstance(self.source, Shape3DIR)
            or not isinstance(self.source.geometry, ExtrudeIR)
            or self.source.position != (0, 0, 0)
            or self.source.geometry.profiles is not None
            or self.source.geometry.through_all
            or self.source.geometry.taper_deg != 0
            or not isinstance(self.source.geometry.source, SketchIR)
        ):
            raise _invalid("Projection requires a direct unshifted sketch extrusion.")
        sketch = self.sketch
        if (
            not isinstance(sketch.plane, Plane)
            or sketch.offset != 0
            or sketch.origin is not None
            or sketch.rotation is not None
            or sketch.patterns
            or sketch.projections
            or sketch.open_chain is not None
            or len(sketch.entities) != 1
            or not isinstance(self.reference, SketchReferenceIR)
            or self.reference.kind != "curve"
        ):
            raise _invalid(
                "Projection requires one original standard-plane curve source."
            )
        self.curve_kind()

    @property
    def sketch(self) -> SketchIR:
        """Return the exact source extrusion's authored sketch."""
        from cbpf.ir.extrude import ExtrudeIR
        from cbpf.ir.sketch import SketchIR

        assert isinstance(self.source.geometry, ExtrudeIR)
        assert isinstance(self.source.geometry.source, SketchIR)
        return self.source.geometry.source

    def curve_kind(self) -> Literal["line", "circle"]:
        """Identify the supported original curve family without a geometry guess."""
        sketch = self.sketch
        curve = resolve_sketch_curve(sketch, self.reference)
        if isinstance(curve, Circle2DIR):
            return "circle"
        if isinstance(curve, LineSegmentIR):
            entity = resolve_sketch_reference(sketch, self.reference)
            if isinstance(entity, ContourIR) and not any(
                vertex.radius is not None for vertex in entity.vertices
            ):
                return "line"
        raise _invalid(
            "Projection requires an original circle or straight contour member."
        )

    def operands(self) -> OperandCollection:
        """Expose the original source shape and exact source-local curve address."""
        return OperandCollection(
            (
                OperandReference("source", self.source),
                OperandReference("reference", self.reference),
            )
        )

    def to_dict(self) -> dict[str, object]:
        """Retain the source dependency and explicit construction membership."""
        return {
            "source": self.source.to_dict(),
            "reference": self.reference.to_dict(),
            "construction": True,
        }


@dataclass(frozen=True)
class ProjectedCurveReferenceIR:
    """A target-local projected curve slot, distinct from an original entity."""

    index: int

    def __post_init__(self) -> None:
        """Require a nonnegative projection slot."""
        if type(self.index) is not int or self.index < 0:
            raise _invalid("Expected a nonnegative projection index.")

    def to_dict(self) -> dict[str, object]:
        """Serialize a projected address independently of original entities."""
        return {"kind": "projected_curve", "index": self.index}


def sketch_reference(
    sketch: SketchIR,
    source: Shape2DIR | None,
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
        source = sketch.entity_geometry(entity)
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
) -> Entity2DIR | OpenChainIR | None:
    """Validate a relative address against its owner and return the source."""
    if reference.kind in _DATUMS:
        return None
    source: Entity2DIR | OpenChainIR | None
    if reference.entity is None:
        source = sketch.open_chain
    elif reference.entity < len(sketch.entities):
        source = sketch.entity_geometry(reference.entity)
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


def resolve_sketch_curve(
    sketch: SketchIR, reference: SketchReferenceIR
) -> Entity2DIR | LineSegmentIR | ArcThroughSegmentIR | TangentArcSegmentIR:
    """Resolve the actual original curve member rather than its containing path."""
    if reference.kind != "curve":
        raise _invalid("Expected an authored curve reference.")
    source = resolve_sketch_reference(sketch, reference)
    if isinstance(source, (ContourIR, OpenChainIR)):
        assert reference.member is not None
        return source.segments[reference.member]
    assert source is not None
    return source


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
