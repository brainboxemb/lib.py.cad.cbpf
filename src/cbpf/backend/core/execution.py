"""Owner-local execution identities, independent of the CAD adapter."""

from collections.abc import Hashable
from typing import Generic, TypeVar

from cbpf.shared.diagnostics import ForgeError

BodyHandle = TypeVar("BodyHandle", bound=Hashable)
FeatureHandle = TypeVar("FeatureHandle", bound=Hashable)


class BodyExecution(Generic[BodyHandle, FeatureHandle]):
    """Track ordered observed body results within one execution owner."""

    def __init__(self) -> None:
        """Start an empty owner-local execution scope."""
        self._results: list[tuple[BodyHandle, ...] | None] = []
        self._live: dict[BodyHandle, int] = {}
        self._features: dict[int, FeatureHandle] = {}

    @property
    def live(self) -> frozenset[BodyHandle]:
        """Return the current immutable view of observed live identities."""
        return frozenset(self._live)

    def operand(self, index: int | None) -> BodyHandle | None:
        """Resolve exactly one live body from an earlier operation."""
        if index is None:
            return None
        if not 0 <= index < len(self._results):
            raise _invalid("Missing earlier operation result.")
        identities = self._results[index]
        if (
            identities is None
            or len(identities) != 1
            or self._live.get(identities[0]) != index
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Operation requires exactly one live operand body.",
                "backend_execution",
            )
        return identities[0]

    def operands(self, index: int) -> tuple[BodyHandle, ...]:
        """Resolve the complete ordered, nonempty live result of an operation."""
        if not 0 <= index < len(self._results):
            raise _invalid("Missing earlier operation result.")
        identities = self._results[index]
        if not identities or any(
            self._live.get(handle) != index for handle in identities
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Operation requires the complete live operand set.",
                "backend_execution",
            )
        return identities

    def fixed_operands(self, indices: tuple[int, ...]) -> tuple[BodyHandle, ...]:
        """Resolve distinct current scalar results in authored order.

        The planner owns eligibility for fixed membership across saved edits.
        Observed singleton cardinality alone does not establish that intent.
        """
        if (
            len(indices) < 2
            or any(type(index) is not int for index in indices)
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
        members = identities if identities is not None else ()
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
        self._live.update((handle, index) for handle in observed)
        self._results.append(identities)
        if feature is not None:
            self._features[index] = feature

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

    def final(self, roots: tuple[int, ...]) -> tuple[BodyHandle, ...]:
        """Require the planned roots to account for every surviving body."""
        if any(not 0 <= root < len(self._results) for root in roots):
            raise _invalid("Missing model root result.")
        if len(roots) != len(set(roots)):
            raise _invalid("Duplicate model root result.")
        result: list[BodyHandle] = []
        for root in roots:
            identities = self._results[root]
            if identities is None or any(
                self._live.get(handle) != root for handle in identities
            ):
                raise _invalid("Model root is not a current material result.")
            result.extend(identities)
        if self._live.keys() != set(result):
            raise _invalid("Unexpected surviving model results.")
        return tuple(result)


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
