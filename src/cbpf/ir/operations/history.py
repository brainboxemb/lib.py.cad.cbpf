"""Backend-neutral authored operation relationships."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from enum import Enum
from typing import TYPE_CHECKING, Generic, TypeVar, overload

from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from cbpf.ir.coordinates import ScalarXYZ
    from cbpf.ir.shape import ShapeIR
    from cbpf.shared.geometry.frame import XYZ, Frame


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


class LegacyPatternRole(Enum):
    """Existing legacy pattern-index participation on the receiver history."""

    STOP = "stop"
    SKIP = "skip"
    CUT = "cut"
    JOIN = "join"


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

    def is_material_application(self) -> bool:
        """Identify the cut/join subset independently of geometry."""
        return self.relation in (Relation.JOIN, Relation.CUT)

    def is_applied_repeat(self) -> bool:
        """Distinguish a same-receiver repeat from independent bodies."""
        return self.continuity is Continuity.SAME and self.relation in (
            Relation.PATTERN,
            Relation.MIRROR,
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


class AuthoredOperationIR(ABC):
    """Common participant contract for authored operations in any domain."""

    @abstractmethod
    def operands(self) -> OperandCollection:
        """Expose the operation's original typed participants or local addresses."""
        ...


OperationT = TypeVar("OperationT", bound=AuthoredOperationIR, covariant=True)


class OperationCollection(Generic[OperationT], ABC):
    """Read-only ordered view of original authored operations in one owner."""

    @abstractmethod
    def ordered(self) -> tuple[OperationT, ...]:
        """Return the original operation objects in authored order."""
        ...

    def __iter__(self) -> Iterator[OperationT]:
        """Iterate the exact authored operation objects."""
        return iter(self.ordered())

    def __len__(self) -> int:
        """Return the number of operations in this owner's history."""
        return len(self.ordered())

    @overload
    def __getitem__(self, index: int) -> OperationT: ...

    @overload
    def __getitem__(self, index: slice) -> tuple[OperationT, ...]: ...

    def __getitem__(self, index: int | slice) -> OperationT | tuple[OperationT, ...]:
        """Inspect original operation identity in authored order."""
        return self.ordered()[index]

    def index_of(self, operation: AuthoredOperationIR) -> int:
        """Resolve one exact operation; equal or ambiguous objects do not match."""
        matches = [index for index, item in enumerate(self) if item is operation]
        if len(matches) != 1:
            raise ValueError("Expected one exact operation in this owner.")
        return matches[0]


@dataclass(frozen=True, eq=False)
class OrderedOperationCollection(OperationCollection[OperationT]):
    """View an owner's existing ordered operation tuple without cloning objects."""

    items: tuple[OperationT, ...]

    def ordered(self) -> tuple[OperationT, ...]:
        """Retain the owner's original ordered tuple."""
        return self.items


class OperationIR(AuthoredOperationIR):
    """Common neutral solid operation; concrete geometry owns its inputs."""

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Inspect the concrete authored operation without extra history fields."""
        ...

    def lineage(self) -> Lineage | None:
        """Creation has no earlier material receiver by default."""
        return None

    def has_associative_datum(self) -> bool:
        """Identify a producer or history initiating authored datum resolution."""
        return False

    def associative_datum(
        self, owner: ShapeIR, normal: XYZ
    ) -> tuple[ScalarXYZ, Frame] | None:
        """Resolve authored support, or declare that this producer has none."""
        return None

    def material_restriction(self) -> RestrictedMaterial | None:
        """Declare a restriction introduced by this operation, if any."""
        return None

    def allows_feature_name(self) -> bool:
        """Retain the existing neutral feature-name eligibility."""
        lineage = self.lineage()
        return lineage is not None and lineage.relation is Relation.CUT

    def operation_name_receiver(self) -> ShapeIR | None:
        """Return the exact receiver eligible for an authored operation name."""
        return None

    def allows_feature_pattern(self) -> bool:
        """Retain the existing neutral repeat eligibility, not engine support."""
        lineage = self.lineage()
        return lineage is not None and (
            lineage.is_material_application() or lineage.is_applied_repeat()
        )

    def legacy_pattern_role(self) -> LegacyPatternRole:
        """Declare participation in the bounded legacy pattern index groups."""
        return LegacyPatternRole.STOP

    def allows_join_operand_reference(self) -> bool:
        """Declare eligibility as an independent authored join operand."""
        return False

    def provides_named_feature_faces(self) -> bool:
        """Declare whether a named feature supplies authored face references."""
        return False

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


def lineage_of(node: ShapeIR) -> Lineage | None:
    """Read the exact operation or output-role relationship."""
    return node.geometry.lineage()


def restricted_origin(node: ShapeIR) -> tuple[RestrictedMaterial, ShapeIR] | None:
    """Find the exact restricted result along its permitted continuation."""
    return node.operations.restricted_origin()


def restricted_material(node: ShapeIR) -> RestrictedMaterial | None:
    """Identify the existing bounded material history, not its body count."""
    origin = restricted_origin(node)
    return origin[0] if origin is not None else None


@dataclass(frozen=True, eq=False)
class ShapeOperationCollection(OperationCollection[OperationIR]):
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

    def named_operations(self) -> tuple[tuple[str, ShapeIR], ...]:
        """Resolve exact named snapshots without crossing reference boundaries."""

        def follows(link: Lineage) -> bool:
            return link.continuity is Continuity.SAME and (
                link.relation
                in (
                    Relation.CUT,
                    Relation.MODIFIER,
                    Relation.TRANSFORM,
                    Relation.MIRROR,
                    Relation.PATTERN,
                )
                or (link.relation is Relation.JOIN and not link.tools)
            )

        names: list[tuple[str, ShapeIR]] = []
        for node, lineage in self._walk(follows):
            if node.operation_name is not None:
                names.append((node.operation_name, node))
            elif (
                lineage is not None
                and lineage.relation is Relation.CUT
                and node.producer.provides_named_feature_faces()
                and node.feature_name is not None
                and not node.feature_suppressed
            ):
                names.append((node.feature_name, node))
        return tuple(names)

    def join_operands(self) -> tuple[ShapeIR, ...]:
        """Resolve the ordered independent operands of a pure join spine."""

        def follows_join(link: Lineage) -> bool:
            return link.relation is Relation.JOIN and len(link.tools) == 1

        def follows_definition(link: Lineage) -> bool:
            return link.relation in (
                Relation.COPY,
                Relation.MIRROR,
                Relation.TRANSFORM,
            )

        tools: list[ShapeIR] = []
        receiver = self.result
        for node, lineage in self._walk(follows_join):
            receiver = node
            if lineage is not None and follows_join(lineage):
                tools.append(lineage.tools[0])
        operands = (receiver, *reversed(tools))
        for operand in operands:
            origin = tuple(operand.operations._walk(follows_definition))[-1][0]
            if not origin.producer.allows_join_operand_reference():
                raise ForgeError(
                    "INVALID_EDGE_SELECTION",
                    "Expected independent operands in an uninterrupted join history.",
                    "model_definition",
                )
        if not tools:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected an ordered join history.",
                "model_definition",
            )
        return operands

    def restricted_origin(self) -> tuple[RestrictedMaterial, ShapeIR] | None:
        """Apply continuation rules to the common receiver walk."""
        allowed = frozenset(RestrictedMaterial)
        for node, lineage in self._walk(
            lambda link: link.continuity is Continuity.SAME
        ):
            restriction = node.geometry.material_restriction()
            if restriction is not None:
                return (restriction, node) if restriction in allowed else None
            if lineage is None:
                return None
            allowed = frozenset(
                restriction
                for restriction in allowed
                if restriction.accepts(lineage.use)
            )
            if not allowed:
                return None
        return None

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
    """Read dependencies from the exact operation or output-role object."""
    return node.geometry.material_dependencies()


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
    return lineage is not None and lineage.is_material_application()


def is_applied_repeat(node: ShapeIR) -> bool:
    """Distinguish same-receiver repetition from independent body results."""
    lineage = lineage_of(node)
    return lineage is not None and lineage.is_applied_repeat()


def is_pattern_source(node: ShapeIR) -> bool:
    """Identify eligible neutral applied sources, not CAD capability."""
    return node.producer.allows_feature_pattern()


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
    """Ask the producing operation whether it permits an authored name."""
    return node.producer.allows_feature_name()


def can_suppress(node: ShapeIR) -> bool:
    """Only material cut operations are eligible for suppression."""
    lineage = lineage_of(node)
    return lineage is not None and lineage.relation is Relation.CUT


def legacy_pattern_history(
    receiver: ShapeIR,
) -> tuple[tuple[ShapeIR, ...], tuple[ShapeIR, ...]]:
    """Retain the contiguous legacy cut and direct-revolve index groups."""
    cuts: list[ShapeIR] = []
    joins: list[ShapeIR] = []
    for node in receiver_history(receiver):
        role = node.producer.legacy_pattern_role()
        if role is LegacyPatternRole.STOP:
            break
        if role is LegacyPatternRole.CUT:
            cuts.append(node)
        elif role is LegacyPatternRole.JOIN:
            joins.append(node)
    return tuple(cuts), tuple(joins)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_FEATURE", message, "model_definition")
