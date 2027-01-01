"""Create swept solids from completed sketches and dimensions."""

from __future__ import annotations

from typing import TYPE_CHECKING

from cbpf.frontend.authoring import require_owned
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.coordinates import ScalarValue
from cbpf.ir.profile_path import CoilIR, PipeIR, SweepIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.axis import Axis

if TYPE_CHECKING:
    from cbpf.frontend.sketches.sketch import Sketch


def sweep(profile: Sketch, path: Sketch, scale: Scalar, name: str | None) -> Shape3D:
    """Consume both sketches after checking their ownership."""
    from cbpf.frontend.sketches.sketch import Sketch

    if not isinstance(path, Sketch):
        raise ForgeError(
            "INVALID_PROFILE_PATH",
            "Expected a completed Sketch guide.",
            "model_definition",
        )
    require_owned(profile, path)
    return create_solid(
        SweepIR(profile.to_ir(), path.to_ir(), dimension_value(scale)),
        profile,
        path,
        name=name,
    )


def pipe(path: Sketch, d: Scalar, wall: Scalar | None, name: str | None) -> Shape3D:
    """Use only the guide as an authored participant."""
    require_owned(path)
    return create_solid(
        PipeIR(path.to_ir(), dimension_value(d), _optional(wall)), path, name=name
    )


def coil(
    source: Sketch | None,
    axis: Axis,
    pitch: Scalar | None,
    height: Scalar | None,
    turns: Scalar | None,
    name: str | None,
    *,
    d: Scalar | None = None,
    section_d: Scalar | None = None,
) -> Shape3D:
    """Preserve the two independent dimensions and optional section."""
    if axis is not Axis.Z:
        raise ForgeError(
            "INVALID_PROFILE_PATH", "Coil requires Axis.Z.", "model_definition"
        )
    owners = () if source is None else (source,)
    require_owned(*owners)
    intent = CoilIR(
        None if source is None else source.to_ir(),
        _optional(d),
        _optional(section_d),
        _optional(pitch),
        _optional(height),
        _optional(turns),
    )
    return create_solid(intent, *owners, name=name)


def _optional(value: Scalar | None) -> ScalarValue | None:
    return None if value is None else dimension_value(value)
