"""Construction of a solid revolve from a completed sketch."""

from __future__ import annotations

from typing import TYPE_CHECKING

from cbpf.frontend.authoring import require_owned
from cbpf.frontend.axis_line import AxisLine
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.revolve import AxisLineIR, RevolveIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis

if TYPE_CHECKING:
    from cbpf.frontend.sketches.sketch import Sketch


def revolve_sketch(
    owner: Sketch,
    *,
    axis: Axis | AxisLine,
    angle: Scalar = 360,
    sym: bool = False,
    name: str | None = None,
) -> Shape3D:
    """Retain the completed sketch and its exact authored axis and sweep."""
    require_owned(owner)
    source = owner.to_ir()
    if isinstance(axis, Axis):
        positioned = (
            isinstance(source.plane, ConstructionPlaneIR)
            or source.origin is not None
            or source.rotation is not None
        )
        origin = source.standard_origin() if positioned else (0, 0, 0)
        line = AxisLineIR(origin, axis.unit_vector())
    elif isinstance(axis, AxisLine):
        line = axis._intent
    else:
        raise ForgeError(
            "INVALID_REVOLVE", "Expected Axis or AxisLine.", "model_definition"
        )
    return create_solid(
        RevolveIR(source, line, dimension_value(angle), sym), owner, name=name
    )
