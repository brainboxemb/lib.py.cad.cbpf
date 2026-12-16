"""Translate supported planar material and extent into native extrusion intent."""

import math
from dataclasses import dataclass, replace

from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.translators.datum import (
    CardinalDatumPlan,
    plan_cardinal_datum,
    plan_extrusion_datum,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.primitives2d.text import require_text_sketch
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.dimensions import literal_dimension
from cbpf.ir.extrude import ExtentSideIR, ExtrudeIR, ToObjectIR
from cbpf.ir.profile_selection import (
    PatternProfileSelectionIR,
    PointProfileSelectionIR,
)
from cbpf.ir.scalar import ScalarIR, add_scalar, scale_scalar
from cbpf.ir.shape import Reference
from cbpf.ir.sketch import (
    Boolean2DIR,
    Circle2DIR,
    ProfileIR,
    ProfileMoveIR,
    Rectangle2DIR,
    SketchEntityIR,
    SketchIR,
    Text2DIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.frame import XYZ, dot
from cbpf.shared.geometry.plane import Plane, standard_frame

Entity = SketchEntityIR


@dataclass(frozen=True)
class ExtrudePlan:
    """One sketch dependency and selection of authored outer boundaries."""

    sketch: SketchIR
    command: ExtrudeCommand
    selected: tuple[int, ...] = ()
    pattern_selection: PatternProfileSelectionIR | None = None
    datum: CardinalDatumPlan | None = None
    to_plane: Plane | ConstructionPlaneIR | None = None
    to_plane2: Plane | ConstructionPlaneIR | None = None
    from_plane: Plane | ConstructionPlaneIR | None = None

    def validate_reference_planes(self, support_normal: XYZ | None = None) -> None:
        """Require a parallel, stable plane for each reference extent."""
        references = (self.to_plane, self.to_plane2, self.from_plane)
        if all(reference is None for reference in references):
            return
        if isinstance(self.sketch.plane, ConstructionPlaneIR) and any(
            isinstance(value, ScalarIR) for value in self.sketch.plane.normal()
        ):
            raise _unsupported_reference_plane()
        if support_normal is None:
            if self.datum is not None:
                support_normal = self.datum.frame.z
            else:
                support_normal = self.sketch.standard_basis().z
        for reference in references:
            if reference is None:
                continue
            if isinstance(reference, Plane):
                normal = standard_frame(reference).z
            else:
                if any(isinstance(value, ScalarIR) for value in reference.normal()):
                    raise _unsupported_reference_plane()
                normal = reference.basis().z
            if not math.isclose(abs(dot(normal, support_normal)), 1, abs_tol=1e-7):
                raise _unsupported_reference_plane()

    @property
    def independent_text(self) -> bool:
        """Identify the independent lettering result from the authored sketch."""
        return isinstance(self.sketch.plane, Plane) and any(
            isinstance(entity, Text2DIR) for entity in self.sketch.entities
        )


class ExtrudeTranslator:
    """Preserve native sketch/extrude history without a planar kernel."""

    def translate(self, intent: ExtrudeIR, name: str = "Profile") -> ExtrudePlan:
        """Plan a supported extrusion before executing any native commands."""
        source = intent.source
        if isinstance(source, SketchIR):
            sketch = source
            selected: tuple[int, ...] = ()
        else:
            entities, selected = self._material(source)
            sketch = SketchIR(name, Plane.XY, entities)
        if not sketch.entities:
            raise _unsupported()
        require_text_sketch(
            sketch,
            "Text requires finite one-sided extrusion of one text entity.",
            allow_independent=isinstance(source, SketchIR),
            unsupported_extent=(
                intent.through_all
                or intent.has_extended_extent
                or intent.profiles is not None
                or intent.direction is Direction.BOTH
                or isinstance(intent.distance, tuple)
            ),
        )
        to_plane: Plane | ConstructionPlaneIR | None = None
        to_plane2: Plane | ConstructionPlaneIR | None = None
        if intent.through_all:
            command = ExtrudeCommand(None, "negative", through_all=True)
        elif intent.to_next:
            command = ExtrudeCommand(
                None,
                "negative" if intent.direction is Direction.NEGATIVE else "positive",
                to_next=True,
            )
        elif isinstance(intent.distance, tuple):
            command, to_plane, to_plane2 = _interval_command(intent.distance)
        elif isinstance(intent.distance, ScalarIR):
            direction = (
                "symmetric"
                if intent.direction is Direction.BOTH
                else "negative"
                if intent.direction is Direction.NEGATIVE
                else "positive"
            )
            command = ExtrudeCommand(native_scalar(intent.distance), direction)
        else:
            lower, upper = intent.travel_interval()
            assert not isinstance(lower, ScalarIR) and not isinstance(upper, ScalarIR)
            if intent.direction is Direction.BOTH:
                command = ExtrudeCommand(upper - lower, "symmetric")
            elif lower == 0:
                command = ExtrudeCommand(upper, "positive")
            elif upper == 0:
                command = ExtrudeCommand(-lower, "negative")
            else:
                command = ExtrudeCommand(upper, "positive", -lower)
        if intent.start_offset != 0:
            command = replace(command, start_offset=native_scalar(intent.start_offset))
        if intent.taper_deg != 0:
            command = replace(command, taper=native_scalar(intent.taper_deg, "deg"))
        pattern_selection = None
        if isinstance(intent.profiles, PointProfileSelectionIR):
            command = replace(command, points=intent.profiles.points)
        elif isinstance(intent.profiles, PatternProfileSelectionIR):
            pattern_selection = intent.profiles
        elif sketch.patterns:
            command = replace(command, all_profiles=True)
        datum = None
        if isinstance(sketch.plane, Reference):
            if intent.is_unbounded:
                datum = plan_cardinal_datum(sketch.plane)
            elif sketch.plane.is_extrusion_datum:
                datum = plan_extrusion_datum(sketch.plane)
        return ExtrudePlan(
            sketch,
            command,
            selected,
            pattern_selection,
            datum,
            to_plane,
            to_plane2,
            intent.from_object,
        )

    def _material(
        self, source: ProfileIR
    ) -> tuple[tuple[Entity, ...], tuple[int, ...]]:
        if isinstance(source, Boolean2DIR):
            left, right = _entity(source.left), _entity(source.right)
            if _contains(left, right):
                outer, inner = 0, 1
            elif _contains(right, left):
                outer, inner = 1, 0
            else:
                raise _unsupported()
            selected: tuple[int, ...]
            if source.operation == "cut":
                if outer != 0:
                    raise _unsupported()
                selected = (outer,)
            elif source.operation == "intersect":
                selected = (inner,)
            else:
                selected = (outer, inner)
            return (left, right), selected
        return (_entity(source),), ()


def _interval_command(
    bounds: tuple[ExtentSideIR, ExtentSideIR],
) -> tuple[
    ExtrudeCommand,
    Plane | ConstructionPlaneIR | None,
    Plane | ConstructionPlaneIR | None,
]:
    """Select the primary extent without losing a zero-initial expression."""
    lower, upper = bounds
    # Prefer the unbounded or reference side as primary. A finite zero
    # primary cannot encode the direction of a secondary Through All.
    negative = (
        lower is None
        or (
            upper is not None
            and isinstance(lower, ToObjectIR)
            and not isinstance(upper, ToObjectIR)
        )
        or (upper == 0 and not isinstance(lower, ToObjectIR))
    )
    primary, secondary = (lower, upper) if negative else (upper, lower)
    first_sign = -1 if negative else 1

    def length(side: ExtentSideIR, sign: int) -> float | str | None:
        if side is None or isinstance(side, ToObjectIR):
            return None
        return native_scalar(scale_scalar(side, sign))

    first_ref = primary if isinstance(primary, ToObjectIR) else None
    second_ref = secondary if isinstance(secondary, ToObjectIR) else None
    command = ExtrudeCommand(
        length(primary, first_sign),
        "negative" if negative else "positive",
        length(secondary, -first_sign) if secondary != 0 else None,
        through_all=primary is None,
        through_all2=secondary is None,
        to_offset=native_scalar(first_ref.offset) if first_ref is not None else 0,
        to_offset2=native_scalar(second_ref.offset) if second_ref is not None else 0,
    )
    return (
        command,
        first_ref.reference if first_ref is not None else None,
        second_ref.reference if second_ref is not None else None,
    )


def _entity(source: ProfileIR) -> Entity:
    if isinstance(source, SketchEntityIR):
        return source
    if isinstance(source, ProfileMoveIR):
        entity = _entity(source.source)
        x, y = entity.position
        dx, dy = source.offset
        return replace(entity, position=(add_scalar(x, dx), add_scalar(y, dy)))
    raise _unsupported()


def _contains(outer: Entity, inner: Entity) -> bool:
    """Require literal topology for this bounded planar Boolean lowering."""
    try:
        return _literal_contains(outer, inner)
    except ForgeError as error:
        if error.code != "SYMBOLIC_GEOMETRY_UNSUPPORTED":
            raise
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Symbolic 2D Boolean containment is not qualified; use native sketch profiles.",
            "backend_translation",
        ) from error


def _literal_contains(outer: Entity, inner: Entity) -> bool:
    """Recognize strict containment for the current two primitive families."""
    if not isinstance(outer, (Circle2DIR, Rectangle2DIR)) or not isinstance(
        inner, (Circle2DIR, Rectangle2DIR)
    ):
        raise _unsupported()
    dx = abs(
        literal_dimension(outer.position[0]) - literal_dimension(inner.position[0])
    )
    dy = abs(
        literal_dimension(outer.position[1]) - literal_dimension(inner.position[1])
    )
    if isinstance(outer, Rectangle2DIR):
        hx, hy = (
            (
                literal_dimension(inner.length) / 2,
                literal_dimension(inner.width) / 2,
            )
            if isinstance(inner, Rectangle2DIR)
            else (literal_dimension(inner.diameter) / 2,) * 2
        )
        return (
            dx + hx < literal_dimension(outer.length) / 2
            and dy + hy < literal_dimension(outer.width) / 2
        )
    if isinstance(inner, Rectangle2DIR):
        return (
            math.hypot(
                dx + literal_dimension(inner.length) / 2,
                dy + literal_dimension(inner.width) / 2,
            )
            < literal_dimension(outer.diameter) / 2
        )
    return (
        math.hypot(dx, dy) + literal_dimension(inner.diameter) / 2
        < literal_dimension(outer.diameter) / 2
    )


def _unsupported_reference_plane() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Reference extents require a stable plane parallel to the sketch.",
        "backend_translation",
    )


def _unsupported() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Extrusion requires a nonempty sketch, primitive or strictly nested profiles.",
        "backend_translation",
    )
