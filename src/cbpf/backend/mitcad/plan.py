"""Preflight the first bounded Mitcad geometry and scalar contract."""

from dataclasses import dataclass

from cbpf.ir.component import OccurrencePatternIR
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.history import RestrictedMaterial, restricted_material
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import LiteralIR, ScalarIR
from cbpf.ir.shape import (
    Depth,
    EdgeModifierIR,
    HoleIR,
    ShapeIR,
    SplitIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Faces


@dataclass(frozen=True)
class Plan:
    """One exact ordered source chain; all intent remains in the neutral IR."""

    shapes: tuple[ShapeIR, ...]
    parameters: tuple[ParameterIR, ...]

    @classmethod
    def from_model(cls, model: ModelIR) -> "Plan":
        """Reject every unqualified combination before document mutation."""
        if any(isinstance(obj, OccurrencePatternIR) for obj in model.objects):
            raise unsupported(
                "Occurrence patterns require a supported assembly backend."
            )
        if len(model.objects) != 1 or not isinstance(model.objects[0], ShapeIR):
            raise unsupported("Mitcad first slice requires one solid root.")
        for parameter in model.parameters:
            if parameter.unit != "mm" or not isinstance(
                parameter.expression, LiteralIR
            ):
                raise unsupported("Only literal millimeter parameters are qualified.")
        shapes = []
        shape = model.objects[0]
        if restricted_material(shape) is RestrictedMaterial.SCALED:
            raise unsupported("Material scale requires a supported backend.")
        if isinstance(shape.geometry, SplitIR):
            raise unsupported("Material partition requires a supported backend.")
        if isinstance(shape.geometry, HoleIR):
            hole = shape.geometry
            if (
                hole.face is None
                or hole.face.selector is not Faces.TOP
                or hole.entry != (0, 0, 0)
                or hole.direction is not None
                or hole.options is not None
                or hole.depth is not Depth.THROUGH_ALL
                or hole.diameter is None
                or shape.position != (0, 0, 0)
                or shape.name != hole.source.name
                or shape.feature_name is not None
            ):
                raise unsupported("Expected a centered simple through-all TOP Hole.")
            native_scalar(hole.diameter)
            shapes.append(shape)
            shape = hole.source
        if isinstance(shape.geometry, EdgeModifierIR):
            modifier = shape.geometry
            if (
                modifier.kind != "fillet"
                or modifier.tangent_chain
                or shape.operation_name is not None
                or modifier.edges.kind != "vertical"
                or shape.position != (0, 0, 0)
                or shape.name != modifier.source.name
                or not isinstance(modifier.size, float)
            ):
                raise unsupported("Expected a literal vertical fillet on Box.")
            shapes.append(shape)
            shape = modifier.source
        if (
            not isinstance(shape.geometry, BoxIR)
            or shape.anchor is not Anchor.BOTTOM
            or shape.position != (0, 0, 0)
        ):
            raise unsupported("Expected an unshifted bottom-anchored Box.")
        for dimension in (
            shape.geometry.length,
            shape.geometry.width,
            shape.geometry.height,
        ):
            native_scalar(dimension)
        shapes.append(shape)
        if any(s.material is not None or s.appearance is not None for s in shapes):
            raise unsupported("Material and appearance are not qualified on Mitcad.")
        return cls(tuple(reversed(shapes)), model.parameters)


def native_scalar(value: float | ScalarIR) -> float | str:
    """Preserve native named length references; reject unqualified arithmetic."""
    if isinstance(value, ParameterIR):
        return value.name
    if isinstance(value, LiteralIR):
        return value.value
    if isinstance(value, ScalarIR):
        raise unsupported("Mitcad scalar expression is not qualified.")
    return value


def half_corner(value: float | ScalarIR) -> float | str:
    """Lower the centered XY Box corner without freezing a named dimension."""
    native = native_scalar(value)
    return f"-({native}) / 2" if isinstance(native, str) else -native / 2


def unsupported(message: str) -> ForgeError:
    """Report a preflight capability gap, not invalid neutral geometry."""
    return ForgeError("BACKEND_UNSUPPORTED_OPERATION", message, "backend_translation")
