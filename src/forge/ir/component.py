"""Backend-neutral component definition with independent local solids."""

from __future__ import annotations

from dataclasses import dataclass

from forge.ir.coordinates import ScalarValue, ScalarXYZ, scalar_coordinates
from forge.ir.dimensions import dimension_dict
from forge.ir.presentation import MaterialIR, rgb_color
from forge.ir.scalar import ScalarIR
from forge.ir.shape import ShapeIR
from forge.ir.sketch import ProfileIR, SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.anchor import Anchor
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
    """Linked occurrence with copy-time inheritance or fresh identity pose."""

    source: ComponentIR | OccurrenceIR
    name: str | None = None
    inherit_pose: bool = True

    def __post_init__(self) -> None:
        """Normalize the label and validate the linked placement policy."""
        object.__setattr__(self, "name", occurrence_label(self.name))
        if type(self.inherit_pose) is not bool or (
            not self.inherit_pose and not isinstance(self.source, ComponentIR)
        ):
            raise ForgeError(
                "INVALID_OCCURRENCE_SOURCE",
                "A fresh instance must reference its completed definition.",
                "model_definition",
            )

    def to_dict(self, source_index: int) -> dict[str, object]:
        """Serialize a model-local source reference, not a native ID."""
        result: dict[str, object] = {"type": "occurrence", "source": source_index}
        if self.name is not None:
            result["name"] = self.name
        if not self.inherit_pose:
            result["inherit_pose"] = False
        return result


@dataclass(frozen=True, eq=False)
class OccurrenceDatum:
    """A cardinal datum on one exact body in a semantic occurrence path."""

    path: tuple[ComponentIR | OccurrenceIR, ...]
    shape: ShapeIR
    anchor: Anchor

    def __post_init__(self) -> None:
        """Require an exact, existing member and a single-axis selector."""
        if (
            not self.path
            or not all(
                isinstance(item, (ComponentIR, OccurrenceIR)) for item in self.path
            )
            or not isinstance(self.anchor, Anchor)
            or sum(map(abs, self.anchor.vector)) != 1
        ):
            raise _invalid_datum("Expected a cardinal occurrence datum.")
        for parent, child in zip(self.path, self.path[1:]):
            if not any(item is child for item in definition_of(parent).objects):
                raise _invalid_datum("Datum path must identify an exact child.")
        if not isinstance(self.shape, ShapeIR) or not any(
            item is self.shape for item in definition_of(self.path[-1]).objects
        ):
            raise _invalid_datum("Datum must refer to an exact final owned body.")

    def _to_dict(self, indices: dict[int, int]) -> dict[str, object]:
        path = [indices[id(self.path[0])]]
        for parent, child in zip(self.path, self.path[1:]):
            path.append(_identity_index(definition_of(parent).objects, child))
        return {
            "path": path,
            "body": _identity_index(definition_of(self.path[-1]).objects, self.shape),
            "anchor": self.anchor.value,
        }


@dataclass(frozen=True)
class RelativePlacementIR:
    """Retain the semantic reference provenance of a resolved placement."""

    mode: str
    support: OccurrenceDatum
    child: OccurrenceDatum
    offset: tuple[ScalarValue, ScalarValue] = (0, 0)

    def __post_init__(self) -> None:
        """Validate references and surface offsets."""
        if (
            self.mode not in {"align", "on"}
            or not isinstance(self.support, OccurrenceDatum)
            or not isinstance(self.child, OccurrenceDatum)
            or self.support.path[0] is self.child.path[0]
            or not isinstance(self.offset, tuple)
            or len(self.offset) != 2
            or (self.mode == "align" and self.offset != (0, 0))
        ):
            raise _invalid_datum(
                "Relative placement requires distinct occurrence roots."
            )
        x, y, _ = scalar_coordinates(*self.offset, 0)
        object.__setattr__(self, "offset", (x, y))

    def to_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Serialize exact owner-local reference paths, not native names."""
        result: dict[str, object] = {
            "mode": self.mode,
            "support": self.support._to_dict(indices),
            "child": self.child._to_dict(indices),
        }
        if self.mode == "on":
            result["offset"] = [dimension_dict(value) for value in self.offset]
        return result


@dataclass(frozen=True)
class PlacementIR:
    """An ordered rigid placement action, not a component definition."""

    target: ComponentIR | OccurrenceIR
    operation: str
    xyz: ScalarXYZ
    rotation: tuple[float, float, float] | None = None
    relative: RelativePlacementIR | None = None

    def __post_init__(self) -> None:
        """Validate semantic action and finite coordinates."""
        if (
            not isinstance(self.target, (ComponentIR, OccurrenceIR))
            or self.operation not in {"move", "rotate", "at"}
            or (self.rotation is not None and self.operation != "at")
            or (
                self.relative is not None
                and (
                    not isinstance(self.relative, RelativePlacementIR)
                    or self.operation != "at"
                    or self.relative.child.path[0] is not self.target
                )
            )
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

    def to_dict(
        self, target_index: int, indices: dict[int, int] | None = None
    ) -> dict[str, object]:
        """Serialize target reference and ordered operation."""
        result: dict[str, object] = {
            "type": "placement",
            "target": target_index,
            "operation": self.operation,
            "xyz": [dimension_dict(value) for value in self.xyz],
        }
        if self.rotation is not None:
            result["rotation"] = list(self.rotation)
        if self.relative is not None:
            if indices is None:
                raise _invalid_datum("Relative placement needs an owner index.")
            result["relative"] = self.relative.to_dict(indices)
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
    for index, obj in enumerate(objects):
        if isinstance(obj, PlacementIR) and id(obj.target) not in seen:
            raise ForgeError(
                "INVALID_PLACEMENT_TARGET",
                "Placement must target an earlier root in the same owner.",
                "model_definition",
            )
        if (
            isinstance(obj, PlacementIR)
            and obj.relative is not None
            and id(obj.relative.support.path[0]) not in seen
        ):
            raise _invalid_datum(
                "Relative support must be an earlier root in the same owner."
            )
        if isinstance(obj, PlacementIR) and obj.relative is not None:
            # The resolver consumes only the already-validated owner prefix.
            from forge.ir.assembly_placement import validate_relative_snapshot

            validate_relative_snapshot(obj, objects[:index])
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
        else obj.to_dict(indices[id(obj.target)], indices)
        if isinstance(obj, PlacementIR)
        else obj.to_dict()
        for obj in objects
    ]


def _identity_index(objects: tuple[OwnerObject, ...], target: object) -> int:
    return next(index for index, item in enumerate(objects) if item is target)


def _invalid_datum(message: str) -> ForgeError:
    return ForgeError("INVALID_OCCURRENCE_DATUM", message, "model_definition")
