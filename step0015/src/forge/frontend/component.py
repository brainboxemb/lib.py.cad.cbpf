"""Author a named component in its own local geometry scope."""

from __future__ import annotations

from contextlib import AbstractContextManager
from types import TracebackType

from forge.frontend.authoring import collect_component, register
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.sketch import active_sketch
from forge.ir.component import ComponentIR
from forge.shared.diagnostics import ForgeError


class Component:
    """Own independently authored solid shapes, not a Boolean shape."""

    def __init__(self, name: str) -> None:
        """Create a named, single-use component context.

        Args:
            name: User-facing component name.
        """
        if not isinstance(name, str) or not name.strip():
            raise ForgeError(
                "INVALID_COMPONENT_NAME",
                "Expected a nonempty name.",
                "model_definition",
            )
        self._name = name
        self._scope: AbstractContextManager[dict[int, object]] | None = None
        self._roots: dict[int, object] = {}
        self._intent: ComponentIR | None = None
        self._used = False

    def __enter__(self) -> Component:
        """Start a local authoring scope."""
        if self._used or active_sketch() is not None:
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "Cannot reuse a component or open one in a Sketch.",
                "model_definition",
            )
        scope = collect_component()
        self._roots = scope.__enter__()
        self._scope = scope
        self._used = True
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Freeze only successful solid roots and restore the parent scope."""
        assert self._scope is not None
        try:
            if exc_type is None:
                objects = tuple(self._roots.values())
                if not all(isinstance(obj, Shape) for obj in objects):
                    raise ForgeError(
                        "INVALID_COMPONENT_CONTEXT",
                        "Only solid roots are supported in a component.",
                        "model_definition",
                    )
                self._intent = ComponentIR(
                    self._name,
                    tuple(obj.to_ir() for obj in objects if isinstance(obj, Shape)),
                )
        finally:
            self._scope.__exit__(exc_type, exc, traceback)
            self._scope = None
        if exc_type is None:
            register(self)

    def to_ir(self) -> ComponentIR:
        """Return the completed immutable component definition."""
        if self._intent is None:
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "Complete the Component context first.",
                "model_definition",
            )
        return self._intent
