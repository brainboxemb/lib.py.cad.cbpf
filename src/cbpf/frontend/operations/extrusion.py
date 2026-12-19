"""Author one solid extrusion from a completed planar source."""

from dataclasses import dataclass

from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.operations.creation import create_solid
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.extrude import ExtentSideIR, ExtrudeIR, ToObjectIR
from cbpf.ir.primitives2d.profile import ProfileIR
from cbpf.ir.profile_selection import ProfileSelectionIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.direction import Direction
from cbpf.shared.geometry.plane import ConstructionPlane, Plane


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
    source: SketchIR | ProfileIR,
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


def _side(value: ExtentSide) -> ExtentSideIR:
    if value is None:
        return None
    if isinstance(value, ToObject):
        return value._to_ir()
    return dimension_value(value)
