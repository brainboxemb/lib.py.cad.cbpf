"""Owner-local execution identities, independent of the CAD adapter."""

from collections.abc import Hashable
from dataclasses import dataclass
from typing import Generic, TypeVar

from cbpf.shared.diagnostics import ForgeError

BodyHandle = TypeVar("BodyHandle", bound=Hashable)
FeatureHandle = TypeVar("FeatureHandle", bound=Hashable)


@dataclass(frozen=True)
class ResultRef:
    """An authored output role of one owner-local operation."""

    producer: int
    role: str

    def __post_init__(self) -> None:
        """Require a valid producer and a nonempty logical role."""
        if (
            type(self.producer) is not int
            or self.producer < 0
            or not isinstance(self.role, str)
            or not self.role
            or self.role.strip() != self.role
        ):
            raise _invalid("Invalid logical result reference.")


ResultKey = int | ResultRef


def valid_result_key(key: object) -> bool:
    """Recognize an exact producer or output-role key, not a boolean index."""
    return isinstance(key, ResultRef) or (type(key) is int and key >= 0)


def result_producer(key: ResultKey) -> int:
    """Read the operation index for metadata, without changing material identity."""
    return key.producer if isinstance(key, ResultRef) else key


def result_keys_overlap(first: ResultKey, second: ResultKey) -> bool:
    """An aggregate overlaps its roles; two exact roles overlap only if equal."""
    return result_producer(first) == result_producer(second) and (
        not isinstance(first, ResultRef)
        or not isinstance(second, ResultRef)
        or first == second
    )


class BodyExecution(Generic[BodyHandle, FeatureHandle]):
    """Track ordered observed body results within one execution owner."""

    def __init__(self) -> None:
        """Start an empty owner-local execution scope."""
        self._results: list[dict[str | None, tuple[BodyHandle, ...] | None]] = []
        self._live: dict[BodyHandle, ResultKey] = {}
        self._features: dict[int, FeatureHandle] = {}

    @property
    def live(self) -> frozenset[BodyHandle]:
        """Return the current immutable view of observed live identities."""
        return frozenset(self._live)

    def operand(self, index: ResultKey | None) -> BodyHandle | None:
        """Resolve exactly one live body from an earlier logical result."""
        if index is None:
            return None
        identities = self._members(index, aggregate=False)
        if identities is None or len(identities) != 1:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Operation requires exactly one live operand body.",
                "backend_execution",
            )
        return identities[0]

    def operands(self, index: ResultKey) -> tuple[BodyHandle, ...]:
        """Resolve the complete ordered, nonempty live material result."""
        identities = self._members(index, aggregate=True)
        if not identities:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Operation requires the complete live operand set.",
                "backend_execution",
            )
        return identities

    def fixed_operands(self, indices: tuple[ResultKey, ...]) -> tuple[BodyHandle, ...]:
        """Resolve distinct current scalar results in authored order.

        The planner owns eligibility for fixed membership across saved edits.
        Observed singleton cardinality alone does not establish that intent.
        """
        if (
            len(indices) < 2
            or any(not valid_result_key(index) for index in indices)
            or len(set(indices)) != len(indices)
        ):
            raise _invalid("Expected distinct fixed operand results.")
        members: list[BodyHandle] = []
        for index in indices:
            handle = self.operand(index)
            if handle is None:
                raise _invalid("Missing fixed operand body.")
            members.append(handle)
        return tuple(members)

    def record(
        self,
        identities: tuple[BodyHandle, ...] | None,
        *,
        consumed: tuple[BodyHandle, ...] = (),
        feature: FeatureHandle | None = None,
    ) -> None:
        """Commit a material result or no-result operation and optional feature."""
        self._record({None: identities}, consumed, feature)

    def record_roles(
        self,
        roles: tuple[tuple[str, tuple[BodyHandle, ...]], ...],
        *,
        consumed: tuple[BodyHandle, ...] = (),
        feature: FeatureHandle | None = None,
    ) -> None:
        """Commit disjoint nonempty output roles of one operation atomically."""
        if (
            len(roles) < 2
            or len({role for role, _ in roles}) != len(roles)
            or any(
                not isinstance(role, str)
                or not role
                or role.strip() != role
                or not members
                for role, members in roles
            )
        ):
            raise _invalid("Invalid disjoint result roles.")
        groups: dict[str | None, tuple[BodyHandle, ...] | None] = {
            role: members for role, members in roles
        }
        self._record(groups, consumed, feature)

    def record_feature(self, index: int, handle: FeatureHandle) -> None:
        """Bind the current operation to its observed feature identity."""
        if index != len(self._results) or index in self._features or handle is None:
            raise _invalid("Invalid named feature identity.")
        self._features[index] = handle

    def feature(self, index: int) -> FeatureHandle:
        """Resolve a feature produced by an earlier operation."""
        if index not in self._features or not 0 <= index < len(self._results):
            raise _invalid("Missing named feature identity.")
        return self._features[index]

    def final(self, roots: tuple[ResultKey, ...]) -> tuple[BodyHandle, ...]:
        """Require disjoint current roots to account for every surviving body."""
        if len(roots) != len(set(roots)):
            raise _invalid("Duplicate model root result.")
        result: list[BodyHandle] = []
        seen: set[BodyHandle] = set()
        for root in roots:
            identities = self._members(root, aggregate=True)
            if identities is None:
                raise _invalid("Model root is not a current material result.")
            if seen.intersection(identities):
                raise _invalid("Overlapping model root results.")
            seen.update(identities)
            result.extend(identities)
        if self._live.keys() != seen:
            raise _invalid("Unexpected surviving model results.")
        return tuple(result)

    def _members(
        self, key: ResultKey, *, aggregate: bool
    ) -> tuple[BodyHandle, ...] | None:
        """Resolve current material without treating an aggregate as scalar."""
        if not valid_result_key(key):
            raise _invalid("Missing earlier operation result.")
        index = result_producer(key)
        if not 0 <= index < len(self._results):
            raise _invalid("Missing earlier operation result.")
        groups = self._results[index]
        if isinstance(key, ResultRef):
            members = groups.get(key.role)
            if members is None or any(self._live.get(h) != key for h in members):
                return None
            return members
        if None in groups:
            members = groups[None]
            if members is None or any(self._live.get(h) != index for h in members):
                return None
            return members
        if not aggregate:
            return None
        result: list[BodyHandle] = []
        for role, members in groups.items():
            assert role is not None and members is not None
            owner = ResultRef(index, role)
            if any(self._live.get(h) != owner for h in members):
                return None
            result.extend(members)
        return tuple(result)

    def _record(
        self,
        groups: dict[str | None, tuple[BodyHandle, ...] | None],
        consumed: tuple[BodyHandle, ...],
        feature: FeatureHandle | None,
    ) -> None:
        members = tuple(
            handle for result in groups.values() if result for handle in result
        )
        removed, observed = set(consumed), set(members)
        if (
            len(removed) != len(consumed)
            or not removed <= self._live.keys()
            or len(observed) != len(members)
            or None in observed
            or observed.intersection(self._live.keys() - removed)
        ):
            raise _invalid("Inconsistent observed body identities.")
        index = len(self._results)
        if feature is not None and index in self._features:
            raise _invalid("Invalid named feature identity.")
        # All body and feature validation precedes any ledger mutation.
        for handle in removed:
            del self._live[handle]
        for role, result in groups.items():
            if result:
                key: ResultKey = index if role is None else ResultRef(index, role)
                self._live.update((handle, key) for handle in result)
        self._results.append(groups)
        if feature is not None:
            self._features[index] = feature


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
