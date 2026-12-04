"""Translate typed plastic intent to the existing native feature family."""

from typing import Literal

from forge.backend.solidcraft.commands.plastic import PlasticCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.coordinates import ScalarValue
from forge.ir.primitives3d.plastic import BossIR, LipIR, PlasticIR, RestIR
from forge.shared.geometry.frame import XYZ


def translate_plastic(geometry: PlasticIR, position: XYZ) -> PlasticCommand:
    """Keep authored dimension expressions and optional direction vectors."""
    dimensions: tuple[tuple[str, ScalarValue | None], ...]
    vectors: tuple[tuple[str, XYZ | None], ...]
    kind: Literal["boss", "lip", "rest", "snap_fit"]
    spec = geometry.feature
    if isinstance(spec, BossIR):
        dimensions = (
            ("diameter", spec.diameter),
            ("height", spec.height),
            ("hole_diameter", spec.hole_diameter),
        )
        kind = "boss"
        vectors = (("direction", spec.direction),)
    elif isinstance(spec, LipIR):
        kind = "lip"
        dimensions = (("width", spec.width), ("height", spec.height))
        vectors = ()
    elif isinstance(spec, RestIR):
        kind = "rest"
        dimensions = (
            ("width", spec.width),
            ("height", spec.height),
            ("length", spec.length),
        )
        vectors = (("along", spec.along), ("direction", spec.direction))
    else:
        kind = "snap_fit"
        dimensions = (
            ("length", spec.length),
            ("thickness", spec.thickness),
            ("width", spec.width),
            ("catch_depth", spec.catch_depth),
            ("catch_length", spec.catch_length),
        )
        vectors = (("hook", spec.hook), ("direction", spec.direction))
    return PlasticCommand(
        kind,
        position,
        tuple(
            (name, native_scalar(value))
            for name, value in dimensions
            if value is not None
        ),
        tuple((name, value) for name, value in vectors if value is not None),
    )
