"""Author a named component in its own local geometry scope."""

from __future__ import annotations

from collections.abc import Callable
from contextlib import AbstractContextManager
from dataclasses import dataclass, replace
from functools import wraps
from inspect import signature
from types import TracebackType
from typing import overload

from forge.frontend.authoring import (
    collect_component,
    register,
    register_placement,
    require_copy_source,
    require_final_configuration,
)
from forge.frontend.components.parameters import (
    instantiate_component,
    mark_component_factory,
    take_root_binding,
)
from forge.frontend.configuration import configuration
from forge.frontend.features.feature import Feature, feature_reference
from forge.frontend.parameters import Parameter, Scalar, dimension_value
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.sketch import active_sketch
from forge.frontend.transformations.rotation import rotation_arguments
from forge.ir.component import (
    ComponentIR,
    OccurrenceIR,
    PlacementIR,
    definition_of,
    label_of,
    occurrence_label,
)
from forge.ir.configuration import Cell, ConfigurationIR, invalid_configuration
from forge.ir.presentation import MaterialIR, rgb_color
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Axis
from forge.shared.geometry.vector import Vector


class Component:
    """Own independently authored solid shapes, not a Boolean shape."""

    def __init__(
        self,
        name: str,
        *,
        occurrence_name: str | None = None,
        material: MaterialIR | None = None,
        appearance: str | None = None,
    ) -> None:
        """Create a named, single-use component context.

        Args:
            name: User-facing component definition name.
            occurrence_name: Optional semantic label of its first occurrence.
            material: Default physical material for directly owned final bodies.
            appearance: Default explicit RGB display color for those bodies.
        """
        if not isinstance(name, str) or not name.strip():
            raise ForgeError(
                "INVALID_COMPONENT_NAME",
                "Expected a nonempty name.",
                "model_definition",
            )
        self._name = name
        self._occurrence_name = occurrence_label(occurrence_name)
        if material is not None and not isinstance(material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected a Material value.", "model_definition"
            )
        self._material = material
        self._appearance = rgb_color(appearance) if appearance is not None else None
        self._sealed = False
        self._scope: AbstractContextManager[dict[int, object]] | None = None
        self._roots: dict[int, object] = {}
        self._intent: ComponentIR | None = None
        self._configuration: ConfigurationIR | None = None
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
                if not all(
                    isinstance(obj, (Shape, Component, Occurrence, PlacementIR))
                    for obj in objects
                ):
                    raise ForgeError(
                        "INVALID_COMPONENT_CONTEXT",
                        "Only solid or component roots are supported in a component.",
                        "model_definition",
                    )
                self._intent = ComponentIR(
                    self._name,
                    tuple(
                        obj if isinstance(obj, PlacementIR) else obj.to_ir()
                        for obj in objects
                        if isinstance(obj, (Shape, Component, Occurrence, PlacementIR))
                    ),
                    self._occurrence_name,
                    self._material,
                    self._appearance,
                )
        finally:
            self._scope.__exit__(exc_type, exc, traceback)
            self._scope = None
        if exc_type is None:
            register(self)

    def with_material(self, material: MaterialIR) -> Component:
        """Assign a default physical material before exposing this definition.

        Args:
            material: Immutable Material value; body assignments take precedence.

        Returns:
            The same completed component handle.
        """
        intent = self._mutable_intent()
        if not isinstance(material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected a Material value.", "model_definition"
            )
        self._intent = replace(intent, material=material)
        return self

    def with_appearance(self, color: str) -> Component:
        """Assign a default RGB color independently of physical material.

        Args:
            color: Opaque hex RGB color; explicit body appearance wins.

        Returns:
            The same completed component handle.
        """
        intent = self._mutable_intent()
        self._intent = replace(intent, appearance=rgb_color(color))
        return self

    def configure(
        self,
        *,
        active: str,
        columns: tuple[Parameter | Feature, ...],
        rows: dict[str, tuple[Cell, ...]],
        drives: dict[str, tuple[Parameter, Cell]] | None = None,
    ) -> Component:
        """Attach one configuration to this completed final component.

        Args:
            active: Default named row.
            columns: Editable parameters or exact named features.
            rows: Ordered row values; True means a suppressed feature.
            drives: Independent checkbox overrides.

        Returns:
            The same final component.
        """
        self.to_ir()
        require_final_configuration(self)
        if self._configuration is not None:
            raise invalid_configuration("Final model already has a configuration.")
        self._configuration = configuration(active, columns, rows, drives)
        return self

    def feature(self, name: str) -> Feature:
        """Resolve one exact local named cut in this component definition."""
        return feature_reference(self.to_ir().objects, name)

    def copy(self, *, name: str | None = None) -> Occurrence:
        """Create a linked occurrence with an optional new semantic name."""
        return _copy_occurrence(self, self.to_ir(), name)

    def child(self, name: str) -> ChildReference:
        """Find a named direct child without changing its placement."""
        return ChildReference((self.to_ir(),)).child(name)

    def move(self, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> Component:
        """Translate this placement in parent axes, in mm."""
        _place(self, "move", (x, y, z))
        return self

    @overload
    def rotate(self, axis: Axis, angle: float) -> Component: ...

    @overload
    def rotate(self, *, x: float = 0, y: float = 0, z: float = 0) -> Component: ...

    def rotate(
        self,
        axis: Axis | None = None,
        angle: float | None = None,
        *,
        x: float | None = None,
        y: float | None = None,
        z: float | None = None,
    ) -> Component:
        """Rotate about this origin in parent axes using degrees.

        Args:
            axis: Principal parent axis, together with angle.
            angle: Degrees about axis.
            x: Rotation about parent X; omitted means zero.
            y: Rotation about parent Y; omitted means zero.
            z: Rotation about parent Z; omitted means zero.

        Returns:
            The same placement handle, without changing its definition.

        Raises:
            ForgeError: Invalid or mixed rotation forms, or invalid angles.
        """
        angles = rotation_arguments(axis, angle, x=x, y=y, z=z)
        _place(self, "rotate", angles)
        return self

    def at(
        self,
        x: Scalar = 0,
        y: Scalar = 0,
        z: Scalar = 0,
        *,
        rotation: tuple[float, float, float] | None = None,
    ) -> Component:
        """Set absolute origin and optionally absolute XYZ orientation."""
        _place(self, "at", (x, y, z), rotation)
        return self

    def to_ir(self) -> ComponentIR:
        """Return the completed immutable component definition."""
        if self._intent is None:
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "Complete the Component context first.",
                "model_definition",
            )
        self._sealed = True
        return self._intent

    def _mutable_intent(self) -> ComponentIR:
        if self._intent is None or self._sealed:
            raise ForgeError(
                "INVALID_COMPONENT_PRESENTATION",
                "Assign defaults after build and before exposing the definition.",
                "model_definition",
            )
        return self._intent


class Occurrence:
    """A distinct placement of an existing component definition."""

    def __init__(
        self, _source: ComponentIR | OccurrenceIR, name: str | None = None
    ) -> None:
        """Initialize an occurrence from its internal source intent."""
        self._intent = OccurrenceIR(_source, name)

    def copy(self, *, name: str | None = None) -> Occurrence:
        """Create a linked occurrence with an optional new semantic name."""
        return _copy_occurrence(self, self._intent, name)

    def feature(self, name: str) -> Feature:
        """Resolve a named cut in the shared component definition."""
        return feature_reference(definition_of(self._intent).objects, name)

    def child(self, name: str) -> ChildReference:
        """Find a named direct child in this occurrence path."""
        return ChildReference((self._intent,)).child(name)

    def move(self, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> Occurrence:
        """Translate this placement in parent axes, in mm."""
        _place(self, "move", (x, y, z))
        return self

    @overload
    def rotate(self, axis: Axis, angle: float) -> Occurrence: ...

    @overload
    def rotate(self, *, x: float = 0, y: float = 0, z: float = 0) -> Occurrence: ...

    def rotate(
        self,
        axis: Axis | None = None,
        angle: float | None = None,
        *,
        x: float | None = None,
        y: float | None = None,
        z: float | None = None,
    ) -> Occurrence:
        """Rotate about this origin in parent axes using degrees.

        Args:
            axis: Principal parent axis, together with angle.
            angle: Degrees about axis.
            x: Rotation about parent X; omitted means zero.
            y: Rotation about parent Y; omitted means zero.
            z: Rotation about parent Z; omitted means zero.

        Returns:
            The same placement handle, without changing its definition.

        Raises:
            ForgeError: Invalid or mixed rotation forms, or invalid angles.
        """
        angles = rotation_arguments(axis, angle, x=x, y=y, z=z)
        _place(self, "rotate", angles)
        return self

    def at(
        self,
        x: Scalar = 0,
        y: Scalar = 0,
        z: Scalar = 0,
        *,
        rotation: tuple[float, float, float] | None = None,
    ) -> Occurrence:
        """Set absolute origin and optionally absolute XYZ orientation."""
        _place(self, "at", (x, y, z), rotation)
        return self

    def to_ir(self) -> OccurrenceIR:
        """Return the neutral linked occurrence intent."""
        return self._intent


@dataclass(frozen=True, eq=False)
class ChildReference:
    """Read-only semantic occurrence path; no native handles or mutation."""

    path: tuple[ComponentIR | OccurrenceIR, ...]

    @property
    def name(self) -> str:
        """Return the explicit label or the definition name."""
        return label_of(self.path[-1]) or definition_of(self.path[-1]).name

    def feature(self, name: str) -> Feature:
        """Resolve one named cut in this child's shared definition."""
        return feature_reference(definition_of(self.path[-1]).objects, name)

    def child(self, name: str) -> ChildReference:
        """Select exactly one direct child by semantic name."""
        matches = [
            obj
            for obj in definition_of(self.path[-1]).objects
            if isinstance(obj, (ComponentIR, OccurrenceIR))
            and (label_of(obj) or definition_of(obj).name) == name
        ]
        if len(matches) != 1:
            raise ForgeError(
                "INVALID_CHILD_REFERENCE",
                f"Expected one child named {name!r}; found {len(matches)}.",
                "model_definition",
            )
        return ChildReference((*self.path, matches[0]))


@overload
def component(cls: type) -> Callable[..., Component]: ...


@overload
def component(
    *, name: str | None = None
) -> Callable[[type], Callable[..., Component]]: ...


def component(
    cls: type | None = None, *, name: str | None = None
) -> Callable[..., Component] | Callable[[type], Callable[..., Component]]:
    """Turn a class with build() into a component authoring factory.

    Args:
        cls: Model class with build(), a constructor or declared fields.
        name: Optional definition name instead of the class name.

    Returns:
        A component factory, or a decorator constructing such factories.
    """
    definition_name = occurrence_label(name)
    if cls is None:
        return lambda model_class: _component_factory(model_class, definition_name)
    return _component_factory(cls, definition_name)


def _component_factory(
    cls: type, definition_name: str | None
) -> Callable[..., Component]:
    if not isinstance(cls, type) or not callable(getattr(cls, "build", None)):
        raise ForgeError(
            "INVALID_COMPONENT_CLASS",
            "The component decorator expects a class with build().",
            "model_definition",
        )

    if "name" in signature(cls).parameters:
        raise ForgeError(
            "RESERVED_COMPONENT_PARAMETER",
            "The decorated constructor keyword name is reserved for the occurrence.",
            "model_definition",
        )

    @wraps(cls, updated=())
    def factory(*args: object, name: str | None = None, **kwargs: object) -> Component:
        with Component(definition_name or cls.__name__, occurrence_name=name) as part:
            instance = instantiate_component(
                cls, args, kwargs, take_root_binding(factory)
            )
            result = instance.build()
            if result is not None and (
                not isinstance(result, Shape)
                or len(part._roots) != 1
                or part._roots.get(id(result)) is not result
            ):
                raise ForgeError(
                    "INVALID_COMPONENT_BUILD",
                    "Return None or the single locally authored final Shape.",
                    "model_definition",
                )
        return part

    mark_component_factory(factory)
    return factory


def _copy_occurrence(
    source: Component | Occurrence,
    intent: ComponentIR | OccurrenceIR,
    name: str | None,
) -> Occurrence:
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_OCCURRENCE_SOURCE",
            "Copy occurrences outside a Sketch.",
            "model_definition",
        )
    require_copy_source(source)
    result = Occurrence(intent, name)
    register(result)
    return result


def _place(
    target: Component | Occurrence,
    operation: str,
    xyz: tuple[Scalar, Scalar, Scalar],
    rotation: tuple[float, float, float] | None = None,
) -> None:
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Place occurrences outside a Sketch.",
            "model_definition",
        )
    x, y, z = (dimension_value(value) for value in xyz)
    orientation = None
    if rotation is not None:
        if not isinstance(rotation, tuple) or len(rotation) != 3:
            raise ForgeError(
                "INVALID_PLACEMENT",
                "Rotation must be an XYZ degree tuple.",
                "model_definition",
            )
        vector = Vector(*rotation)
        orientation = (vector.x, vector.y, vector.z)
    action = PlacementIR(target.to_ir(), operation, (x, y, z), orientation)
    register_placement(target, action)
