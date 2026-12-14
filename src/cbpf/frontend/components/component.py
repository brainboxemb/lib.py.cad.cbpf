"""Author a named component in its own local geometry scope."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from contextlib import AbstractContextManager
from dataclasses import dataclass, replace
from functools import wraps
from inspect import getattr_static, signature
from types import TracebackType
from typing import Protocol, TypeVar, cast, overload

from cbpf.frontend.authoring import (
    active_owner_roots,
    atomic_registration,
    collect_component,
    find_definition,
    register,
    register_placement,
    remember_definition,
    require_copy_source,
    require_final_configuration,
    require_final_drawing,
    require_final_exploded,
    require_root_occurrence_pattern,
)
from cbpf.frontend.bodies.shape import Shape
from cbpf.frontend.components.parameters import (
    Declaration,
    instance_arguments,
    instantiate_component,
    mark_component_factory,
    take_root_binding,
)
from cbpf.frontend.components.properties import ComponentProperties
from cbpf.frontend.configuration import configuration
from cbpf.frontend.features.feature import Feature, feature_reference
from cbpf.frontend.parameters import Parameter, Scalar, dimension_value
from cbpf.frontend.parameters.compensation import Compensation
from cbpf.frontend.parameters.edits import parameter_edit
from cbpf.frontend.sketch import active_sketch
from cbpf.frontend.transformations.rotation import rotation_arguments
from cbpf.ir.assembly_placement import resolve_relative
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceDatum,
    OccurrenceIR,
    OccurrencePatternIR,
    PlacementIR,
    RelativePlacementIR,
    definition_of,
    label_of,
    occurrence_label,
    validate_owner,
)
from cbpf.ir.configuration import Cell, ConfigurationIR, invalid_configuration
from cbpf.ir.drawing import (
    DrawingDimension,
    DrawingIR,
    DrawingNote,
    DrawingRevision,
    DrawingView,
    invalid_drawing,
)
from cbpf.ir.exploded_view import (
    ExplodedMoveIR,
    ExplodedViewIR,
    invalid_exploded,
    occurrence_paths,
    validate_exploded_views,
)
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.presentation import MaterialIR, rgb_color
from cbpf.ir.shape import ShapeIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis
from cbpf.shared.geometry.anchor_frame import AnchorFrame, invalid_joint
from cbpf.shared.geometry.vector import Vector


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
        self._parameter_edits: tuple[ParameterEditIR, ...] = ()
        self._drawings: tuple[DrawingIR, ...] = ()
        self._used = False
        self._anchors: tuple[tuple[str, AnchorFrame], ...] = ()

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
                self._validate_roots(objects)
                switches = [
                    obj._configuration
                    for obj in objects
                    if isinstance(obj, (Shape, Component))
                    and obj._configuration is not None
                ]
                if switches:
                    if (
                        any(not config.switches for config in switches)
                        or self._configuration is not None
                    ):
                        raise invalid_configuration(
                            "Cannot combine automatic switches and manual configurations."
                        )
                    self._configuration = ConfigurationIR.automatic(
                        tuple(
                            switch for config in switches for switch in config.switches
                        )
                    )
                self._intent = ComponentIR(
                    self._name,
                    tuple(
                        obj if isinstance(obj, (PlacementIR, JointIR)) else obj.to_ir()
                        for obj in objects
                        if isinstance(
                            obj, (Shape, Component, Occurrence, PlacementIR, JointIR)
                        )
                    ),
                    self._occurrence_name,
                    self._material,
                    self._appearance,
                    assembly=isinstance(self, Assembly),
                    anchors=self._anchors,
                )
        finally:
            self._scope.__exit__(exc_type, exc, traceback)
            self._scope = None
        if exc_type is None:
            register(self)

    def __add__(self, other: Component | Occurrence) -> Assembly:
        """Compose independent sibling instances without fusing material."""
        return _compose_assembly(self, other)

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

    def set(self, **changes: Scalar) -> Component:
        """Change existing model parameters after native construction.

        Args:
            **changes: Named numeric or symbolic parameter values.

        Returns:
            The same completed component.
        """
        self.to_ir()
        self._parameter_edits += (parameter_edit(self, changes),)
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

    def with_drawing(
        self,
        target: Component | Occurrence | None = None,
        *,
        name: str | None = None,
        template: str = "iso-a4-part",
        sheet_name: str = "Sheet 1",
        scale: str | None = None,
        gap_mm: float = 20,
        views: dict[str, DrawingView] | None = None,
        properties: dict[str, str] | None = None,
        title_block: dict[str, str | None] | None = None,
        title_block_style: str | None = None,
        revision: DrawingRevision | None = None,
        notes: Iterable[DrawingNote] | None = None,
        dimensions: Iterable[DrawingDimension] | None = None,
        tangent_edges: bool | None = None,
    ) -> Component:
        """Declare a technical drawing of a final occurrence without creating it.

        A standalone component targets itself. An unnamed assembly selection
        can select one of its exact member handles. No reusable component
        definition or native geometry is modified.
        """
        members = _assembly_members(self)
        if target is None:
            if len(members) != 1:
                raise invalid_drawing("Select one assembly occurrence for the drawing.")
            target = members[0]
        if not any(target is member for member in members):
            raise invalid_drawing("Drawing target must belong to this selection.")
        require_final_drawing(target)
        intent = target.to_ir()
        for mapping in (views, properties, title_block):
            if mapping is not None and not isinstance(mapping, dict):
                raise invalid_drawing("Drawing metadata must be a mapping.")
        drawing = DrawingIR(
            target=intent,
            name=(
                f"{label_of(intent) or definition_of(intent).name} drawing"
                if name is None
                else name
            ),
            template=template,
            sheet_name=sheet_name,
            scale=scale,
            gap_mm=gap_mm,
            views=tuple((views or {}).items()),
            properties=tuple((properties or {}).items()),
            title_block=tuple((title_block or {}).items()),
            title_block_style=title_block_style,
            revision=revision,
            notes=tuple(notes or ()),
            dimensions=tuple(dimensions or ()),
            tangent_edges=tangent_edges,
        )
        if any(
            old.name == drawing.name or old.artifact_stem == drawing.artifact_stem
            for member in members
            for old in member._drawings
        ):
            raise invalid_drawing("Duplicate drawing name or artifact path.")
        target._drawings += (drawing,)
        return self

    def feature(self, name: str) -> Feature:
        """Resolve one exact local named feature in this component definition."""
        return feature_reference(self.to_ir().objects, name)

    def copy(self, *, name: str | None = None) -> Occurrence:
        """Create a linked occurrence with an optional new semantic name."""
        return _copy_occurrence(self, self.to_ir(), name)

    def child(self, name: str) -> ChildReference:
        """Find a named direct child without changing its placement."""
        return ChildReference((self.to_ir(),)).child(name)

    def datum(self, anchor: Anchor, *, body: str | None = None) -> OccurrenceDatum:
        """Select an authored cardinal datum on one exact local final body."""
        return _datum((self.to_ir(),), anchor, body)

    def attach(
        self,
        target: Component | Occurrence,
        *,
        parent: str | AnchorFrame,
        child: str | AnchorFrame,
        kind: str,
        value: float = 0,
        limits: tuple[float, float] | None = None,
        flip: bool = False,
        name: str = "Revolute",
    ) -> Component:
        """Attach this moving occurrence with one native revolute joint.

        Args:
            target: Stationary sibling occurrence.
            parent: Named or explicit component-local target frame.
            child: Named or explicit component-local moving frame.
            kind: Currently only "revolute" is supported.
            value: Initial angle in degrees.
            limits: Optional minimum and maximum angles in degrees.
            flip: Native mating orientation override.
            name: Unique joint name within the owner.

        Returns:
            This physical occurrence, with its relationship authored.
        """
        _attach(self, target, parent, child, kind, value, limits, flip, name)
        return self

    def align(self, target: OccurrenceDatum, child: OccurrenceDatum) -> Component:
        """Align parallel datum planes without rotating or joining occurrences."""
        _relative_place(self, "align", target, child)
        return self

    def on(
        self,
        target: OccurrenceDatum,
        *,
        x: Scalar = 0,
        y: Scalar = 0,
        child: OccurrenceDatum | None = None,
    ) -> Component:
        """Place a local bottom datum on another occurrence, without a joint."""
        _relative_place(self, "on", target, child, x, y)
        return self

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

    def linear_pattern(
        self,
        *,
        count: Scalar,
        spacing: Scalar,
        direction: Axis | Vector = Axis.X,
    ) -> OccurrencePattern:
        """Repeat this root occurrence, retaining its shared definition.

        Args:
            count: Original-inclusive positive integer or expression.
            spacing: Positive distance between consecutive occurrences.
            direction: Direction in the parent coordinate frame.

        Returns:
            Terminal occurrence pattern identifying the complete producer.
        """
        require_root_occurrence_pattern(self)
        if active_sketch() is not None or not isinstance(direction, (Axis, Vector)):
            raise ForgeError(
                "INVALID_OCCURRENCE_PATTERN",
                "Pattern a component outside a Sketch along an Axis or Vector.",
                "model_definition",
            )
        require_copy_source(self)
        assert self._intent is not None
        intent = OccurrencePatternIR(
            self._intent,
            dimension_value(count),
            dimension_value(spacing),
            direction.unit_vector(),
        )
        roots = active_owner_roots()
        prefix = ordered_occurrence_roots(roots)
        previous = tuple(
            obj.to_ir() for obj in roots if isinstance(obj, OccurrencePattern)
        )
        if previous:
            raise ForgeError(
                "INVALID_OCCURRENCE_PATTERN",
                "Only one terminal occurrence pattern is supported.",
                "model_definition",
            )
        validate_owner((*prefix, intent))
        result = OccurrencePattern(intent)
        self._sealed = True
        register(result)
        return result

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

    def _validate_roots(self, objects: tuple[object, ...]) -> None:
        if not all(
            isinstance(obj, (Shape, Component, Occurrence, PlacementIR, JointIR))
            for obj in objects
        ):
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "Only solid or component roots are supported in a component.",
                "model_definition",
            )

    def _validate_build_result(self, result: object) -> None:
        if result is not None and (
            not isinstance(result, Shape)
            or len(self._roots) != 1
            or self._roots.get(id(result)) is not result
        ):
            raise ForgeError(
                "INVALID_COMPONENT_BUILD",
                "Return None or the single locally authored final Shape.",
                "model_definition",
            )

    def _mutable_intent(self) -> ComponentIR:
        if self._intent is None or self._sealed:
            raise ForgeError(
                "INVALID_COMPONENT_PRESENTATION",
                "Assign defaults after build and before exposing the definition.",
                "model_definition",
            )
        return self._intent


@dataclass(frozen=True, eq=False)
class OccurrencePattern:
    """Terminal producer of linked occurrences, not an individual component."""

    _intent: OccurrencePatternIR

    def to_ir(self) -> OccurrencePatternIR:
        """Return the immutable occurrence-pattern intent."""
        return self._intent


class Occurrence:
    """A distinct placement of an existing component definition."""

    def __init__(
        self,
        _source: ComponentIR | OccurrenceIR,
        name: str | None = None,
        *,
        inherit_pose: bool = True,
    ) -> None:
        """Initialize an occurrence from its internal source intent."""
        self._intent = OccurrenceIR(_source, name, inherit_pose)
        self._drawings: tuple[DrawingIR, ...] = ()

    def __add__(self, other: Component | Occurrence) -> Assembly:
        """Compose independent sibling instances without fusing material."""
        return _compose_assembly(self, other)

    def copy(self, *, name: str | None = None) -> Occurrence:
        """Create a linked occurrence with an optional new semantic name."""
        return _copy_occurrence(self, self._intent, name)

    def feature(self, name: str) -> Feature:
        """Resolve a named feature in the shared component definition."""
        return feature_reference(definition_of(self._intent).objects, name)

    def child(self, name: str) -> ChildReference:
        """Find a named direct child in this occurrence path."""
        return ChildReference((self._intent,)).child(name)

    def datum(self, anchor: Anchor, *, body: str | None = None) -> OccurrenceDatum:
        """Select an authored cardinal datum on one exact local final body."""
        return _datum((self.to_ir(),), anchor, body)

    def attach(
        self,
        target: Component | Occurrence,
        *,
        parent: str | AnchorFrame,
        child: str | AnchorFrame,
        kind: str,
        value: float = 0,
        limits: tuple[float, float] | None = None,
        flip: bool = False,
        name: str = "Revolute",
    ) -> Occurrence:
        """Attach this moving occurrence with one native revolute joint.

        Args:
            target: Stationary sibling occurrence.
            parent: Named or explicit component-local target frame.
            child: Named or explicit component-local moving frame.
            kind: Currently only "revolute" is supported.
            value: Initial angle in degrees.
            limits: Optional minimum and maximum angles in degrees.
            flip: Native mating orientation override.
            name: Unique joint name within the owner.

        Returns:
            This physical occurrence, with its relationship authored.
        """
        _attach(self, target, parent, child, kind, value, limits, flip, name)
        return self

    def align(self, target: OccurrenceDatum, child: OccurrenceDatum) -> Occurrence:
        """Align parallel datum planes without rotating or joining occurrences."""
        _relative_place(self, "align", target, child)
        return self

    def on(
        self,
        target: OccurrenceDatum,
        *,
        x: Scalar = 0,
        y: Scalar = 0,
        child: OccurrenceDatum | None = None,
    ) -> Occurrence:
        """Place a local bottom datum on another occurrence, without a joint."""
        _relative_place(self, "on", target, child, x, y)
        return self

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


class Assembly(Component):
    """Own named subassembly members, or select siblings with addition.

    An unnamed sum is a document selection, not another native occurrence.
    Use an explicit named Assembly scope or @assembly for group placement.
    """

    def __init__(self, name: str, *, occurrence_name: str | None = None) -> None:
        """Create a named assembly authoring scope.

        Args:
            name: User-facing assembly definition name.
            occurrence_name: Optional semantic label of its first occurrence.
        """
        super().__init__(name, occurrence_name=occurrence_name)
        self._members: tuple[Component | Occurrence, ...] | None = None
        self._exploded_views: tuple[ExplodedViewIR, ...] = ()
        self._active_exploded_view: str | None = None

    def with_exploded_view(
        self,
        name: str,
        *,
        scale: float | None = None,
        moves: Iterable[
            tuple[Component | Occurrence | ChildReference, tuple[float, float, float]]
        ]
        | None = None,
    ) -> Assembly:
        """Declare a named view with automatic scale or exact world-space moves."""
        members = self._members if self._members is not None else (self,)
        require_final_exploded(members)
        objects = tuple(member.to_ir() for member in members)
        paths = occurrence_paths(objects)
        resolved: tuple[ExplodedMoveIR, ...] | None = None
        if moves is not None:
            items: list[ExplodedMoveIR] = []
            for target, translate in moves:
                if isinstance(target, ChildReference):
                    if not any(
                        len(path) == len(target.path)
                        and all(a is b for a, b in zip(path, target.path, strict=True))
                        for _, path in paths
                    ):
                        raise invalid_exploded("Select an exact child path.")
                    intent = target.path[-1]
                elif isinstance(target, (Component, Occurrence)):
                    intent = target.to_ir()
                else:
                    raise invalid_exploded("Select an exact component occurrence.")
                if self._members is None and intent is objects[0]:
                    raise invalid_exploded(
                        "Move assembly members, not the document root."
                    )
                items.append(ExplodedMoveIR(intent, translate))
            resolved = tuple(items)
        views = (*self._exploded_views, ExplodedViewIR(name, scale, resolved))
        validate_exploded_views(objects, views, self._active_exploded_view)
        self._exploded_views = views
        return self

    def show_exploded(self, name: str) -> Assembly:
        """Select one declared exploded view for the final presentation."""
        if not any(view.name == name for view in self._exploded_views):
            raise invalid_exploded("Select a declared exploded view.")
        self._active_exploded_view = name
        return self

    def show_assembled(self) -> Assembly:
        """Select assembled presentation without removing stored views."""
        self._active_exploded_view = None
        return self

    def __enter__(self) -> Assembly:
        """Start a named assembly scope."""
        if self._members is not None:
            raise ForgeError(
                "UNNAMED_ASSEMBLY",
                "Use a named Assembly scope for nested ownership.",
                "model_definition",
            )
        super().__enter__()
        return self

    def to_ir(self) -> ComponentIR:
        """Return the named assembly's reusable component intent."""
        if self._members is not None:
            raise ForgeError(
                "UNNAMED_ASSEMBLY",
                "Use a named Assembly or @assembly for group placement or copying.",
                "model_definition",
            )
        return super().to_ir()

    def _validate_roots(self, objects: tuple[object, ...]) -> None:
        if not all(
            isinstance(obj, (Component, Occurrence, PlacementIR, JointIR))
            for obj in objects
        ):
            raise ForgeError(
                "INVALID_ASSEMBLY_MEMBER",
                "An assembly contains component occurrences, not raw Shapes.",
                "model_definition",
            )

    def _validate_build_result(self, result: object) -> None:
        if result is None:
            return
        roots = {
            id(obj)
            for obj in self._roots.values()
            if not isinstance(obj, (PlacementIR, JointIR))
        }
        if isinstance(result, (Component, Occurrence)) and roots == {
            id(member) for member in _assembly_members(result)
        }:
            return
        raise ForgeError(
            "INVALID_ASSEMBLY_BUILD",
            "Return None or the complete locally authored assembly composition.",
            "model_definition",
        )


@dataclass(frozen=True, eq=False)
class ChildReference:
    """Read-only semantic occurrence path; no native handles or mutation."""

    path: tuple[ComponentIR | OccurrenceIR, ...]

    @property
    def name(self) -> str:
        """Return the explicit label or the definition name."""
        return label_of(self.path[-1]) or definition_of(self.path[-1]).name

    def feature(self, name: str) -> Feature:
        """Resolve one named feature in this child's shared definition."""
        return feature_reference(definition_of(self.path[-1]).objects, name)

    def datum(self, anchor: Anchor, *, body: str | None = None) -> OccurrenceDatum:
        """Select a cardinal datum through this exact semantic occurrence path."""
        return _datum(self.path, anchor, body)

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
def component(cls: type) -> ComponentFactory[Component]: ...


@overload
def component(
    *, name: str | None = None
) -> Callable[[type], ComponentFactory[Component]]: ...


def component(
    cls: type | None = None, *, name: str | None = None
) -> ComponentFactory[Component] | Callable[[type], ComponentFactory[Component]]:
    """Turn a class with build() into a component authoring factory.

    Args:
        cls: Model class with build(), a constructor or declared fields.
        name: Optional definition name instead of the class name.

    Returns:
        A component factory, or a decorator constructing such factories.
    """
    definition_name = occurrence_label(name)
    if cls is None:
        return lambda model_class: _component_factory(
            model_class, definition_name, Component
        )
    return _component_factory(cls, definition_name, Component)


@overload
def assembly(cls: type) -> ComponentFactory[Assembly]: ...


@overload
def assembly(
    *, name: str | None = None
) -> Callable[[type], ComponentFactory[Assembly]]: ...


def assembly(
    cls: type | None = None, *, name: str | None = None
) -> ComponentFactory[Assembly] | Callable[[type], ComponentFactory[Assembly]]:
    """Turn a class with build() into a reusable named assembly factory.

    Args:
        cls: Model class that authors local component occurrences.
        name: Optional assembly definition name instead of the class name.

    Returns:
        An assembly factory, or a decorator constructing such factories.
    """
    definition_name = occurrence_label(name)
    if cls is None:
        return lambda model_class: _component_factory(
            model_class, definition_name, Assembly
        )
    return _component_factory(cls, definition_name, Assembly)


_ComponentT = TypeVar("_ComponentT", bound=Component)
_FactoryT = TypeVar("_FactoryT", bound=Component, covariant=True)


class ComponentFactory(Protocol[_FactoryT]):
    """Callable decorated definition with explicit instance and variant methods."""

    def __call__(
        self, *args: object, name: str | None = None, **kwargs: object
    ) -> _FactoryT:
        """Create an independent definition using the existing constructor."""
        ...

    def instance(
        self, *args: object, name: str | None = None, **kwargs: object
    ) -> _FactoryT | Occurrence:
        """Create a fresh identity occurrence of a compatible local definition."""
        ...

    def with_material(self, material: MaterialIR) -> ComponentFactory[_FactoryT]:
        """Return a definition variant without creating geometry."""
        ...

    def with_appearance(self, color: str) -> ComponentFactory[_FactoryT]:
        """Return a definition variant with a normalized display color."""
        ...

    def with_properties(
        self, profile: ComponentProperties
    ) -> ComponentFactory[_FactoryT]:
        """Replace the complete immutable profile before building geometry."""
        ...

    def with_compensation(
        self, compensation: Compensation
    ) -> ComponentFactory[_FactoryT]:
        """Replace only the selected per-side compensation policy."""
        ...


def ordered_occurrence_roots(
    roots: Iterable[object],
    *,
    selected: tuple[Component | Occurrence, ...] | None = None,
) -> tuple[ComponentIR | OccurrenceIR | PlacementIR | JointIR, ...]:
    """Read completed occurrence roots and their actions in authored order."""
    ordered = tuple(roots)
    chosen: dict[int, ComponentIR | OccurrenceIR] = {}
    if selected is not None:
        handles = {id(obj): obj for obj in ordered}
        for member in selected:
            if handles.get(id(member)) is not member:
                raise ForgeError(
                    "INVALID_ASSEMBLY_MEMBER",
                    "Select assembly members in the active design root.",
                    "model_load",
                )
            chosen[id(member)] = member.to_ir()
    targets = {id(intent) for intent in chosen.values()}
    objects: list[ComponentIR | OccurrenceIR | PlacementIR | JointIR] = []
    for obj in ordered:
        if isinstance(obj, PlacementIR):
            if selected is None or id(obj.target) in targets:
                objects.append(obj)
        elif isinstance(obj, JointIR):
            endpoints = {id(obj.parent), id(obj.child)}
            if selected is None or endpoints <= targets:
                objects.append(obj)
            elif endpoints & targets:
                raise invalid_joint("Select both attached occurrences.")
        elif selected is not None:
            if id(obj) in chosen:
                objects.append(chosen[id(obj)])
        elif isinstance(obj, Component) and obj._intent is not None:
            objects.append(obj._intent)
        elif isinstance(obj, Occurrence):
            objects.append(obj.to_ir())
    return tuple(objects)


def _component_factory(
    cls: type, definition_name: str | None, owner_type: type[_ComponentT]
) -> ComponentFactory[_ComponentT]:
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

    defaults = getattr_static(cls, "properties", None)
    opted_in = isinstance(defaults, ComponentProperties)
    if opted_in and "properties" in signature(cls).parameters:
        raise ForgeError(
            "INVALID_COMPONENT_PROPERTIES",
            "A declared property profile is not a constructor argument.",
            "model_definition",
        )
    return _definition_variant(
        cls,
        definition_name,
        owner_type,
        object(),
        defaults
        if isinstance(defaults, ComponentProperties)
        else ComponentProperties(),
        opted_in,
    )


def _definition_variant(
    cls: type,
    definition_name: str | None,
    owner_type: type[_ComponentT],
    identity: object,
    properties: ComponentProperties,
    opted_in: bool,
) -> ComponentFactory[_ComponentT]:
    def build(
        args: tuple[object, ...],
        kwargs: dict[str, object],
        name: str | None,
        declare: Declaration | None,
    ) -> _ComponentT:
        part = owner_type(definition_name or cls.__name__, occurrence_name=name)
        with part:
            model = instantiate_component(cls, args, kwargs, declare)
            if opted_in:
                if "properties" in getattr(model, "__dict__", {}):
                    raise ForgeError(
                        "INVALID_COMPONENT_PROPERTIES",
                        "Do not shadow the declared property profile in the constructor.",
                        "model_definition",
                    )
                try:
                    model.properties = properties
                except AttributeError as error:
                    raise ForgeError(
                        "INVALID_COMPONENT_PROPERTIES",
                        "The model must allow binding its declared properties.",
                        "model_definition",
                    ) from error
            part._validate_build_result(model.build())
            provider = getattr(model, "anchors", None)
            if provider is not None:
                frames = provider() if callable(provider) else provider
                if not isinstance(frames, dict):
                    raise invalid_joint("Component anchors must be a mapping.")
                part._anchors = tuple(frames.items())
        if properties.material is not None:
            part.with_material(properties.material)
        if properties.appearance is not None:
            part.with_appearance(properties.appearance)
        return part

    @wraps(cls, updated=())
    def factory(
        *args: object, name: str | None = None, **kwargs: object
    ) -> _ComponentT:
        return build(args, kwargs, name, take_root_binding(factory))

    def instance(
        *args: object, name: str | None = None, **kwargs: object
    ) -> _ComponentT | Occurrence:
        if active_sketch() is not None:
            raise ForgeError(
                "INVALID_COMPONENT_CONTEXT",
                "Instantiate components outside a Sketch.",
                "model_definition",
            )
        key = (identity, properties, *instance_arguments(cls, args, kwargs))
        declare = take_root_binding(instance)
        source = find_definition(key) if declare is None else None
        if source is not None:
            assert isinstance(source, Component)
            require_copy_source(source)
            result = Occurrence(source.to_ir(), name, inherit_pose=False)
            register(result)
            return result
        with atomic_registration():
            part = build(args, kwargs, name, declare)
            part.to_ir()
            if declare is None:
                remember_definition(key, part)
        return part

    def with_properties(profile: ComponentProperties) -> ComponentFactory[_ComponentT]:
        if not isinstance(profile, ComponentProperties):
            raise ForgeError(
                "INVALID_COMPONENT_PROPERTIES",
                "Expected a ComponentProperties value.",
                "model_definition",
            )
        if not opted_in and profile.compensation != Compensation():
            raise ForgeError(
                "INVALID_COMPONENT_PROPERTIES",
                "Declare properties = ComponentProperties() before using compensation.",
                "model_definition",
            )
        return _definition_variant(
            cls, definition_name, owner_type, identity, profile, opted_in
        )

    def with_material(material: MaterialIR) -> ComponentFactory[_ComponentT]:
        if not isinstance(material, MaterialIR):
            raise ForgeError(
                "INVALID_MATERIAL", "Expected a Material value.", "model_definition"
            )
        return with_properties(replace(properties, material=material))

    def with_appearance(color: str) -> ComponentFactory[_ComponentT]:
        if color is None:
            raise ForgeError(
                "INVALID_APPEARANCE", "Expected #RRGGBB.", "model_definition"
            )
        return with_properties(replace(properties, appearance=color))

    def with_compensation(compensation: Compensation) -> ComponentFactory[_ComponentT]:
        if not isinstance(compensation, Compensation):
            raise ForgeError(
                "INVALID_COMPENSATION",
                "Expected a Compensation policy.",
                "model_definition",
            )
        return with_properties(replace(properties, compensation=compensation))

    mark_component_factory(factory)
    mark_component_factory(instance)
    setattr(factory, "instance", instance)
    setattr(factory, "with_material", with_material)
    setattr(factory, "with_appearance", with_appearance)
    setattr(factory, "with_properties", with_properties)
    setattr(factory, "with_compensation", with_compensation)
    return cast(ComponentFactory[_ComponentT], factory)


def _attach(
    moving: Component | Occurrence,
    target: Component | Occurrence,
    parent: str | AnchorFrame,
    child: str | AnchorFrame,
    kind: str,
    value: float,
    limits: tuple[float, float] | None,
    flip: bool,
    name: str,
) -> None:
    if active_sketch() is not None or not isinstance(target, (Component, Occurrence)):
        raise invalid_joint("Attach completed sibling occurrences outside a Sketch.")
    if kind != "revolute":
        raise invalid_joint("Only explicit revolute attachment is currently supported.")
    require_copy_source(target)
    require_copy_source(moving)
    joint = JointIR(
        target.to_ir(), moving.to_ir(), parent, child, name, value, limits, flip
    )
    validate_owner((*ordered_occurrence_roots(active_owner_roots()), joint))
    register(joint)


def _datum(
    path: tuple[ComponentIR | OccurrenceIR, ...], anchor: Anchor, body: str | None
) -> OccurrenceDatum:
    candidates = [
        item
        for item in definition_of(path[-1]).objects
        if isinstance(item, ShapeIR) and (body is None or item.name == body)
    ]
    if len(candidates) != 1:
        raise ForgeError(
            "INVALID_OCCURRENCE_DATUM",
            f"Expected one final body for the datum; found {len(candidates)}.",
            "model_definition",
        )
    return OccurrenceDatum(path, candidates[0], anchor)


def _relative_place(
    receiver: Component | Occurrence,
    mode: str,
    support: OccurrenceDatum,
    child: OccurrenceDatum | None,
    x: Scalar = 0,
    y: Scalar = 0,
) -> None:
    if mode == "on" and child is None:
        child = receiver.datum(Anchor.BOTTOM)
    if active_sketch() is not None:
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Place occurrences outside a Sketch.",
            "model_definition",
        )
    require_copy_source(receiver)
    relative = RelativePlacementIR(
        mode,
        support,
        cast(OccurrenceDatum, child),
        (dimension_value(x), dimension_value(y)),
    )
    if relative.child.path[0] is not receiver.to_ir():
        raise ForgeError(
            "INVALID_OCCURRENCE_DATUM",
            "Child datum must belong to the receiving occurrence.",
            "model_definition",
        )
    _require_before_pattern(receiver.to_ir(), "Place")
    action = resolve_relative(relative, ordered_occurrence_roots(active_owner_roots()))
    register_placement(receiver, action)


def _compose_assembly(left: Component | Occurrence, right: object) -> Assembly:
    if not isinstance(right, (Component, Occurrence)):
        raise ForgeError(
            "INVALID_ASSEMBLY_MEMBER",
            "Compose component or assembly occurrences, not raw Shapes.",
            "model_definition",
        )
    if any(isinstance(obj, Assembly) and obj._exploded_views for obj in (left, right)):
        raise invalid_exploded("Compose before declaring final exploded views.")
    members = (*_assembly_members(left), *_assembly_members(right))
    if len({id(member) for member in members}) != len(members):
        raise ForgeError(
            "DUPLICATE_ASSEMBLY_MEMBER",
            "A physical occurrence may appear only once in a composition.",
            "model_definition",
        )
    for member in members:
        require_copy_source(member)
        member.to_ir()
    result = Assembly("Assembly")
    result._members = members
    return result


def _assembly_members(
    operand: Component | Occurrence,
) -> tuple[Component | Occurrence, ...]:
    if isinstance(operand, Assembly) and operand._members is not None:
        return operand._members
    return (operand,)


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
    _require_before_pattern(intent, "Copy")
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
    intent = target.to_ir()
    _require_before_pattern(intent, "Place")
    action = PlacementIR(intent, operation, (x, y, z), orientation)
    register_placement(target, action)


def _require_before_pattern(
    source: ComponentIR | OccurrenceIR, operation: str
) -> None:
    if any(
        isinstance(root, OccurrencePattern) and root.to_ir().source is source
        for root in active_owner_roots(required=False)
    ):
        raise ForgeError(
            "INVALID_OCCURRENCE_PATTERN",
            f"{operation} the source before its terminal pattern.",
            "model_definition",
        )
