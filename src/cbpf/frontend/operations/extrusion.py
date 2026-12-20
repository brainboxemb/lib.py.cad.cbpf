"""Author one solid extrusion from a completed planar source."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from cbpf.frontend.authoring import require_owned
from cbpf.frontend.construction.sketch import _scope_error
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.extrude import ExtentSideIR, ExtrudeIR, ToObjectIR
from cbpf.ir.geometry import Shape2DIR
from cbpf.ir.profile_selection import PointProfileSelectionIR, ProfileSelectionIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.plane import ConstructionPlane, Plane

if TYPE_CHECKING:
    from cbpf.frontend.shapes.shape2d import Shape2D
    from cbpf.frontend.sketches.sketch import ProfileSelection, Sketch


@dataclass(frozen=True)
class ToObject:
    """Terminate an extrusion at a reusable plane, with a travel offset."""

    reference: Plane | ConstructionPlane
    offset: Scalar = 0

    def _to_ir(self) -> ToObjectIR:
        """Retain the selected plane and independently authored offset."""
        return ToObjectIR(reference_plane(self.reference), dimension_value(self.offset))


ExtentSide = Scalar | ToObject | None


def reference_plane(value: Plane | ConstructionPlane) -> Plane | ConstructionPlaneIR:
    """Convert a supported reusable plane without resolving its coordinates."""
    if isinstance(value, ConstructionPlane):
        return plane_intent(value)
    if isinstance(value, Plane):
        return value
    raise ForgeError(
        "INVALID_EXTRUDE", "Expected a reusable plane reference.", "model_definition"
    )


def extrusion_distance(
    distance: Scalar | tuple[ExtentSide, ExtentSide] | None,
) -> ScalarValue | tuple[ExtentSideIR, ExtentSideIR] | None:
    """Normalize scalar or independent signed sides without freezing expressions."""
    if distance is None:
        return None
    if isinstance(distance, tuple):
        if len(distance) != 2:
            raise ForgeError(
                "INVALID_EXTRUDE", "Expected two extent bounds.", "model_definition"
            )
        return _side(distance[0]), _side(distance[1])
    return dimension_value(distance)


def create_extrusion(
    source: SketchIR | Shape2DIR,
    participant: object,
    extent: ScalarValue | tuple[ExtentSideIR, ExtentSideIR] | None,
    *,
    dir: Direction | None = None,
    name: str | None = None,
    through_all: bool = False,
    selection: ProfileSelectionIR | None = None,
    taper_deg: Scalar = 0,
    start_offset: Scalar = 0,
    from_object: Plane | ConstructionPlane | None = None,
    to_next: bool = False,
) -> Shape3D:
    """Construct one extrusion operation and consume its authored source."""
    operation = ExtrudeIR(
        source,
        extent,
        dir,
        through_all,
        selection,
        dimension_value(taper_deg),
        start_offset=dimension_value(start_offset),
        from_object=reference_plane(from_object) if from_object is not None else None,
        to_next=to_next,
    )
    return create_solid(operation, participant, name=name)


def extrude_planar(
    owner: Shape2D,
    distance: Scalar | tuple[Scalar, Scalar],
    *,
    dir: Direction | None = None,
    name: str | None = None,
    taper_deg: Scalar = 0,
) -> Shape3D:
    """Author a solid extrusion from an independent planar source."""
    require_owned(owner)
    extent = extrusion_distance(distance)
    return create_extrusion(
        owner.to_ir(),
        owner,
        extent,
        dir=dir,
        name=name,
        taper_deg=taper_deg,
    )


def extrude_sketch(
    owner: Sketch,
    distance: Scalar | tuple[ExtentSide, ExtentSide] | None = None,
    *,
    through_all: bool = False,
    dir: Direction | None = None,
    name: str | None = None,
    profiles: list[tuple[float, float]] | ProfileSelection | None = None,
    taper_deg: Scalar = 0,
    start_offset: Scalar = 0,
    from_object: Plane | ConstructionPlane | None = None,
    to_next: bool = False,
) -> Shape3D:
    """Author a solid extrusion with the exact sketch and region selection."""
    from cbpf.frontend.sketches.sketch import ProfileSelection

    require_owned(owner)
    if (
        through_all
        or (isinstance(distance, tuple) and any(side is None for side in distance))
    ) and name is not None:
        raise ForgeError(
            "INVALID_EXTRUDE",
            "A through-all tool cannot have a name.",
            "model_definition",
        )
    extent = extrusion_distance(distance)
    selection: ProfileSelectionIR | None = None
    if isinstance(profiles, ProfileSelection):
        if profiles._owner is not owner:
            raise _scope_error("Profile selection belongs to another Sketch.")
        selection = profiles._intent
    elif profiles is not None:
        if not isinstance(profiles, list):
            raise _scope_error(
                "Expected a list of profile points or grid selection."
            )
        selection = PointProfileSelectionIR(tuple(profiles))
    return create_extrusion(
        owner.to_ir(),
        owner,
        extent,
        dir=dir,
        name=name,
        through_all=through_all,
        selection=selection,
        taper_deg=taper_deg,
        start_offset=start_offset,
        from_object=from_object,
        to_next=to_next,
    )


def _side(value: ExtentSide) -> ExtentSideIR:
    if value is None:
        return None
    if isinstance(value, ToObject):
        return value._to_ir()
    return dimension_value(value)
