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
        self._results: list[tuple[BodyHandle, ...]] = []
        self._live: set[BodyHandle] = set()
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
        if len(identities) != 1 or identities[0] not in self._live:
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
        if not identities or not set(identities) <= self._live:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Operation requires the complete live operand set.",
                "backend_execution",
            )
        return identities

    def record(
        self,
        identities: tuple[BodyHandle, ...],
        *,
        consumed: tuple[BodyHandle, ...] = (),
        feature: FeatureHandle | None = None,
    ) -> None:
        """Commit validated body and optional feature identities together."""
        removed, observed = set(consumed), set(identities)
        if (
            len(removed) != len(consumed)
            or not removed <= self._live
            or len(observed) != len(identities)
            or None in observed
            or observed.intersection(self._live - removed)
        ):
            raise _invalid("Inconsistent observed body identities.")
        index = len(self._results)
        if feature is not None and index in self._features:
            raise _invalid("Invalid named feature identity.")
        # All body and feature validation precedes any ledger mutation.
        self._live.difference_update(removed)
        self._live.update(observed)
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
        result = tuple(handle for root in roots for handle in self._results[root])
        if len(result) != len(set(result)) or self._live != set(result):
            raise _invalid("Unexpected surviving model results.")
        return result


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
