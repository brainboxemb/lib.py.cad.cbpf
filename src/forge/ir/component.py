"""Backend-neutral component definition with independent local solids."""

from __future__ import annotations

from dataclasses import dataclass

from forge.ir.coordinates import ScalarXYZ, scalar_coordinates
from forge.ir.dimensions import dimension_dict
from forge.ir.presentation import MaterialIR, rgb_color
from forge.ir.scalar import ScalarIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.vector import Vector


@dataclass(frozen=True)
class ComponentIR:
    """A local solid definition with one implicit identity occurrence."""

    name: str
    objects: tuple[ShapeIR | ComponentIR | OccurrenceIR | PlacementIR, ...]
    occurrence_name: str | None = None
    material: MaterialIR | None = None
    appearance: str | None = None
    assembly: bool = False

    def __post_init__(self) -> None:
        """Validate the limited first component contract."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ForgeError(
                "INVALID_COMPONENT_NAME",
                "Expected a nonempty name.",
                "model_definition",
            )
        object.__setattr__(
            self, "occurrence_name", occurrence_label(self.occurrence_name)
        )
        if not self.objects or not all(
            isinstance(obj, (ShapeIR, ComponentIR, OccurrenceIR, PlacementIR))
            for obj in self.objects
        ):
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "A component must contain solid or component roots.",
                "model_definition",
            )

        if type(self.assembly) is not bool or (
            self.assembly
            and not all(
                isinstance(obj, (ComponentIR, OccurrenceIR, PlacementIR))
                for obj in self.objects
            )
        ):
            raise ForgeError(
                "INVALID_ASSEMBLY_MEMBER",
                "Named assemblies contain independent occurrences only.",
                "model_definition",
            )

        if self.material is not None and not isinstance(self.material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected a Material value.", "model_definition"
            )
        if self.appearance is not None:
            object.__setattr__(self, "appearance", rgb_color(self.appearance))
        validate_owner(self.objects)

    def to_dict(self) -> dict[str, object]:
        """Return the definition without native identities."""
        result: dict[str, object] = {
            "type": "component",
            "name": self.name,
            "objects": owner_dict(self.objects),
        }
        if self.assembly:
            result["assembly"] = True
        if self.occurrence_name is not None:
            result["occurrence_name"] = self.occurrence_name
        if self.material is not None:
            result["material"] = self.material.to_dict()
        if self.appearance is not None:
            result["appearance"] = self.appearance
        return result


@dataclass(frozen=True)
class OccurrenceIR:
    """Linked copy referring to an earlier definition or occurrence."""

    source: ComponentIR | OccurrenceIR
    name: str | None = None

    def __post_init__(self) -> None:
        """Normalize an optional semantic label."""
        object.__setattr__(self, "name", occurrence_label(self.name))

    def to_dict(self, source_index: int) -> dict[str, object]:
        """Serialize a model-local source reference, not a native ID."""
        result: dict[str, object] = {"type": "occurrence", "source": source_index}
        if self.name is not None:
            result["name"] = self.name
        return result


@dataclass(frozen=True)
class PlacementIR:
    """An ordered rigid placement action, not a component definition."""

    target: ComponentIR | OccurrenceIR
    operation: str
    xyz: ScalarXYZ
    rotation: tuple[float, float, float] | None = None

    def __post_init__(self) -> None:
        """Validate semantic action and finite coordinates."""
        if (
            not isinstance(self.target, (ComponentIR, OccurrenceIR))
            or self.operation not in {"move", "rotate", "at"}
            or (self.rotation is not None and self.operation != "at")
        ):
            raise ForgeError(
                "INVALID_PLACEMENT", "Invalid placement action.", "model_definition"
            )
        for values in (self.xyz, self.rotation):
            if values is not None and (
                not isinstance(values, tuple) or len(values) != 3
            ):
                raise ForgeError(
                    "INVALID_PLACEMENT", "Expected XYZ tuple.", "model_definition"
                )
        if self.operation == "rotate":
            x, y, z = self.xyz
            if any(isinstance(value, ScalarIR) for value in self.xyz):
                raise ForgeError(
                    "INVALID_PLACEMENT",
                    "Occurrence rotation requires literal degrees.",
                    "model_definition",
                )
            assert not isinstance(x, ScalarIR)
            assert not isinstance(y, ScalarIR)
            assert not isinstance(z, ScalarIR)
            Vector(x, y, z)
        else:
            scalar_coordinates(*self.xyz)
        if self.rotation is not None:
            Vector(*self.rotation)

    def to_dict(self, target_index: int) -> dict[str, object]:
        """Serialize target reference and ordered operation."""
        result: dict[str, object] = {
            "type": "placement",
            "target": target_index,
            "operation": self.operation,
            "xyz": [dimension_dict(value) for value in self.xyz],
        }
        if self.rotation is not None:
            result["rotation"] = list(self.rotation)
        return result


OwnerObject = ShapeIR | SketchIR | ProfileIR | ComponentIR | OccurrenceIR | PlacementIR


def occurrence_label(name: str | None) -> str | None:
    """Validate a Forge semantic occurrence label."""
    if name is None:
        return None
    if not isinstance(name, str) or not name.strip():
        raise ForgeError(
            "INVALID_OCCURRENCE_NAME", "Expected a nonempty name.", "model_definition"
        )
    return name.strip()


def definition_of(obj: ComponentIR | OccurrenceIR) -> ComponentIR:
    """Resolve a linked occurrence's definition without native IDs."""
    while isinstance(obj, OccurrenceIR):
        obj = obj.source
    return obj


def label_of(obj: ComponentIR | OccurrenceIR) -> str | None:
    """Return the explicit label, not a native generated name."""
    return obj.occurrence_name if isinstance(obj, ComponentIR) else obj.name


def validate_owner(
    objects: tuple[OwnerObject, ...], used: set[int] | None = None
) -> None:
    """Check local chronology, labels and unique recursive identities."""
    identities = set() if used is None else used
    seen: set[int] = set()
    labels: set[str] = set()
    for obj in objects:
        if isinstance(obj, PlacementIR) and id(obj.target) not in seen:
            raise ForgeError(
                "INVALID_PLACEMENT_TARGET",
                "Placement must target an earlier root in the same owner.",
                "model_definition",
            )
        if isinstance(obj, OccurrenceIR) and (
            not isinstance(obj.source, (ComponentIR, OccurrenceIR))
            or id(obj.source) not in seen
        ):
            raise ForgeError(
                "INVALID_OCCURRENCE_SOURCE",
                "An occurrence must refer to an earlier root in the same owner.",
                "model_definition",
            )
        if isinstance(obj, (ComponentIR, OccurrenceIR)):
            if id(obj) in identities:
                raise ForgeError(
                    "INVALID_OCCURRENCE_SOURCE",
                    "An authored occurrence cannot belong to multiple roots.",
                    "model_definition",
                )
            identities.add(id(obj))
            seen.add(id(obj))
            label = label_of(obj)
            if label is not None:
                if label in labels:
                    raise ForgeError(
                        "DUPLICATE_OCCURRENCE_NAME",
                        f"Duplicate sibling occurrence name: {label}.",
                        "model_definition",
                    )
                labels.add(label)
        if isinstance(obj, ComponentIR):
            validate_owner(obj.objects, identities)


def owner_dict(objects: tuple[OwnerObject, ...]) -> list[dict[str, object]]:
    """Serialize each owner independently with ordered local indices."""
    indices = {id(obj): index for index, obj in enumerate(objects)}
    return [
        obj.to_dict(indices[id(obj.source)])
        if isinstance(obj, OccurrenceIR)
        else obj.to_dict(indices[id(obj.target)])
        if isinstance(obj, PlacementIR)
        else obj.to_dict()
        for obj in objects
    ]
