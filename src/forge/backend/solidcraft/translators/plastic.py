"""Translate typed plastic intent to the existing native feature family."""

from typing import Literal

from forge.backend.solidcraft.commands.plastic import PlasticCommand
from forge.backend.solidcraft.translators.parameters import native_scalar
from forge.ir.primitives3d.plastic import PlasticIR, PlasticSpec, plastic_arguments
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ

_NATIVE_KINDS: dict[str, Literal["boss", "lip", "rest", "snap_fit"]] = {
    "boss": "boss",
    "lip": "lip",
    "rest": "rest",
    "snapfit": "snap_fit",
}


def translate_plastic(geometry: PlasticIR, position: XYZ) -> PlasticCommand:
    """Keep authored dimension expressions and optional direction vectors."""
    spec = geometry.feature
    if not isinstance(spec, PlasticSpec) or spec.kind not in _NATIVE_KINDS:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Expected a qualified plastic feature specification.",
            "backend_translation",
        )
    dimensions, vectors = plastic_arguments(spec)
    return PlasticCommand(
        _NATIVE_KINDS[spec.kind],
        position,
        tuple((name, native_scalar(value)) for name, value in dimensions),
        vectors,
    )
