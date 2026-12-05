"""Typed native plastic feature intent applied to one receiving body."""

from __future__ import annotations

from dataclasses import dataclass, fields
from dataclasses import field as dataclass_field
from typing import TYPE_CHECKING

from forge.ir.coordinates import ScalarValue, coordinate
from forge.ir.dimensions import dimension_dict, positive_scalar_dimension
from forge.ir.operations.history import Lineage, Relation
from forge.ir.operations.origin import SourceOperationIR
from forge.ir.scalar import scalar_value
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.faces import Faces
from forge.shared.geometry.frame import XYZ, dot
from forge.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from forge.ir.shape import Face, ShapeIR


@dataclass(frozen=True)
class BossIR:
    """A cylindrical support with an optional blind screw bore."""

    diameter: ScalarValue
    height: ScalarValue
    hole_diameter: ScalarValue | None = None
    direction: XYZ | None = None

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self, ("diameter", "height", "hole_diameter"), ("direction",))
        if self.hole_diameter is not None and scalar_value(
            self.hole_diameter
        ) >= scalar_value(self.diameter):
            raise _invalid("Boss hole diameter must be smaller than its diameter.")


@dataclass(frozen=True)
class LipIR:
    """A band on a shelled opening rim."""

    width: ScalarValue
    height: ScalarValue

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self, ("width", "height"), ())


@dataclass(frozen=True)
class RestIR:
    """A round or elongated plastic support."""

    width: ScalarValue
    height: ScalarValue
    length: ScalarValue | None = None
    along: XYZ | None = None
    direction: XYZ | None = None

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self, ("width", "height", "length"), ("along", "direction"))


@dataclass(frozen=True)
class SnapFitIR:
    """A cantilever and its hook, with editable dimensions."""

    length: ScalarValue
    thickness: ScalarValue
    width: ScalarValue
    catch_depth: ScalarValue
    catch_length: ScalarValue
    hook: XYZ
    direction: XYZ | None = None

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(
            self,
            ("length", "thickness", "width", "catch_depth", "catch_length"),
            ("hook", "direction"),
        )
        if scalar_value(self.catch_length) >= scalar_value(self.length):
            raise _invalid("Catch length must be shorter than the arm.")
        if self.direction is not None and abs(dot(self.direction, self.hook)) > 1e-7:
            raise _invalid("Hook must be perpendicular to the feature direction.")


PlasticSpec = BossIR | LipIR | RestIR | SnapFitIR


@dataclass(frozen=True)
class PlasticIR(SourceOperationIR):
    """Retain the typed plastic feature, receiver and authored support point."""

    source: ShapeIR
    feature: PlasticSpec
    position: XYZ
    face: Face | None = None
    authored_source: object | None = dataclass_field(
        default=None, compare=False, repr=False
    )

    def lineage(self) -> Lineage:
        """Preserve the applied native operand's exact authored identity."""
        keys = () if self.authored_source is None else (self.authored_source,)
        return Lineage(self.source, source_keys=keys, relation=Relation.JOIN)

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        from forge.ir.shape import Face, ShapeIR

        if not isinstance(self.source, ShapeIR) or not isinstance(
            self.feature, (BossIR, LipIR, RestIR, SnapFitIR)
        ):
            raise _invalid("Expected one receiver and a typed plastic feature.")
        if self.face is not None and (
            not isinstance(self.face, Face)
            or self.face.owner is not self.source
            or self.face.local
            or self.face.selector is not Faces.INNER_BOTTOM
            or not isinstance(self.feature, BossIR)
            or self.feature.direction not in (None, (0, 0, 1))
            or self.position[2] != 0
        ):
            raise _invalid("Expected a Boss on the exact receiver's inner bottom.")
        x, y, z = self.position
        object.__setattr__(
            self,
            "position",
            (coordinate(x, "x"), coordinate(y, "y"), coordinate(z, "z")),
        )

    def to_dict(self) -> dict[str, object]:
        """Serialize authored geometry without native identities."""
        spec: dict[str, object] = {}
        for field in fields(self.feature):
            value = getattr(self.feature, field.name)
            if value is not None:
                spec[field.name] = (
                    list(value) if isinstance(value, tuple) else dimension_dict(value)
                )
        result: dict[str, object] = {
            "type": "plastic",
            "source": self.source.to_dict(),
            "kind": type(self.feature).__name__.removesuffix("IR").lower(),
            "feature": spec,
            "position": list(self.position),
        }
        if self.face is not None:
            result["face"] = self.face.selector.value
        return result


def _validate(
    feature: PlasticSpec, dimensions: tuple[str, ...], vectors: tuple[str, ...]
) -> None:
    for name in dimensions:
        value = getattr(feature, name)
        if value is None and (
            name == "hole_diameter"
            or (name == "length" and isinstance(feature, RestIR))
        ):
            continue
        object.__setattr__(feature, name, positive_scalar_dimension(value, name))
    for name in vectors:
        value = getattr(feature, name)
        if value is None and name != "hook":
            continue
        if not isinstance(value, tuple) or len(value) != 3:
            raise _invalid(f"Expected a nonzero XYZ {name} vector.")
        object.__setattr__(feature, name, Vector(*value).unit_vector())


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_PLASTIC_FEATURE", message, "model_definition")
