"""Shared public extrusion extent input normalization."""

from dataclasses import dataclass

from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.extrude import ExtentSideIR, ToObjectIR
from cbpf.shared.diagnostics import ForgeError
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


def _side(value: ExtentSide) -> ExtentSideIR:
    if value is None:
        return None
    if isinstance(value, ToObject):
        return value._to_ir()
    return dimension_value(value)
