"""Backend-neutral component definition with independent local solids."""

from __future__ import annotations

import math
from abc import abstractmethod
from dataclasses import dataclass, field

from cbpf.ir.coordinates import ScalarValue, ScalarXYZ, scalar_coordinates
from cbpf.ir.dimensions import dimension_dict
from cbpf.ir.geometry import ShapeIR
from cbpf.ir.operations.history import (
    MaterialUse,
    OperandCollection,
    OperandReference,
    OperationCollection,
    OperationIR,
    OrderedOperationCollection,
    RestrictedMaterial,
    lineage_of,
    material_closure,
    material_dependencies,
    restricted_material,
)
from cbpf.ir.pattern_quantities import pattern_count, pattern_scalar
from cbpf.ir.pose import OwnerPoses, Pose
from cbpf.ir.presentation import MaterialIR, rgb_color
from cbpf.ir.scalar import ScalarIR
from cbpf.ir.shape import (
    Shape3DIR,
    SplitSideIR,
    Translation3DIR,
    split_history,
)
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor import Anchor
from cbpf.shared.geometry.anchor_frame import AnchorFrame, invalid_joint
from cbpf.shared.geometry.keep import Keep
from cbpf.shared.geometry.vector import Vector


class OccurrenceOperationIR(OperationIR):
    """An authored occurrence action interpreted in its exact local owner."""

    @abstractmethod
    def validate_in_owner(self, owner: _OwnerChronology, before: int) -> None:
        """Check participants against the preceding owner entries."""
        ...

    @abstractmethod
    def to_owner_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Serialize this action using the containing owner's exact indices."""
        ...

    def update_poses(self, poses: OwnerPoses) -> None:
        """By default an action does not alter the authored pre-joint poses."""


@dataclass(frozen=True)
class ComponentIR:
    """A local solid definition with one implicit identity occurrence."""

    name: str
    objects: tuple[Shape3DIR | ComponentIR | OccurrenceOperationIR, ...]
    occurrence_name: str | None = None
    material: MaterialIR | None = None
    appearance: str | None = None
    assembly: bool = False
    anchors: tuple[tuple[str, AnchorFrame], ...] = ()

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
            isinstance(obj, (Shape3DIR, ComponentIR, OccurrenceOperationIR))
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
                isinstance(obj, (ComponentIR, OccurrenceOperationIR))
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
        if not isinstance(self.anchors, tuple):
            raise invalid_joint("Expected immutable named anchor frames.")
        names: set[str] = set()
        for name, frame in self.anchors:
            if (
                not isinstance(name, str)
                or not name.isidentifier()
                or name in names
                or name in {anchor.value for anchor in Anchor}
                or not isinstance(frame, AnchorFrame)
            ):
                raise invalid_joint("Invalid or duplicate component anchor name.")
            names.add(name)
        validate_owner(self.objects)

    @property
    def operations(self) -> OperationCollection[OccurrenceOperationIR]:
        """Expose original occurrence operations in their authored order."""
        return OrderedOperationCollection(
            tuple(obj for obj in self.objects if isinstance(obj, OccurrenceOperationIR))
        )

    def to_dict(self) -> dict[str, object]:
        """Return the definition without native identities."""
        result: dict[str, object] = {
            "type": "component",
            "name": self.name,
            "objects": owner_dict(self.objects),
        }
        if self.anchors:
            result["anchors"] = {name: frame.to_dict() for name, frame in self.anchors}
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
class OccurrenceIR(OccurrenceOperationIR):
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

    def operands(self) -> OperandCollection:
        """Retain the exact source occurrence or definition."""
        return OperandCollection((OperandReference("source", self.source),))

    def validate_in_owner(self, owner: _OwnerChronology, before: int) -> None:
        """Validate linked-copy chronology and register the new occurrence."""
        source = id(self.source)
        if source in owner.patterned:
            raise _invalid_occurrence_pattern(
                "Copy the source before its terminal pattern."
            )
        if (
            not isinstance(self.source, (ComponentIR, OccurrenceIR))
            or source not in owner.seen
        ):
            raise ForgeError(
                "INVALID_OCCURRENCE_SOURCE",
                "An occurrence must refer to an earlier root in the same owner.",
                "model_definition",
            )
        if source in owner.joint_members or _contains_joint(
            definition_of(self).objects
        ):
            raise invalid_joint(
                "Copying attached occurrences or joint assemblies is deferred."
            )
        owner.register_occurrence(self)

    def update_poses(self, poses: OwnerPoses) -> None:
        """Snapshot the earlier source pose or start a fresh identity instance."""
        if self.source not in poses:
            raise _invalid_datum("Linked datum occurrence must retain its source.")
        pose = poses.pose_of(self.source) if self.inherit_pose else Pose()
        poses.set_pose(self, pose)

    def to_owner_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Bind the existing linked-copy payload to its exact source index."""
        return self.to_dict(indices[id(self.source)])

    def to_dict(self, source_index: int) -> dict[str, object]:
        """Serialize a model-local source reference, not a native ID."""
        result: dict[str, object] = {"type": "occurrence", "source": source_index}
        if self.name is not None:
            result["name"] = self.name
        if not self.inherit_pose:
            result["inherit_pose"] = False
        return result


@dataclass(frozen=True, eq=False)
class OccurrencePatternIR(OccurrenceOperationIR):
    """Repeat an exact earlier occurrence along an owner-frame direction."""

    source: ComponentIR | OccurrenceIR
    count: ScalarValue = field(metadata={"unit_role": ""})
    spacing: ScalarValue
    direction: tuple[float, float, float]

    def __post_init__(self) -> None:
        """Validate original-inclusive quantities without freezing expressions."""
        if not isinstance(self.source, (ComponentIR, OccurrenceIR)):
            raise _invalid_occurrence_pattern("Expected an occurrence source.")
        count = pattern_count(
            self.count, code="INVALID_OCCURRENCE_PATTERN", dimension_name="count"
        )
        spacing = pattern_scalar(
            self.spacing,
            code="INVALID_OCCURRENCE_PATTERN",
            signed=True,
            dimension_name="spacing",
        )
        if not isinstance(self.direction, tuple) or len(self.direction) != 3:
            raise _invalid_occurrence_pattern("Expected a finite XYZ direction.")
        direction = Vector(*self.direction).unit_vector()
        if not isinstance(self.count, ScalarIR):
            object.__setattr__(self, "count", float(count))
        if not isinstance(self.spacing, ScalarIR):
            object.__setattr__(self, "spacing", spacing)
        object.__setattr__(self, "direction", direction)

    def operands(self) -> OperandCollection:
        """Retain the exact original-inclusive occurrence seed."""
        return OperandCollection((OperandReference("source", self.source),))

    def validate_in_owner(self, owner: _OwnerChronology, before: int) -> None:
        """Require one earlier source and record terminal pattern membership."""
        source = id(self.source)
        if source not in owner.seen or source in owner.patterned:
            raise _invalid_occurrence_pattern(
                "Pattern requires an earlier distinct source in the same owner."
            )
        owner.patterned.add(source)

    def to_owner_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Bind the existing pattern payload to its exact source index."""
        return self.to_dict(indices[id(self.source)])

    def to_dict(self, source_index: int) -> dict[str, object]:
        """Serialize the exact authored reference and symbolic quantities."""
        return {
            "type": "occurrence_pattern",
            "source": source_index,
            "count": dimension_dict(self.count),
            "spacing": dimension_dict(self.spacing),
            "direction": list(self.direction),
        }


@dataclass(frozen=True, eq=False)
class OccurrenceDatum:
    """A cardinal datum on one exact body in a semantic occurrence path."""

    path: tuple[ComponentIR | OccurrenceIR, ...]
    shape: Shape3DIR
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
        if not isinstance(self.shape, Shape3DIR) or not any(
            item is self.shape for item in definition_of(self.path[-1]).objects
        ):
            raise _invalid_datum("Datum must refer to an exact final owned body.")
        restriction = restricted_material(self.shape)
        if restriction is RestrictedMaterial.JOINT:
            raise _invalid_datum("Joint material result has no single body datum.")
        if restriction is RestrictedMaterial.SCALED:
            raise _invalid_datum("Scale history has no supported occurrence datum.")
        if restriction in (
            RestrictedMaterial.COMPLETE_SPLIT,
            RestrictedMaterial.RETAINED_SPLIT,
        ):
            raise _invalid_datum("Split material result has no single body datum.")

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
    """Authored support and child datums for relative occurrence placement."""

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
class PlacementIR(OccurrenceOperationIR):
    """An ordered rigid placement action, not a component definition."""

    target: ComponentIR | OccurrenceIR
    operation: str
    xyz: ScalarXYZ | None = None
    rotation: tuple[float, float, float] | None = None
    relative: RelativePlacementIR | None = None

    def __post_init__(self) -> None:
        """Validate semantic action and finite coordinates."""
        if (
            not isinstance(self.target, (ComponentIR, OccurrenceIR))
            or self.operation not in {"move", "rotate", "at", "align", "on"}
            or (self.rotation is not None and self.operation != "at")
            or (
                self.operation in {"align", "on"}
                and (
                    not isinstance(self.relative, RelativePlacementIR)
                    or self.relative.mode != self.operation
                    or self.relative.child.path[0] is not self.target
                    or self.xyz is not None
                )
            )
            or (
                self.operation in {"move", "rotate", "at"}
                and (self.relative is not None or self.xyz is None)
            )
        ):
            raise ForgeError(
                "INVALID_PLACEMENT", "Invalid placement action.", "model_definition"
            )
        if self.relative is not None:
            return
        assert self.xyz is not None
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

    def operands(self) -> OperandCollection:
        """Retain the target and any exact relative-placement references."""
        items: tuple[OperandReference, ...] = (OperandReference("target", self.target),)
        if self.relative is not None:
            items += (
                OperandReference("support", self.relative.support.path[0]),
                OperandReference("support_reference", self.relative.support),
                OperandReference("child_reference", self.relative.child),
            )
        return OperandCollection(items)

    def validate_in_owner(self, owner: _OwnerChronology, before: int) -> None:
        """Require earlier participants and preserve placement chronology."""
        target = id(self.target)
        if target in owner.patterned:
            raise _invalid_occurrence_pattern(
                "Place the source before its terminal pattern."
            )
        if target in owner.joint_members:
            raise invalid_joint("Placement after attachment is deferred.")
        owner.placed.add(target)
        if target not in owner.seen:
            raise ForgeError(
                "INVALID_PLACEMENT_TARGET",
                "Placement must target an earlier root in the same owner.",
                "model_definition",
            )
        if self.relative is not None:
            if id(self.relative.support.path[0]) not in owner.seen:
                raise _invalid_datum(
                    "Relative support must be an earlier root in the same owner."
                )
            # Validate the authored references against the preceding owner state.
            self.evaluate(OwnerPoses.from_objects(owner.objects[:before]))

    def evaluate(self, poses: OwnerPoses) -> Pose:
        """Calculate this action's pose from the preceding owner state."""
        if self.target not in poses:
            raise _invalid_datum("Missing earlier occurrence placement.")
        if self.relative is not None:
            from cbpf.ir.assembly_placement import resolve_relative

            return resolve_relative(self.relative, poses)
        return poses.pose_of(self.target).apply(self)

    def update_poses(self, poses: OwnerPoses) -> None:
        """Apply this exact authored action to its earlier occurrence."""
        poses.set_pose(self.target, self.evaluate(poses))

    def to_owner_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Bind the existing placement payload to its target and support."""
        return self.to_dict(indices[id(self.target)], indices)

    def to_dict(
        self, target_index: int, indices: dict[int, int] | None = None
    ) -> dict[str, object]:
        """Serialize target reference and ordered operation."""
        result: dict[str, object] = {
            "type": "placement",
            "target": target_index,
            "operation": self.operation,
        }
        if self.xyz is not None:
            result["xyz"] = [dimension_dict(value) for value in self.xyz]
        if self.rotation is not None:
            result["rotation"] = list(self.rotation)
        if self.relative is not None:
            if indices is None:
                raise _invalid_datum("Relative placement needs an owner index.")
            result["relative"] = self.relative.to_dict(indices)
        return result


@dataclass(frozen=True)
class JointIR(OccurrenceOperationIR):
    """One native revolute relationship between exact sibling occurrences."""

    parent: ComponentIR | OccurrenceIR
    child: ComponentIR | OccurrenceIR
    parent_anchor: str | AnchorFrame
    child_anchor: str | AnchorFrame
    name: str
    value: float = 0
    limits: tuple[float, float] | None = None
    flip: bool = False

    def __post_init__(self) -> None:
        """Validate the bounded explicit revolute authoring contract."""
        if (
            not isinstance(self.parent, (ComponentIR, OccurrenceIR))
            or not isinstance(self.child, (ComponentIR, OccurrenceIR))
            or self.parent is self.child
            or not isinstance(self.name, str)
            or not self.name.strip()
            or type(self.flip) is not bool
            or type(self.value) not in (int, float)
            or not math.isfinite(self.value)
        ):
            raise invalid_joint("Expected distinct endpoints and a finite named joint.")
        object.__setattr__(self, "name", self.name.strip())
        if self.limits is not None and (
            not isinstance(self.limits, tuple)
            or len(self.limits) != 2
            or any(
                type(value) not in (int, float) or not math.isfinite(value)
                for value in self.limits
            )
            or not self.limits[0] <= self.value <= self.limits[1]
        ):
            raise invalid_joint("Joint value must be within finite ordered limits.")
        for endpoint, anchor in (
            (self.parent, self.parent_anchor),
            (self.child, self.child_anchor),
        ):
            definition = definition_of(endpoint)
            if definition.assembly or any(
                not isinstance(obj, Shape3DIR) for obj in definition.objects
            ):
                raise invalid_joint(
                    "Revolute endpoints must be solid leaf occurrences."
                )
            joint_frame(endpoint, anchor)

    def operands(self) -> OperandCollection:
        """Retain exact sibling endpoints and their authored anchor values."""
        return OperandCollection(
            (
                OperandReference("parent", self.parent),
                OperandReference("child", self.child),
                OperandReference("parent_anchor", self.parent_anchor),
                OperandReference("child_anchor", self.child_anchor),
            )
        )

    def validate_in_owner(self, owner: _OwnerChronology, before: int) -> None:
        """Validate sibling membership, attachment and joint-name chronology."""
        endpoints = {id(self.parent), id(self.child)}
        if (
            not endpoints <= owner.seen
            or endpoints & owner.joint_members
            or id(self.child) in owner.placed
            or self.name in owner.joint_names
        ):
            raise invalid_joint(
                "Joint requires earlier siblings, unique name and an unplaced child; "
                "joint chains are deferred."
            )
        owner.joint_members.update(endpoints)
        owner.joint_names.add(self.name)

    def to_owner_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Bind the existing joint payload to exact sibling indices."""
        return self.to_dict(indices)

    def to_dict(self, indices: dict[int, int]) -> dict[str, object]:
        """Serialize exact sibling indices and local anchor provenance."""
        result: dict[str, object] = {
            "type": "joint",
            "kind": "revolute",
            "parent": indices[id(self.parent)],
            "child": indices[id(self.child)],
            "parent_anchor": self.parent_anchor
            if isinstance(self.parent_anchor, str)
            else self.parent_anchor.to_dict(),
            "child_anchor": self.child_anchor
            if isinstance(self.child_anchor, str)
            else self.child_anchor.to_dict(),
            "name": self.name,
            "value": self.value,
            "flip": self.flip,
        }
        if self.limits is not None:
            result["limits"] = list(self.limits)
        return result


OwnerObject = ShapeIR | SketchIR | ComponentIR | OccurrenceOperationIR


def joint_frame(
    endpoint: ComponentIR | OccurrenceIR, anchor: str | AnchorFrame
) -> AnchorFrame:
    """Resolve the exact definition-local frame of a physical occurrence."""
    if isinstance(anchor, AnchorFrame):
        return anchor
    if isinstance(anchor, str):
        for name, frame in definition_of(endpoint).anchors:
            if name == anchor:
                return frame
    raise invalid_joint("Expected an explicit or named component-local AnchorFrame.")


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
    """Check recursive ownership; each operation validates its local chronology."""
    if used is None:
        material_ownership(objects)
    owner = _OwnerChronology(objects, set() if used is None else used)
    for index, obj in enumerate(objects):
        if isinstance(obj, OccurrenceOperationIR):
            obj.validate_in_owner(owner, index)
        elif isinstance(obj, ComponentIR):
            owner.register_occurrence(obj)
            validate_owner(obj.objects, owner.identities)


def owner_dict(objects: tuple[OwnerObject, ...]) -> list[dict[str, object]]:
    """Serialize each owner independently with ordered local indices."""
    indices = {id(obj): index for index, obj in enumerate(objects)}
    producers: dict[int, int] = {}
    return [
        obj.to_owner_dict(indices)
        if isinstance(obj, OccurrenceOperationIR)
        else _shape_role_dict(obj, producers)
        if isinstance(obj, Shape3DIR)
        else obj.to_dict()
        for obj in objects
    ]


def material_ownership(
    objects: tuple[OwnerObject, ...],
) -> tuple[dict[int, int], dict[int, Shape3DIR], set[int]]:
    """Validate exclusive material use and return transient identity accounting."""
    paths: dict[int, int] = {}
    nodes: dict[int, Shape3DIR] = {}
    partitions: set[int] = set()
    exclusive: dict[RestrictedMaterial, set[int]] = {
        RestrictedMaterial.JOINT: set(),
        RestrictedMaterial.COMPLETE_SPLIT: partitions,
        RestrictedMaterial.RETAINED_SPLIT: partitions,
        RestrictedMaterial.SCALED: set(),
    }
    role_uses: dict[int, tuple[int, set[Keep]]] = {}

    def visit(
        node: Shape3DIR,
        *,
        owner: int,
        root: bool = False,
        allowed: frozenset[RestrictedMaterial] = frozenset(),
    ) -> None:
        restriction = node.geometry.material_restriction()
        if (
            restriction is RestrictedMaterial.SCALED
            and RestrictedMaterial.SCALED not in allowed
        ):
            raise ForgeError(
                "INVALID_SCALE",
                "Scale history requires a final contiguous transform chain.",
                "model_definition",
            )
        if restriction in (
            RestrictedMaterial.COMPLETE_SPLIT,
            RestrictedMaterial.RETAINED_SPLIT,
        ) and not (
            root
            or (
                RestrictedMaterial.RETAINED_SPLIT in allowed
                and restriction is RestrictedMaterial.RETAINED_SPLIT
            )
        ):
            raise ForgeError(
                "INVALID_SPLIT",
                "Split sides support only relative Move."
                if isinstance(node.geometry, SplitSideIR)
                else "Split material result is terminal.",
                "model_definition",
            )
        key = id(node)
        count = paths.get(key, 0)
        if count >= 2:
            return
        paths[key] = count + 1
        nodes[key] = node
        if isinstance(node.geometry, SplitSideIR):
            side = node.geometry
            producer_key = id(side.producer)
            if producer_key not in role_uses:
                role_uses[producer_key] = (owner, {side.keep})
                visit(side.producer, owner=owner, root=True)
            else:
                previous_owner, roles = role_uses[producer_key]
                if previous_owner != owner or side.keep in roles:
                    raise ForgeError(
                        "INVALID_SPLIT",
                        "Split roles must be distinct in the same owner.",
                        "model_definition",
                    )
                roles.add(side.keep)
            partitions.add(key)
            return
        if restriction is not None:
            members = exclusive[restriction]
            if key not in members:
                members.update(id(member) for member in material_closure(node))
        lineage = lineage_of(node)
        use = lineage.use if lineage is not None else MaterialUse.OTHER
        continuation = frozenset(result for result in allowed if result.accepts(use))
        for dependency in material_dependencies(node):
            visit(dependency, owner=owner, allowed=continuation)

    def walk(roots: tuple[OwnerObject, ...], owner: int) -> None:
        for root in roots:
            if isinstance(root, Shape3DIR):
                visit(
                    root,
                    owner=owner,
                    root=True,
                    allowed=frozenset(
                        (RestrictedMaterial.SCALED, RestrictedMaterial.RETAINED_SPLIT)
                    ),
                )
            elif isinstance(root, ComponentIR):
                walk(root.objects, id(root))

    walk(objects, 0)
    if any(roles != {Keep.POSITIVE, Keep.NEGATIVE} for _, roles in role_uses.values()):
        raise ForgeError(
            "INVALID_SPLIT",
            "Both oriented Split roles must remain accounted for.",
            "model_definition",
        )
    for restriction, code, operation in (
        (RestrictedMaterial.JOINT, "INVALID_BOOLEAN", "Joint cut"),
        (RestrictedMaterial.COMPLETE_SPLIT, "INVALID_SPLIT", "Split"),
        (RestrictedMaterial.SCALED, "INVALID_SCALE", "Scale"),
    ):
        if any(paths[key] != 1 for key in exclusive[restriction]):
            raise ForgeError(
                code,
                f"{operation} requires exclusive material dependencies in one owner.",
                "model_definition",
            )
    return paths, nodes, set(role_uses)


@dataclass
class _OwnerChronology:
    """Transient local identity and action state for validating one owner."""

    objects: tuple[OwnerObject, ...]
    identities: set[int]
    seen: set[int] = field(default_factory=set)
    labels: set[str] = field(default_factory=set)
    joint_names: set[str] = field(default_factory=set)
    joint_members: set[int] = field(default_factory=set)
    placed: set[int] = field(default_factory=set)
    patterned: set[int] = field(default_factory=set)

    def register_occurrence(self, obj: ComponentIR | OccurrenceIR) -> None:
        """Register one exact local occurrence and a unique optional label."""
        key = id(obj)
        if key in self.identities:
            raise ForgeError(
                "INVALID_OCCURRENCE_SOURCE",
                "An authored occurrence cannot belong to multiple roots.",
                "model_definition",
            )
        self.identities.add(key)
        self.seen.add(key)
        label = label_of(obj)
        if label is not None:
            if label in self.labels:
                raise ForgeError(
                    "DUPLICATE_OCCURRENCE_NAME",
                    f"Duplicate sibling occurrence name: {label}.",
                    "model_definition",
                )
            self.labels.add(label)


def _shape_role_dict(shape: Shape3DIR, producers: dict[int, int]) -> dict[str, object]:
    """Bind role references to deterministic first-use producer declarations."""
    result = shape.to_dict()
    if isinstance(split_history(shape), SplitSideIR):
        _bind_role_payload(shape, result, producers)
    return result


def _bind_role_payload(
    shape: Shape3DIR, result: dict[str, object], producers: dict[int, int]
) -> None:
    """Bind role identity without repeating geometry serialization."""
    geometry = shape.geometry
    payload = result["geometry"]
    assert isinstance(payload, dict)
    if isinstance(geometry, SplitSideIR):
        key = id(geometry.producer)
        first = key not in producers
        index = producers.setdefault(key, len(producers))
        bound: dict[str, object] = {
            "type": "split_side",
            "role": payload["role"],
            "producer_index": index,
        }
        if first:
            bound["producer"] = payload["producer"]
        result["geometry"] = bound
    elif isinstance(geometry, Translation3DIR):
        source = payload["source"]
        assert isinstance(source, dict)
        _bind_role_payload(geometry.source, source, producers)


def _contains_joint(objects: tuple[OwnerObject, ...]) -> bool:
    return any(
        isinstance(obj, JointIR)
        or (isinstance(obj, ComponentIR) and _contains_joint(obj.objects))
        for obj in objects
    )


def _identity_index(objects: tuple[OwnerObject, ...], target: object) -> int:
    return next(index for index, item in enumerate(objects) if item is target)


def _invalid_occurrence_pattern(message: str) -> ForgeError:
    return ForgeError("INVALID_OCCURRENCE_PATTERN", message, "model_definition")


def _invalid_datum(message: str) -> ForgeError:
    return ForgeError("INVALID_OCCURRENCE_DATUM", message, "model_definition")
