"""Backend-neutral authored operation relationships."""

from __future__ import annotations

from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from enum import Enum
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.keep import Keep

if TYPE_CHECKING:
    from cbpf.ir.shape import ShapeIR


class Relation(str, Enum):
    """Distinguish material application from other receiver relationships."""

    JOIN = "join"
    CUT = "cut"
    INTERSECT = "intersect"
    MODIFIER = "modifier"
    TRANSFORM = "transform"
    PATTERN = "pattern"
    COPY = "copy"
    MIRROR = "mirror"
    PARTITION = "partition"
    ATTACH = "attach"
    ALIGN = "align"


class Continuity(str, Enum):
    """Distinguish operations on one receiver from independent body lineages."""

    SAME = "same"
    BOUNDARY = "boundary"


class SourceContinuity(Enum):
    """Describe authored source identity, not evaluated topology survival."""

    STOP = "stop"
    RETAIN = "retain"
    DEFINITION = "definition"


class MaterialUse(Enum):
    """Distinguish the existing continuation demands of a material operation."""

    OTHER = "other"
    MOVE = "move"
    ROTATE = "rotate"
    SCALE = "scale"


class RestrictedMaterial(Enum):
    """Current bounded continuation of an already authored material result."""

    SCALED = "scaled"
    RETAINED_SPLIT = "retained_split"
    COMPLETE_SPLIT = "complete_split"
    JOINT = "joint"

    def accepts(self, use: MaterialUse) -> bool:
        """One rule shared by authoring, owner validation and command planning."""
        if self is RestrictedMaterial.SCALED:
            return use in (MaterialUse.MOVE, MaterialUse.ROTATE, MaterialUse.SCALE)
        return self is RestrictedMaterial.RETAINED_SPLIT and use is MaterialUse.MOVE


@dataclass(frozen=True)
class Lineage:
    """Exact authored receiver, dependencies and operation relationship."""

    receiver: ShapeIR
    tools: tuple[ShapeIR, ...] = ()
    source_keys: tuple[object, ...] = field(default=(), compare=False, repr=False)
    relation: Relation = Relation.MODIFIER
    continuity: Continuity = Continuity.SAME
    use: MaterialUse = field(default=MaterialUse.OTHER, compare=False)
    source_continuity: SourceContinuity = field(
        default=SourceContinuity.STOP, compare=False
    )


@dataclass(frozen=True)
class OperandReference:
    """One exact authored participant with its semantic role."""

    role: str
    value: object


@dataclass(frozen=True)
class OperandCollection:
    """Ordered immutable view over the operation's original typed operands."""

    items: tuple[OperandReference, ...] = ()

    def by_role(self, role: str) -> tuple[object, ...]:
        """Retain original order and object identity for one role."""
        return tuple(item.value for item in self.items if item.role == role)


class OperationIR:
    """Common neutral solid operation; concrete geometry owns its inputs."""

    def lineage(self) -> Lineage | None:
        """Creation has no earlier material receiver by default."""
        return None

    def auxiliary_operands(self) -> tuple[OperandReference, ...]:
        """Return authored non-material inputs in semantic order."""
        return ()

    def operands(self) -> OperandCollection:
        """Expose material participants and other inputs without storing copies."""
        lineage = self.lineage()
        material: tuple[OperandReference, ...] = ()
        if lineage is not None:
            role = (
                "support"
                if lineage.relation in (Relation.ATTACH, Relation.ALIGN)
                else "tool"
            )
            material = (
                OperandReference("receiver", lineage.receiver),
                *(OperandReference(role, tool) for tool in lineage.tools),
            )
        return OperandCollection((*material, *self.auxiliary_operands()))

    def material_dependencies(self) -> tuple[ShapeIR, ...]:
        """Expose exact material dependencies without resolving selectors."""
        lineage = self.lineage()
        return () if lineage is None else (lineage.receiver, *lineage.tools)


@runtime_checkable
class LineageProvider(Protocol):
    """Internal relationship contract independent of authored origin behavior."""

    def lineage(self) -> Lineage | None:
        """Return this geometry's authored receiver relationship."""
        ...


def lineage_of(node: ShapeIR) -> Lineage | None:
    """Read the authored relationship, if this geometry has a receiver."""
    geometry = node.geometry
    if isinstance(geometry, LineageProvider):
        return geometry.lineage()
    return None


def restricted_origin(node: ShapeIR) -> tuple[RestrictedMaterial, ShapeIR] | None:
    """Find the exact restricted result along its permitted continuation."""
    from cbpf.ir.shape import JointCutIR, ScaleIR, SplitIR, SplitSideIR

    allowed = frozenset(RestrictedMaterial)
    while allowed:
        geometry = node.geometry
        if isinstance(geometry, ScaleIR):
            restriction = RestrictedMaterial.SCALED
        elif isinstance(geometry, (SplitIR, SplitSideIR)):
            restriction = (
                RestrictedMaterial.COMPLETE_SPLIT
                if geometry.keep is Keep.BOTH
                else RestrictedMaterial.RETAINED_SPLIT
            )
        elif isinstance(geometry, JointCutIR):
            restriction = RestrictedMaterial.JOINT
        else:
            lineage = lineage_of(node)
            if lineage is None or lineage.continuity is Continuity.BOUNDARY:
                return None
            allowed = frozenset(
                restriction
                for restriction in allowed
                if restriction.accepts(lineage.use)
            )
            node = lineage.receiver
            continue
        return (restriction, node) if restriction in allowed else None
    return None


def restricted_material(node: ShapeIR) -> RestrictedMaterial | None:
    """Identify the existing bounded material history, not its body count."""
    origin = restricted_origin(node)
    return origin[0] if origin is not None else None


@dataclass(frozen=True, eq=False)
class OperationCollection:
    """A read-only receiver-history view over one immutable material result."""

    result: ShapeIR

    def snapshots(self, *, include_creation: bool = True) -> Iterator[ShapeIR]:
        """Yield exact result snapshots newest first, stopping at boundaries."""
        for node, lineage in self._walk(
            lambda link: link.continuity is Continuity.SAME
        ):
            if lineage is not None or include_creation:
                yield node

    def ordered(self) -> tuple[OperationIR, ...]:
        """Return the original operation objects in oldest-first order."""
        return tuple(node.producer for node in reversed(tuple(self.snapshots())))

    def source_path(
        self, role: str, *, include_definition: bool = False
    ) -> tuple[ShapeIR, ...]:
        """Locate an authored source role along its declared receiver links."""

        def follows(link: Lineage) -> bool:
            return link.source_continuity is SourceContinuity.RETAIN or (
                include_definition
                and link.source_continuity is SourceContinuity.DEFINITION
            )

        path: list[ShapeIR] = []
        for node, _ in self._walk(follows):
            path.append(node)
            if node.producer.operands().by_role(role):
                return tuple(path)
        return ()

    def _walk(
        self, follow: Callable[[Lineage], bool]
    ) -> Iterator[tuple[ShapeIR, Lineage | None]]:
        """Own one identity-safe walk with an explicit continuation policy."""
        seen: set[int] = set()
        current = self.result
        while True:
            if id(current) in seen:
                raise _invalid("Cyclic receiver history.")
            seen.add(id(current))
            lineage = lineage_of(current)
            yield current, lineage
            if lineage is None or not follow(lineage):
                return
            current = lineage.receiver


def receiver_history(node: ShapeIR) -> Iterator[ShapeIR]:
    """Retain legacy operation offsets, excluding the creation snapshot."""
    return node.operations.snapshots(include_creation=False)


def material_dependencies(node: ShapeIR) -> tuple[ShapeIR, ...]:
    """Use the operation contract, or the exact dependency of an output view."""
    geometry = node.geometry
    if isinstance(geometry, OperationIR):
        return geometry.material_dependencies()
    lineage = lineage_of(node)
    return () if lineage is None else (lineage.receiver, *lineage.tools)


def material_closure(node: ShapeIR) -> tuple[ShapeIR, ...]:
    """Return unique material dependencies in first-use order, by identity."""
    members: dict[int, ShapeIR] = {}

    def visit(current: ShapeIR) -> None:
        key = id(current)
        if key in members:
            return
        members[key] = current
        for dependency in material_dependencies(current):
            visit(dependency)

    visit(node)
    return tuple(members.values())


def operation_matches(receiver: ShapeIR, source_key: object) -> tuple[ShapeIR, ...]:
    """Find exact authored applications, newest first, independently of use.

    A result snapshot identifies itself; an operand key may match several
    applications. The caller decides which applications are admissible.
    """
    matches = []
    for node in receiver_history(receiver):
        lineage = lineage_of(node)
        if lineage is not None and (
            node is source_key or any(key is source_key for key in lineage.source_keys)
        ):
            matches.append(node)
    return tuple(matches)


def is_material_application(node: ShapeIR) -> bool:
    """Identify the existing applied material cut/join subset."""
    lineage = lineage_of(node)
    return lineage is not None and lineage.relation in (Relation.JOIN, Relation.CUT)


def is_applied_repeat(node: ShapeIR) -> bool:
    """Distinguish same-receiver repetition from independent body results."""
    lineage = lineage_of(node)
    return (
        lineage is not None
        and lineage.continuity is Continuity.SAME
        and lineage.relation in (Relation.PATTERN, Relation.MIRROR)
    )


def is_pattern_source(node: ShapeIR) -> bool:
    """Identify eligible neutral applied sources, not CAD capability."""
    from cbpf.ir.shape import EdgeModifierIR

    return (
        is_material_application(node)
        or isinstance(node.geometry, EdgeModifierIR)
        or is_applied_repeat(node)
    )


def resolve_applied(
    receiver: ShapeIR,
    source_key: object,
    *,
    eligible: Callable[[ShapeIR], bool] = is_material_application,
) -> ShapeIR:
    """Resolve exactly one application under the requesting use's policy."""
    matches = [
        node for node in operation_matches(receiver, source_key) if eligible(node)
    ]
    if len(matches) != 1:
        raise _invalid("Expected exactly one applied cut or join source.")
    return matches[0]


def history_offset(
    receiver: ShapeIR,
    target: ShapeIR,
    *,
    eligible: Callable[[ShapeIR], bool] = is_material_application,
) -> int:
    """Return the exact receiver-spine offset of an eligible operation."""
    for offset, node in enumerate(receiver_history(receiver)):
        if node is target and eligible(node):
            return offset
    raise _invalid("Expected an eligible operation in receiver history.")


def at_history_offset(
    receiver: ShapeIR,
    offset: int,
    *,
    eligible: Callable[[ShapeIR], bool] = is_material_application,
) -> ShapeIR:
    """Return the eligible operation at a nonnegative receiver-spine offset."""
    if type(offset) is int and offset >= 0:
        for index, node in enumerate(receiver_history(receiver)):
            if index == offset:
                if eligible(node):
                    return node
                break
    raise _invalid("Expected an eligible operation at the receiver history offset.")


def operation_offsets(
    receiver: ShapeIR,
    targets: tuple[ShapeIR, ...],
    *,
    eligible: Callable[[ShapeIR], bool] = is_material_application,
) -> tuple[int, ...]:
    """Encode exact selected operations in their original timeline order."""
    if not targets:
        raise _invalid("Expected applied sources.")
    refs = tuple(
        history_offset(receiver, target, eligible=eligible) for target in targets
    )
    if len(set(refs)) != len(refs):
        raise _invalid("Expected distinct applied operation sources.")
    return tuple(sorted(refs, reverse=True))


def resolve_operation_refs(
    receiver: ShapeIR,
    refs: tuple[int, ...],
    *,
    eligible: Callable[[ShapeIR], bool] = is_material_application,
) -> tuple[ShapeIR, ...]:
    """Resolve distinct receiver offsets to exact snapshots, oldest first."""
    if (
        not isinstance(refs, tuple)
        or not refs
        or any(type(ref) is not int or ref < 0 for ref in refs)
        or len(set(refs)) != len(refs)
    ):
        raise _invalid("Expected distinct applied operation selectors.")
    return tuple(
        at_history_offset(receiver, ref, eligible=eligible)
        for ref in sorted(refs, reverse=True)
    )


def can_name(node: ShapeIR) -> bool:
    """Allow explicit naming of a Box creation, cut or direct revolve join."""
    from cbpf.ir.primitives3d.box import BoxIR
    from cbpf.ir.shape import BooleanIR

    geometry = node.geometry
    return (
        isinstance(geometry, BoxIR)
        or can_suppress(node)
        or (isinstance(geometry, BooleanIR) and geometry.is_direct_revolve_join())
    )


def can_suppress(node: ShapeIR) -> bool:
    """Only material cut operations are eligible for suppression."""
    lineage = lineage_of(node)
    return lineage is not None and lineage.relation is Relation.CUT


def legacy_pattern_history(
    receiver: ShapeIR,
) -> tuple[tuple[ShapeIR, ...], tuple[ShapeIR, ...]]:
    """Retain the contiguous legacy cut and direct-revolve index groups."""
    from cbpf.ir.primitives3d.hole import HoleIR
    from cbpf.ir.shape import BooleanIR

    cuts: list[ShapeIR] = []
    joins: list[ShapeIR] = []
    for node in receiver_history(receiver):
        geometry = node.geometry
        if not isinstance(geometry, (BooleanIR, HoleIR)):
            break
        if geometry.lineage().relation is Relation.CUT:
            cuts.append(node)
        elif isinstance(geometry, BooleanIR) and geometry.is_direct_revolve_join():
            joins.append(node)
    return tuple(cuts), tuple(joins)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_FEATURE", message, "model_definition")
