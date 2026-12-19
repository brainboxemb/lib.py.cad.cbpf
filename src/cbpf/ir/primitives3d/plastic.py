"""Typed native plastic feature intent applied to one receiving body."""

from __future__ import annotations

from dataclasses import dataclass, fields
from dataclasses import field as dataclass_field
from typing import TYPE_CHECKING, ClassVar, Literal, cast

from cbpf.ir.coordinates import ScalarValue, coordinate
from cbpf.ir.dimensions import dimension_dict, positive_scalar_dimension
from cbpf.ir.operations.history import Lineage, OperandReference, Relation
from cbpf.ir.operations.origin import SourceOperationIR
from cbpf.ir.scalar import scalar_value
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.faces import Faces
from cbpf.shared.geometry.frame import XYZ, dot
from cbpf.shared.geometry.vector import Vector

if TYPE_CHECKING:
    from cbpf.ir.shape import Face, Shape3DIR


@dataclass(frozen=True)
class BossIR:
    """A cylindrical support with an optional blind screw bore."""

    kind: ClassVar[Literal["boss"]] = "boss"

    diameter: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    height: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    hole_diameter: ScalarValue | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_dimension"}
    )
    direction: XYZ | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_vector"}
    )

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self)
        if self.hole_diameter is not None and scalar_value(
            self.hole_diameter
        ) >= scalar_value(self.diameter):
            raise _invalid("Boss hole diameter must be smaller than its diameter.")


@dataclass(frozen=True)
class LipIR:
    """A band on a shelled opening rim."""

    kind: ClassVar[Literal["lip"]] = "lip"

    width: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    height: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self)


@dataclass(frozen=True)
class RestIR:
    """A round or elongated plastic support."""

    kind: ClassVar[Literal["rest"]] = "rest"

    width: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    height: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    length: ScalarValue | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_dimension"}
    )
    along: XYZ | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_vector"}
    )
    direction: XYZ | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_vector"}
    )

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self)


@dataclass(frozen=True)
class SnapFitIR:
    """A cantilever and its hook, with editable dimensions."""

    kind: ClassVar[Literal["snapfit"]] = "snapfit"

    length: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    thickness: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    width: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    catch_depth: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    catch_length: ScalarValue = dataclass_field(metadata={"plastic_role": "dimension"})
    hook: XYZ = dataclass_field(metadata={"plastic_role": "vector"})
    direction: XYZ | None = dataclass_field(
        default=None, metadata={"plastic_role": "optional_vector"}
    )

    def __post_init__(self) -> None:
        """Validate the authored values without discarding expressions."""
        _validate(self)
        if scalar_value(self.catch_length) >= scalar_value(self.length):
            raise _invalid("Catch length must be shorter than the arm.")
        if self.direction is not None and abs(dot(self.direction, self.hook)) > 1e-7:
            raise _invalid("Hook must be perpendicular to the feature direction.")


PlasticSpec = BossIR | LipIR | RestIR | SnapFitIR


@dataclass(frozen=True)
class PlasticIR(SourceOperationIR):
    """Retain the typed plastic feature, receiver and authored support point."""

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Expose the authored feature definition and optional support."""
        result: tuple[OperandReference, ...] = (
            OperandReference("feature", self.feature),
        )
        if self.face is not None:
            result += (OperandReference("support_face", self.face),)
        return result

    source: Shape3DIR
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
        from cbpf.ir.shape import Face, Shape3DIR

        if not isinstance(self.source, Shape3DIR) or not isinstance(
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
        dimensions, vectors = plastic_arguments(self.feature)
        spec: dict[str, object] = {
            name: dimension_dict(value) for name, value in dimensions
        }
        spec.update((name, list(value)) for name, value in vectors)
        result: dict[str, object] = {
            "type": "plastic",
            "source": self.source.to_dict(),
            "kind": self.feature.kind,
            "feature": spec,
            "position": list(self.position),
        }
        if self.face is not None:
            result["face"] = self.face.selector.value
        return result


def plastic_arguments(
    feature: PlasticSpec,
) -> tuple[tuple[tuple[str, ScalarValue], ...], tuple[tuple[str, XYZ], ...]]:
    """Read the exact typed spec fields, omitting only absent optional values."""
    dimensions: list[tuple[str, ScalarValue]] = []
    vectors: list[tuple[str, XYZ]] = []
    for field in fields(feature):
        role = field.metadata["plastic_role"]
        value = getattr(feature, field.name)
        if value is None:
            continue
        if role in ("dimension", "optional_dimension"):
            dimensions.append((field.name, cast(ScalarValue, value)))
        else:
            vectors.append((field.name, cast(XYZ, value)))
    return tuple(dimensions), tuple(vectors)


def _validate(feature: PlasticSpec) -> None:
    for field in fields(feature):
        name = field.name
        role = field.metadata["plastic_role"]
        value = getattr(feature, name)
        if value is None and role in ("optional_dimension", "optional_vector"):
            continue
        if role in ("dimension", "optional_dimension"):
            object.__setattr__(feature, name, positive_scalar_dimension(value, name))
        else:
            if not isinstance(value, tuple) or len(value) != 3:
                raise _invalid(f"Expected a nonzero XYZ {name} vector.")
            object.__setattr__(feature, name, Vector(*value).unit_vector())


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_PLASTIC_FEATURE", message, "model_definition")
