"""Explicit named history references, initially for one authored cut."""

from __future__ import annotations

from contextvars import ContextVar, Token
from dataclasses import replace
from types import TracebackType

from forge.ir.configuration import local_features
from forge.ir.shape import BooleanIR, HoleIR, ShapeIR, body_label
from forge.shared.diagnostics import ForgeError


class Feature:
    """Context handle referring to one authored cut, not its body result."""

    def __init__(self, name: str, *, suppressed: bool = False) -> None:
        """Initialize an unbound semantic feature label."""
        label = body_label(name)
        if label is None:
            raise _invalid("Expected a feature name.")
        if type(suppressed) is not bool:
            raise _invalid("Suppressed must be bool.")
        self._suppressed = suppressed
        self._name = label
        self._intent: ShapeIR | None = None
        self._token: Token[Feature | None] | None = None

    def __enter__(self) -> Feature:
        """Begin the scope for exactly one cut."""
        if _ACTIVE.get() is not None or self._intent is not None:
            raise _invalid("Feature contexts cannot nest or be reused.")
        self._token = _ACTIVE.set(self)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        """Restore the prior context and reject empty feature scopes."""
        assert self._token is not None
        _ACTIVE.reset(self._token)
        self._token = None
        if exc_type is None and self._intent is None:
            raise _invalid(
                "Feature context must contain one cut or native revolve join."
            )

    def _configuration_target(self) -> ShapeIR:
        """Return the exact completed history operation for internal authoring."""
        if self._intent is None or self._token is not None:
            raise _invalid("Complete the feature context before configuring it.")
        return self._intent

    def _reference(self, source: ShapeIR) -> str:
        """Resolve this exact authored operation on the source's left history."""
        if self._intent is not None and self._token is None:
            current = source
            while True:
                if current is self._intent:
                    return self._name
                if isinstance(current.geometry, HoleIR):
                    current = current.geometry.source
                elif isinstance(current.geometry, BooleanIR):
                    current = current.geometry.left
                else:
                    break
        raise _invalid("Feature must be a completed operation in this body history.")


_ACTIVE: ContextVar[Feature | None] = ContextVar("feature", default=None)


def feature(name: str, *, suppressed: bool = False) -> Feature:
    """Name one cut and optionally suppress its native history feature.

    Args:
        name: Owner-local semantic feature label.
        suppressed: Initial native suppression state (for cuts).
    """
    return Feature(name, suppressed=suppressed)


def feature_reference(objects: tuple[object, ...], name: str) -> Feature:
    """Resolve exactly one local authored feature in a completed definition."""
    matches = [shape for shape in local_features(objects) if shape.feature_name == name]
    if len(matches) != 1:
        raise _invalid(f"Expected one feature named {name!r}; found {len(matches)}.")
    target = matches[0]
    result = Feature(name, suppressed=target.feature_suppressed)
    result._intent = target
    return result


def capture_feature(intent: ShapeIR) -> ShapeIR:
    """Attach the active semantic label to the exact authored operation."""
    (prepared,), scope = prepare_capture((intent,))
    if scope is not None:
        scope._intent = prepared
    return prepared


def prepare_capture(
    intents: tuple[ShapeIR, ...],
) -> tuple[tuple[ShapeIR, ...], Feature | None]:
    """Validate a complete application without mutating the active Feature."""
    scope = _ACTIVE.get()
    if scope is None:
        return intents, None
    if len(intents) != 1 or scope._intent is not None:
        raise _invalid(
            "Feature context requires one cut or native revolve join; author helpers outside."
        )
    (intent,) = intents
    if not isinstance(intent.geometry, HoleIR) and (
        not isinstance(intent.geometry, BooleanIR)
        or (
            intent.geometry.operation != "cut"
            and not intent.geometry.is_direct_revolve_join()
        )
    ):
        raise _invalid(
            "Feature context requires one cut or native revolve join; author helpers outside."
        )
    result = replace(
        intent, feature_name=scope._name, feature_suppressed=scope._suppressed
    )
    return (result,), scope


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_FEATURE", message, "model_definition")
