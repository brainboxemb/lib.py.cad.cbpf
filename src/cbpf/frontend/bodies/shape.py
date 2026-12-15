"""User-facing geometry operations over one immutable intent."""

from __future__ import annotations

from dataclasses import replace
from fnmatch import fnmatchcase
from typing import TYPE_CHECKING, Literal, Sequence, overload

from cbpf.frontend.authoring import (
    active_owner_roots,
    atomic_registration,
    register,
    require_application,
    require_body_copy_source,
    require_final_configuration,
    require_material_roots,
    require_owned,
    track_owned,
)
from cbpf.frontend.configuration import configuration, suppression_configuration
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.features.feature import Feature, capture_feature, prepare_capture
from cbpf.frontend.named_references import (
    NamedReferences,
    SegmentReference,
    VertexReference,
    segments,
    vertices,
)
from cbpf.frontend.operations import Application, Operand
from cbpf.frontend.parameters import Parameter, Scalar, dimension_value
from cbpf.frontend.parameters.edits import parameter_edit
from cbpf.frontend.provenance import contours
from cbpf.frontend.transformations.rotation import rotation_arguments
from cbpf.ir.component import validate_owner
from cbpf.ir.configuration import Cell, ConfigurationIR, invalid_configuration
from cbpf.ir.operations.history import (
    Relation,
    is_pattern_source,
    operation_offsets,
    resolve_applied,
)
from cbpf.ir.operations.origin import SourceOperationIR
from cbpf.ir.parameter_edits import ParameterEditIR
from cbpf.ir.presentation import MaterialIR, rgb_color
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    BodyPatternIR,
    BodyRenameIR,
    BooleanIR,
    DraftIR,
    EdgeModifierIR,
    Face,
    FeatureMirrorIR,
    JointCutIR,
    Reference,
    ScalarValue,
    ScalarXYZ,
    ScaleIR,
    ShapeIR,
    ShellIR,
    SplitIR,
    SplitSideIR,
    body_label,
    has_scale_history,
    split_history,
)
from cbpf.ir.sheet_metal import (
    FixedPoint,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    is_optional_sheet_cut,
    valid_sheet_history,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Edges, Faces, Keep, Plane, Vector
from cbpf.shared.geometry.frame import XYZ
from cbpf.shared.geometry.plane import ConstructionPlane
from cbpf.shared.geometry.scale_pivot import ScalePivot

if TYPE_CHECKING:
    from cbpf.frontend.primitives3d.hole import Hole, PlacedHole
    from cbpf.frontend.primitives3d.plastic import PlacedPlasticFeature, PlasticFeature
    from cbpf.frontend.sketch import OpenSketchChain, Sketch


__all__ = ["Shape"]


def cut(*, targets: tuple[Shape, ...], tool: Shape) -> Shape:
    """Remove material from several distinct shapes with one cutting tool.

    Args:
        targets: Two or more distinct current shapes in the same owner.
        tool: Separate finite cutting extrusion.

    Returns:
        The terminal remaining material, which may contain zero or more bodies.

    Raises:
        ForgeError: Invalid ownership, operand identity or final metadata.
    """
    if (
        not isinstance(targets, tuple)
        or len(targets) < 2
        or not all(isinstance(target, Shape) for target in targets)
        or not isinstance(tool, Shape)
        or len({id(target) for target in targets}) != len(targets)
        or any(target is tool for target in targets)
    ):
        raise ForgeError(
            "INVALID_BOOLEAN",
            "Joint cut requires distinct authored targets and a separate tool.",
            "model_definition",
        )
    operands = (*targets, tool)
    for operand in operands:
        operand._require_scalar_result()
    remaining = require_material_roots(
        *operands, operation="Joint cut", code="INVALID_BOOLEAN"
    )
    if any(operand._configuration is not None for operand in operands):
        raise invalid_configuration("Configure after geometry is complete.")
    if any(operand._parameter_edits for operand in operands):
        raise ForgeError(
            "INVALID_PARAMETER_EDIT",
            "Set parameters after geometry is complete.",
            "model_definition",
        )
    intent = ShapeIR(
        JointCutIR(tuple(target.to_ir() for target in targets), tool.to_ir())
    )
    validate_owner(
        (*tuple(root.to_ir() for root in remaining if isinstance(root, Shape)), intent)
    )
    (prepared,), scope = prepare_capture((intent,))
    if scope is not None:
        raise ForgeError(
            "INVALID_FEATURE", "Joint cut cannot be named.", "model_definition"
        )
    result = Shape.__new__(Shape)
    result._configuration = None
    result._parameter_edits = ()
    result._intent = prepared
    with atomic_registration():
        register(result, *operands, intent=prepared)
    return result


class Shape:
    """A geometry object with shared placement and composition operations."""

    _split_views: tuple[Shape, Shape] | None = None
    _split_parent: Shape | None = None

    def __init__(self, intent: ShapeIR) -> None:
        """Own one immutable backend-neutral shape definition."""
        self._configuration: ConfigurationIR | None = None
        self._parameter_edits: tuple[ParameterEditIR, ...] = ()
        self._intent = capture_feature(intent)
        register(self, intent=self._intent)

    def set(self, **changes: Scalar) -> Shape:
        """Change existing model parameters after native construction.

        Args:
            **changes: Named numeric or symbolic parameter values.

        Returns:
            The same completed shape.
        """
        self._require_scalar_result()
        self._parameter_edits += (parameter_edit(self, changes),)
        return self

    def feature_suppress_when(
        self,
        source: Shape | PlacedHole,
        parameter: Scalar,
        *,
        below: float,
    ) -> Shape:
        """Switch the final applied cut below an existing parameter threshold.

        Args:
            source: Exact previously applied cutter or placed Hole.
            parameter: Editable input or parameter-free fixed sheet length.
            below: Threshold in the declared input unit, or mm for fixed lengths.

        Returns:
            The same final shape with its automatic native switch.
        """
        self._require_scalar_result()
        if self._configuration is not None:
            raise invalid_configuration("Final model already has a configuration.")
        if not isinstance(source, Operand):
            raise invalid_configuration("Expected an applied cut source.")
        key = source._source_key()
        require_owned(self, key)
        target = resolve_applied(self._intent, key)
        require_final_configuration(
            self,
            allow_local_sheet=(
                is_optional_sheet_cut(target) and valid_sheet_history(self._intent)
            ),
        )
        self._configuration = suppression_configuration(target, parameter, below)
        return self

    def configure(
        self,
        *,
        active: str,
        columns: tuple[Parameter | Feature, ...],
        rows: dict[str, tuple[Cell, ...]],
        drives: dict[str, tuple[Parameter, Cell]] | None = None,
    ) -> Shape:
        """Attach one native-editable configuration to the final body.

        Args:
            active: Default named row.
            columns: Editable parameters or completed named history features.
            rows: Ordered row values; True means a suppressed feature.
            drives: Independent checkbox overrides of configured parameters.

        Returns:
            The same final shape, with document configuration metadata.
        """
        self._require_scalar_result()
        require_final_configuration(self)
        if self._configuration is not None:
            raise invalid_configuration("Final model already has a configuration.")
        self._configuration = configuration(active, columns, rows, drives)
        return self

    @property
    def vertices(self) -> NamedReferences[VertexReference]:
        """Return authored extrusion vertices, not current native topology."""
        self._require_scalar_result()
        return vertices(contours(self._intent))

    @property
    def segments(self) -> NamedReferences[SegmentReference]:
        """Return authored extrusion segments, not current native topology."""
        self._require_scalar_result()
        return segments(contours(self._intent))

    def __add__(
        self, other: Shape | Hole | PlacedHole | PlasticFeature | PlacedPlasticFeature
    ) -> Shape:
        """Join a shape or apply a placed native feature."""
        return self._apply_operand(other, Relation.JOIN)

    def __or__(self, other: Shape) -> Shape:
        """Form a Boolean union of two shapes."""
        if not isinstance(other, Shape):
            return NotImplemented
        return self._apply_operand(other, Relation.JOIN)

    def __sub__(self, other: Shape) -> Shape:
        """Subtract a solid shape; apply native holes using + instead."""
        return self._apply_operand(other, Relation.CUT)

    def __and__(self, other: Shape) -> Shape:
        """Keep the geometry shared by both shapes."""
        return self._apply_operand(other, Relation.INTERSECT)

    def move(self, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> Shape:
        """Return a new Shape at a relative XYZ displacement in mm.

        Primitive moves set initial placement; composite moves preserve
        an ordered body operation in history.

        Args:
            x: Relative displacement along X.
            y: Relative displacement along Y.
            z: Relative displacement along Z.

        Returns:
            A translated shape without modifying the original.
        """
        self._require_scalar_result(allow_scale=True, allow_retained_move=True)
        if isinstance(split_history(self._intent), SplitSideIR):
            intent = self._intent.translated(
                dimension_value(x), dimension_value(y), dimension_value(z)
            )
            with atomic_registration():
                self._activate_split_side()
                require_material_roots(self, operation="Move", code="INVALID_SPLIT")
                if intent is self._intent:
                    return self
                result = Shape(intent)
                register(result, self)
                return result
        if split_history(self._intent) is not None:
            require_material_roots(self, operation="Move", code="INVALID_SPLIT")
        else:
            require_owned(self)
        result = Shape(
            self._intent.translated(
                dimension_value(x), dimension_value(y), dimension_value(z)
            )
        )
        register(result, self)
        return result

    @overload
    def rotate(self, axis: Axis, angle: Scalar) -> Shape: ...

    @overload
    def rotate(self, *, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> Shape: ...

    def rotate(
        self,
        axis: Axis | None = None,
        angle: Scalar | None = None,
        *,
        x: Scalar | None = None,
        y: Scalar | None = None,
        z: Scalar | None = None,
    ) -> Shape:
        """Rotate around the authored origin, using axis-angle or keyword XYZ.

        Args:
            axis: One principal owner axis, together with angle.
            angle: Degrees about axis.
            x: Rotation about owner X in degrees; omitted means zero.
            y: Rotation about owner Y in degrees; omitted means zero.
            z: Rotation about owner Z in degrees; omitted means zero.

        Returns:
            A new shape retaining the source origin, name and native history.

        Raises:
            ForgeError: Invalid or mixed rotation forms, or invalid angles.
        """
        self._require_scalar_result(allow_scale=True)
        require_owned(self)
        angles = rotation_arguments(axis, angle, x=x, y=y, z=z)
        result = Shape(
            self._intent.rotated(
                dimension_value(angles[0]),
                dimension_value(angles[1]),
                dimension_value(angles[2]),
            )
        )
        register(result, self)
        return result

    def scale(
        self,
        factor: Scalar | tuple[Scalar, Scalar, Scalar],
        *,
        origin: XYZ | ScalePivot = (0, 0, 0),
    ) -> Shape:
        """Scale material uniformly or along owner-local XYZ axes.

        Args:
            factor: Positive dimensionless scalar or three XYZ factors.
            origin: Fixed XYZ point in mm or a receiver-relative ScalePivot.

        Returns:
            The same material receiver, retaining ordered rigid-transform composition.
        """
        self._require_scalar_result(allow_scale=True)
        remaining = require_material_roots(
            self, operation="Scale", code="INVALID_SCALE"
        )
        if self._configuration is not None:
            raise invalid_configuration("Configure after geometry is complete.")
        if self._parameter_edits:
            raise ForgeError(
                "INVALID_PARAMETER_EDIT",
                "Set parameters after geometry is complete.",
                "model_definition",
            )
        value: ScalarValue | ScalarXYZ
        if isinstance(factor, tuple):
            if len(factor) != 3:
                raise ForgeError(
                    "INVALID_SCALE", "Expected three XYZ factors.", "model_definition"
                )
            x, y, z = factor
            value = (dimension_value(x), dimension_value(y), dimension_value(z))
        else:
            value = dimension_value(factor)
        intent = ShapeIR(ScaleIR(self._intent, value, origin), name=self.name)
        validate_owner(
            (
                *tuple(root.to_ir() for root in remaining if isinstance(root, Shape)),
                intent,
            )
        )
        (prepared,), scope = prepare_capture((intent,))
        if scope is not None:
            raise ForgeError(
                "INVALID_FEATURE", "Scale cannot be named.", "model_definition"
            )
        result = Shape.__new__(Shape)
        result._configuration = None
        result._parameter_edits = ()
        result._intent = prepared
        with atomic_registration():
            register(result, self, intent=prepared)
        return result

    def split(
        self, plane: Plane | ConstructionPlane, *, keep: Keep = Keep.BOTH
    ) -> Shape:
        """Partition the current shape with an editable owner-local plane.

        Args:
            plane: Standard or transformed plane in the material owner.
            keep: Retain both sides or one oriented side of supported convex stock.

        Returns:
            The partition; select a side before moving either side independently.

        Raises:
            ForgeError: Invalid ownership, plane or terminal result use.
        """
        self._require_scalar_result()
        remaining = require_material_roots(
            self, operation="Split", code="INVALID_SPLIT"
        )
        if self._configuration is not None:
            raise invalid_configuration("Configure after geometry is complete.")
        if self._parameter_edits:
            raise ForgeError(
                "INVALID_PARAMETER_EDIT",
                "Set parameters after geometry is complete.",
                "model_definition",
            )
        support = plane_intent(plane) if isinstance(plane, ConstructionPlane) else plane
        intent = ShapeIR(SplitIR(self._intent, support, keep))
        validate_owner(
            (
                *tuple(root.to_ir() for root in remaining if isinstance(root, Shape)),
                intent,
            )
        )
        (prepared,), scope = prepare_capture((intent,))
        if scope is not None:
            raise ForgeError(
                "INVALID_FEATURE", "Split cannot be named.", "model_definition"
            )
        result = Shape.__new__(Shape)
        result._configuration = None
        result._parameter_edits = ()
        result._intent = prepared
        with atomic_registration():
            register(result, self, intent=prepared)
        return result

    @property
    def positive(self) -> Shape:
        """Reference the side of a complete split pointed to by the plane normal."""
        return self._split_side(Keep.POSITIVE)

    @property
    def negative(self) -> Shape:
        """Reference the opposite oriented side of a complete split."""
        return self._split_side(Keep.NEGATIVE)

    def mirror(
        self,
        plane: Plane | ConstructionPlane,
        *,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None = None,
        feature: Feature | None = None,
    ) -> Shape:
        """Reflect a body or exact applied operations in its owning component.

        Args:
            plane: Standard or transformed owner-local plane.
            source: Applied operand, exact result, or distinct source sequence.
            feature: Completed named feature; mutually exclusive with source.

        Returns:
            Reflected body, or the same receiver with reflected features.
        """
        self._require_scalar_result()
        require_owned(self)
        support = plane_intent(plane) if isinstance(plane, ConstructionPlane) else plane
        if source is None and feature is None:
            intent = ShapeIR(BodyMirrorIR(self._intent, support), name=self.name)
        else:
            if source is not None and feature is not None:
                raise ForgeError(
                    "INVALID_FEATURE",
                    "Pass an applied source, or a named feature, not both.",
                    "model_definition",
                )
            targets: tuple[ShapeIR, ...]
            if feature is not None:
                target = feature._configuration_target()
                require_owned(self, target)
                targets = (target,)
            else:
                targets = self._applied_sources(source)
            refs = operation_offsets(self._intent, targets, eligible=is_pattern_source)
            intent = ShapeIR(
                FeatureMirrorIR(self._intent, support, refs), name=self.name
            )
        result = Shape(intent)
        register(result, self)
        return result

    @property
    def name(self) -> str | None:
        """Return the authored body name, or None before an explicit name."""
        return self._intent.name

    def rename(self, name: str) -> Shape:
        """Return an immutable handle with a new authored body name.

        Args:
            name: Nonempty new body name.

        Returns:
            A renamed shape replacing the source among authored roots.
        """
        self._require_scalar_result()
        require_owned(self)
        label = body_label(name)
        if label is None:
            raise ForgeError(
                "INVALID_BODY_NAME", "Expected a body name.", "model_definition"
            )
        result = Shape(ShapeIR(BodyRenameIR(self._intent, label), name=label))
        register(result, self)
        return result

    def with_material(
        self, name: str, *, density_g_cm3: float, color: str | None = None
    ) -> Shape:
        """Assign physical material intent to the final body.

        Args:
            name: Design-owned material name.
            density_g_cm3: Positive density in grams per cubic centimeter.
            color: Optional opaque RGB hex default material look.

        Returns:
            A new shape with unchanged geometry.
        """
        self._require_scalar_result()
        require_owned(self)
        result = Shape(
            replace(self._intent, material=MaterialIR(name, density_g_cm3, color))
        )
        register(result, self)
        return result

    def with_appearance(self, color: str) -> Shape:
        """Override the final body's display color independently of material.

        Args:
            color: Opaque RGB hex color.

        Returns:
            A new shape with unchanged geometry and density.
        """
        self._require_scalar_result()
        require_owned(self)
        result = Shape(replace(self._intent, appearance=rgb_color(color)))
        register(result, self)
        return result

    def copy(self, *, name: str | None = None) -> Shape:
        """Return an independent copy without consuming the source body.

        Args:
            name: Optional authored name for the independent copy.

        Returns:
            A new shape retaining an explicit source dependency.
        """
        self._require_scalar_result()
        require_body_copy_source(self)
        return Shape(ShapeIR(BodyCopyIR(self._intent), name=name))

    def at(
        self,
        x: Scalar = 0,
        y: Scalar = 0,
        z: Scalar = 0,
        *,
        anchor: Anchor | str | None = None,
    ) -> Shape:
        """Return a shape positioned at absolute XYZ coordinates in mm.

        Args:
            x: Absolute X coordinate.
            y: Absolute Y coordinate.
            z: Absolute Z coordinate.
            anchor: Primitive bounds datum; None uses the inherited local origin.

        Returns:
            A new positioned shape, preserving its original local datum.

        Raises:
            ForgeError: Invalid coordinates or an explicit composite anchor.
        """
        self._require_scalar_result()
        require_owned(self)
        result = Shape(
            self._intent.positioned(
                dimension_value(x), dimension_value(y), dimension_value(z), anchor
            )
        )
        register(result, self)
        return result

    def attach(self, target: Reference, child: Reference) -> Shape:
        """Mate two object-owned datums, returning a new positioned child.

        Args:
            target: Reference on the target primitive.
            child: Reference on this exact immutable shape.

        Returns:
            A new shape with coincident points and opposed outward normals.

        Raises:
            ForgeError: Invalid ownership or unsupported attachment.
        """
        if not isinstance(child, Reference) or child.owner is not self._intent:
            raise ForgeError(
                "INVALID_REFERENCE",
                "Child reference must belong to this shape.",
                "model_definition",
            )
        self._require_scalar_result()
        require_owned(self)
        if isinstance(target, Reference):
            require_owned(target.owner)
        result = Shape(ShapeIR(AttachmentIR(target, child), name=self.name))
        register(result, self)
        return result

    def on(self, target: Reference, *, x: Scalar = 0, y: Scalar = 0) -> Shape:
        """Place the local bottom on a target datum with local XY offsets.

        Args:
            target: Cardinal datum on the target body.
            x: Offset along the target's local X tangent in mm.
            y: Offset along the target's local Y tangent in mm.

        Returns:
            A new oriented child, without an implicit Boolean.
        """
        self._require_scalar_result()
        require_owned(self)
        if isinstance(target, Reference):
            require_owned(target.owner)
        result = Shape(
            ShapeIR(
                AttachmentIR(
                    target, self.bottom, (dimension_value(x), dimension_value(y))
                ),
                name=self.name,
            )
        )
        register(result, self)
        return result

    def align(self, target: Reference, child: Reference) -> Shape:
        """Align parallel datum planes while retaining child orientation.

        Args:
            target: Cardinal reference on the target primitive.
            child: Cardinal reference on this exact immutable shape.

        Returns:
            A new child translated only along the target normal.

        Raises:
            ForgeError: Invalid ownership or nonparallel datum planes.
        """
        if not isinstance(child, Reference) or child.owner is not self._intent:
            raise ForgeError(
                "INVALID_REFERENCE",
                "Child reference must belong to this shape.",
                "model_definition",
            )
        self._require_scalar_result()
        require_owned(self)
        if isinstance(target, Reference):
            require_owned(target.owner)
        result = Shape(ShapeIR(AlignmentIR(target, child), name=self.name))
        register(result, self)
        return result

    def face(self, selector: Faces) -> Face:
        """Select a planar cardinal or exact shell-relative face.

        Args:
            selector: Cardinal or explicit shell-relative Faces value.

        Returns:
            An immutable unresolved face reference, not a construction datum.
        """
        self._require_scalar_result()
        require_owned(self)
        return Face(self._intent, selector)

    @property
    def origin(self) -> Reference:
        """The authored local origin."""
        return Reference(self._intent, "origin")

    @property
    def center(self) -> Reference:
        """The primitive's local center."""
        return Reference(self._intent, "center")

    @property
    def top(self) -> Reference:
        """The local +Z datum."""
        return Reference(self._intent, "top")

    @property
    def bottom(self) -> Reference:
        """The local -Z datum."""
        return Reference(self._intent, "bottom")

    @property
    def left(self) -> Reference:
        """The local -X datum."""
        return Reference(self._intent, "left")

    @property
    def right(self) -> Reference:
        """The local +X datum."""
        return Reference(self._intent, "right")

    @property
    def front(self) -> Reference:
        """The local -Y datum."""
        return Reference(self._intent, "front")

    @property
    def back(self) -> Reference:
        """The local +Y datum."""
        return Reference(self._intent, "back")

    def linear_pattern(
        self,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None = None,
        *,
        count: Scalar,
        spacing: Scalar,
        direction: Axis | Vector = Axis.X,
        alignment: str = "start",
        reversed: bool = False,
        feature: Feature | None = None,
        suppress: list[int] | None = None,
    ) -> Shape:
        """Repeat the body or an applied operation along one local direction."""
        name, step, operation_ref, operation_refs = self._pattern_source(
            source, feature
        )
        return self._pattern(
            BodyPatternIR(
                self._intent,
                "linear",
                (dimension_value(count),),
                (dimension_value(spacing),),
                direction.unit_vector(),
                alignment=(alignment,),
                reversed=(reversed,),
                feature=name,
                source_step=step,
                operation_ref=operation_ref,
                operation_refs=operation_refs,
                suppress=() if suppress is None else tuple(suppress),
            )
        )

    def rectangular_pattern(
        self,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None = None,
        *,
        count: tuple[Scalar, Scalar],
        spacing: Scalar | tuple[Scalar, Scalar],
        plane: Plane = Plane.XY,
        alignment: str | tuple[str, str] = "start",
        reversed: bool | tuple[bool, bool] = False,
        feature: Feature | None = None,
        suppress: list[tuple[int, int]] | None = None,
    ) -> Shape:
        """Repeat the body or an applied operation on two local plane axes."""
        if (
            not isinstance(count, tuple)
            or len(count) != 2
            or not isinstance(plane, Plane)
        ):
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Expected count pair and Plane.",
                "model_definition",
            )
        pitch = spacing if isinstance(spacing, tuple) else (spacing, spacing)
        align = alignment if isinstance(alignment, tuple) else (alignment, alignment)
        reverse = reversed if isinstance(reversed, tuple) else (reversed, reversed)
        axes = {
            Plane.XY: (Axis.X, Axis.Y),
            Plane.XZ: (Axis.X, Axis.Z),
            Plane.YZ: (Axis.Y, Axis.Z),
        }
        first, second = axes[plane]
        name, step, operation_ref, operation_refs = self._pattern_source(
            source, feature
        )
        return self._pattern(
            BodyPatternIR(
                self._intent,
                "rectangular",
                tuple(dimension_value(v) for v in count),
                tuple(dimension_value(v) for v in pitch),
                first.unit_vector(),
                second.unit_vector(),
                alignment=align,
                reversed=reverse,
                feature=name,
                source_step=step,
                operation_ref=operation_ref,
                operation_refs=operation_refs,
                suppress=() if suppress is None else tuple(suppress),
            )
        )

    def circular_pattern(
        self,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None = None,
        *,
        count: Scalar,
        angle: Scalar = 360,
        axis: Axis | Vector = Axis.Z,
        alignment: str = "start",
        reversed: bool = False,
        feature: Feature | None = None,
        suppress: list[int] | None = None,
    ) -> Shape:
        """Repeat the body or an applied operation around the owner origin."""
        name, step, operation_ref, operation_refs = self._pattern_source(
            source, feature
        )
        return self._pattern(
            BodyPatternIR(
                self._intent,
                "circular",
                (dimension_value(count),),
                (),
                axis.unit_vector(),
                angle=dimension_value(angle),
                alignment=(alignment,),
                reversed=(reversed,),
                feature=name,
                source_step=step,
                operation_ref=operation_ref,
                operation_refs=operation_refs,
                suppress=() if suppress is None else tuple(suppress),
            )
        )

    def path_pattern(
        self,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None = None,
        *,
        path: Sketch,
        count: Scalar,
        spacing: Scalar,
        feature: Feature | None = None,
        suppress: list[int] | None = None,
    ) -> Shape:
        """Repeat a body or applied operation along one completed contour sketch.

        The original is included. Spacing is measured along the path.
        The initial contract retains identical orientation and uses a
        principal-plane, unrounded, closed Polygon2D/Path2D contour.
        """
        from cbpf.frontend.sketch import Sketch

        if not isinstance(path, Sketch):
            raise ForgeError(
                "INVALID_SHAPE_PATTERN",
                "Expected a completed Sketch path.",
                "model_definition",
            )
        self._require_scalar_result()
        require_owned(self, path)
        name, step, operation_ref, operation_refs = self._pattern_source(
            source, feature
        )
        intent = BodyPatternIR(
            self._intent,
            "path",
            (dimension_value(count),),
            (dimension_value(spacing),),
            (1, 0, 0),
            feature=name,
            source_step=step,
            operation_ref=operation_ref,
            operation_refs=operation_refs,
            suppress=() if suppress is None else tuple(suppress),
            path=path.to_ir(),
        )
        result = Shape(ShapeIR(intent))
        register(result, self, path)
        return result

    def fillet(
        self,
        radius: Scalar,
        *,
        edges: Edges | Anchor | list[tuple[float, float, float]] = Edges.VERTICAL,
        tangent_chain: bool = False,
        name: str | None = None,
    ) -> Shape:
        """Round selected edges with one exact radius in mm.

        Combine named or semantic selections with +. Set tangent_chain=True
        for native tangent propagation; the default selects exact edges only.
        The optional name labels this operation, not the result body.
        A list of XYZ points selects
        fixed locations in the owning component's coordinates.
        """
        return self._edge_modifier(
            "fillet", radius, edges, tangent_chain=tangent_chain, name=name
        )

    def chamfer(
        self,
        distance: Scalar,
        *,
        distance2: Scalar | None = None,
        flip: bool = False,
        edges: Edges | Anchor | list[tuple[float, float, float]] = Edges.VERTICAL,
        tangent_chain: bool = False,
        name: str | None = None,
    ) -> Shape:
        """Bevel selected edges with equal or two independent setbacks in mm.

        With distance2, flip requests reversed native adjacent-face order.
        SolidCraft 0.50.0 rejects flip=True until orientation is qualified.
        The same owner-local selection vocabulary as fillet is used.
        Set tangent_chain=True to include native tangent continuations.
        The optional name labels this operation, not the result body.
        """
        return self._edge_modifier(
            "chamfer", distance, edges, distance2, flip, tangent_chain, name
        )

    def draft(
        self,
        angle_deg: Scalar,
        *,
        faces: (
            Faces
            | SegmentReference
            | list[Faces | SegmentReference]
            | tuple[Faces | SegmentReference, ...]
        ),
        neutral_plane: Plane | ConstructionPlane,
        pull: Axis | Vector | None = None,
    ) -> Shape:
        """Tilt selected planar faces about a neutral plane.

        Args:
            angle_deg: Signed nonzero draft angle in degrees.
            faces: Distinct cardinal faces or authored straight profile segments.
            neutral_plane: Standard or translated plane retaining its section.
            pull: Direction parallel or opposite to the plane normal.
                Defaults to the plane normal.

        Returns:
            The same body history with the Draft operation.
        """
        self._require_scalar_result()
        require_owned(self)
        requested: tuple[Faces | SegmentReference, ...]
        if isinstance(faces, (Faces, SegmentReference)):
            requested = (faces,)
        elif isinstance(faces, (tuple, list)):
            requested = tuple(faces)
        else:
            raise ForgeError(
                "INVALID_DRAFT",
                "Expected cardinal Faces or authored segment references.",
                "model_definition",
            )
        selection: list[Faces | str] = []
        for face in requested:
            if isinstance(face, Faces):
                selection.append(face)
            elif isinstance(face, SegmentReference):
                actual = self.segments.get(face.name)
                if (
                    actual is None
                    or actual.source is not face.source
                    or actual.index != face.index
                ):
                    raise ForgeError(
                        "INVALID_DRAFT",
                        "Segment reference does not belong to the authored contour.",
                        "model_definition",
                    )
                selection.append(face.name)
            else:
                raise ForgeError(
                    "INVALID_DRAFT",
                    "Expected cardinal Faces or authored segment references.",
                    "model_definition",
                )
        if pull is not None and not isinstance(pull, (Axis, Vector)):
            raise ForgeError(
                "INVALID_DRAFT", "Expected Axis or Vector pull.", "model_definition"
            )
        support = (
            plane_intent(neutral_plane)
            if isinstance(neutral_plane, ConstructionPlane)
            else neutral_plane
        )
        result = Shape(
            ShapeIR(
                DraftIR(
                    self._intent,
                    dimension_value(angle_deg),
                    tuple(selection),
                    support,
                    None if pull is None else pull.unit_vector(),
                ),
                name=self.name,
            )
        )
        register(result, self)
        return result

    def shell(
        self,
        thickness: Scalar,
        *,
        open: Faces | list[Faces] | tuple[Faces, ...] = Faces.TOP,
    ) -> Shape:
        """Create a native inward shell with the selected faces removed.

        Args:
            thickness: Positive wall thickness in mm.
            open: One or more distinct cardinal faces in component coordinates.

        Returns:
            The same body history with the native shell operation.
        """
        self._require_scalar_result()
        require_owned(self)
        openings: tuple[Faces, ...]
        if isinstance(open, Faces):
            openings = (open,)
        elif isinstance(open, (list, tuple)):
            openings = tuple(open)
        else:
            raise ForgeError(
                "INVALID_SHELL", "Expected cardinal Faces.", "model_definition"
            )
        result = Shape(
            ShapeIR(
                ShellIR(self._intent, dimension_value(thickness), openings),
                name=self.name,
            )
        )
        register(result, self)
        return result

    def fold(
        self,
        *,
        line: OpenSketchChain | tuple[FixedPoint, FixedPoint] | list[FixedPoint],
        angle: Scalar = 90,
        fixed: FixedPoint | None = None,
        position: str = "centerline",
        flip: bool = False,
    ) -> Shape:
        """Fold existing sheet material along a straight line.

        Args:
            line: Completed Sketch.line or two fixed XY/XYZ points.
            angle: Signed bend angle in degrees.
            fixed: A fixed point on the side that stays put.
            position: Bend-zone reference: centerline, start, end or mould.
            flip: Reverse the bend direction.

        Returns:
            The same sheet body with its authored fold history.
        """
        from cbpf.frontend.sketch import OpenSketchChain

        self._require_scalar_result()
        require_application(self)
        if isinstance(line, OpenSketchChain):
            owner = line._owner
            require_application(owner)
            sketch = owner.to_ir()
            if sketch.open_chain is not line._intent:
                raise ForgeError(
                    "INVALID_SHEET_METAL",
                    "Expected the exact completed fold line.",
                    "model_definition",
                )
            intent = SheetFoldIR(
                self._intent, sketch, dimension_value(angle), fixed, position, flip
            )
            result = Shape(ShapeIR(intent, name=self.name))
            register(result, self, owner)
            return result
        if not isinstance(line, (list, tuple)) or len(line) != 2:
            raise ForgeError(
                "INVALID_SHEET_METAL",
                "Fold requires a sketch line or two fixed points.",
                "model_definition",
            )
        intent = SheetFoldIR(
            self._intent,
            (line[0], line[1]),
            dimension_value(angle),
            fixed,
            position,
            flip,
        )
        result = Shape(ShapeIR(intent, name=self.name))
        register(result, self)
        return result

    def flange(
        self,
        *,
        edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges,
        height: Scalar,
        angle: Scalar = 90,
        height_from: str | None = None,
        position: str | None = None,
        flip: bool = False,
    ) -> Shape:
        """Add native edge flanges to existing sheet material.

        Args:
            edges: Fixed XYZ picks or cardinal edge-pair selectors.
            height: Positive flange height in mm.
            angle: Signed authored bend angle in degrees.
            height_from: Optional outer, inner or tangent height origin.
            position: Optional bend position relative to the selected edge.
            flip: Reverse the flange direction.

        Returns:
            The same sheet body with its authored flange history.
        """
        self._require_scalar_result()
        require_application(self)
        selection = Edges.from_anchor(edges) if isinstance(edges, Anchor) else edges
        if isinstance(selection, Edges):
            selection = self._normalize_edges(selection)
        intent = SheetEdgeFlangeIR(
            self._intent,
            tuple(selection) if isinstance(selection, (tuple, list)) else selection,
            dimension_value(height),
            dimension_value(angle),
            height_from,
            position,
            flip,
        )
        result = Shape(ShapeIR(intent, name=self.name))
        register(result, self)
        return result

    def hem(
        self,
        *,
        edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges,
        length: Scalar,
        gap: Scalar | None = None,
        flip: bool = False,
    ) -> Shape:
        """Fold native sheet edges back through 180 degrees.

        Args:
            edges: Fixed XYZ picks or cardinal edge-pair selectors.
            length: Positive hem length in mm.
            gap: Optional positive gap in mm.
            flip: Reverse the hem direction.

        Returns:
            The same sheet body with its authored hem history.
        """
        self._require_scalar_result()
        require_application(self)
        selection = Edges.from_anchor(edges) if isinstance(edges, Anchor) else edges
        if isinstance(selection, Edges):
            selection = self._normalize_edges(selection)
        intent = SheetHemIR(
            self._intent,
            tuple(selection) if isinstance(selection, (tuple, list)) else selection,
            dimension_value(length),
            None if gap is None else dimension_value(gap),
            flip,
        )
        result = Shape(ShapeIR(intent, name=self.name))
        register(result, self)
        return result

    def path_flange(
        self,
        *,
        edge: XYZ,
        path: OpenSketchChain,
        radius: Scalar | None = None,
    ) -> Shape:
        """Add a native flange along a completed straight-segment path.

        Args:
            edge: Fixed XYZ point on the source sheet edge.
            path: Completed owned line-only open Sketch chain.
            radius: Optional positive bend radius in mm.

        Returns:
            The same sheet body with its authored path flange history.
        """
        from cbpf.frontend.sketch import OpenSketchChain

        self._require_scalar_result()
        require_application(self)
        if not isinstance(path, OpenSketchChain):
            raise ForgeError(
                "INVALID_SHEET_METAL",
                "Sheet path flange requires a finished line-only chain.",
                "model_definition",
            )
        owner = path._owner
        require_application(owner)
        sketch = owner.to_ir()
        if sketch.open_chain is not path._intent:
            raise ForgeError(
                "INVALID_SHEET_METAL",
                "Expected the exact completed path flange chain.",
                "model_definition",
            )
        intent = SheetPathFlangeIR(
            self._intent,
            edge,
            sketch,
            None if radius is None else dimension_value(radius),
        )
        result = Shape(ShapeIR(intent, name=self.name))
        register(result, self, owner)
        return result

    def perforate(
        self,
        *,
        diameter: Scalar,
        pitch: Scalar,
        margin: Scalar | None = None,
        pattern: str = "staggered",
    ) -> Shape:
        """Add native sheet manufacturing perforation metadata.

        Args:
            diameter: Positive perforation diameter in mm.
            pitch: Positive center spacing in mm.
            margin: Optional positive edge clearance in mm.
            pattern: Staggered or square perforation pattern.

        Returns:
            The same sheet body with authored manufacturing intent, not
            physical holes in its 3D boundary representation.
        """
        self._require_scalar_result()
        require_application(self)
        intent = SheetPerforateIR(
            self._intent,
            dimension_value(diameter),
            dimension_value(pitch),
            None if margin is None else dimension_value(margin),
            pattern,
        )
        result = Shape(ShapeIR(intent, name=self.name))
        register(result, self)
        return result

    def to_ir(self) -> ShapeIR:
        """Return the immutable intent; no second tree is built."""
        return self._intent

    def _split_side(self, keep: Keep) -> Shape:
        """Resolve the same semantic view without registering geometry on read."""
        require_owned(self)
        geometry = self._intent.geometry
        if not isinstance(geometry, SplitIR) or geometry.keep is not Keep.BOTH:
            raise ForgeError(
                "INVALID_SPLIT",
                "Select a side of a complete Split result.",
                "model_definition",
            )
        if self._split_views is None:
            views = []
            for role in (Keep.POSITIVE, Keep.NEGATIVE):
                view = Shape.__new__(Shape)
                view._configuration = None
                view._parameter_edits = ()
                view._intent = ShapeIR(SplitSideIR(self._intent, role))
                view._split_parent = self
                views.append(view)
            self._split_views = (views[0], views[1])
        for view in self._split_views:
            track_owned(view, support=self)
            track_owned(view._intent, support=self)
        return self._split_views[0 if keep is Keep.POSITIVE else 1]

    def _activate_split_side(self) -> None:
        """Replace the current aggregate with both roles on first consumption."""
        parent = self._split_parent
        require_owned(self)
        if parent is None:
            return
        require_owned(parent)
        if not any(root is parent for root in active_owner_roots(required=False)):
            return
        require_material_roots(parent, operation="Split", code="INVALID_SPLIT")
        views = parent._split_views
        assert views is not None
        register(views[0], parent, intent=views[0]._intent)
        register(views[1], intent=views[1]._intent)

    def _require_scalar_result(
        self, *, allow_scale: bool = False, allow_retained_move: bool = False
    ) -> None:
        """Reject terminal results and unsupported uses of restricted histories."""
        if not allow_scale and has_scale_history(self._intent):
            raise ForgeError(
                "INVALID_SCALE",
                "Scale history supports only ordered Scale, Move and Rotate operations.",
                "model_definition",
            )
        partition = split_history(self._intent)
        if partition is not None and not (
            allow_retained_move and partition.keep is not Keep.BOTH
        ):
            raise ForgeError(
                "INVALID_SPLIT",
                "Split material result is terminal.",
                "model_definition",
            )
        if isinstance(self._intent.geometry, JointCutIR):
            raise ForgeError(
                "INVALID_BOOLEAN",
                "Joint material result is terminal.",
                "model_definition",
            )

    def _edge_modifier(
        self,
        kind: Literal["fillet", "chamfer"],
        size: Scalar,
        edges: Edges | Anchor | list[tuple[float, float, float]],
        distance2: Scalar | None = None,
        flip: bool = False,
        tangent_chain: bool = False,
        name: str | None = None,
    ) -> Shape:
        self._require_scalar_result()
        require_owned(self)
        if isinstance(edges, list):
            selection = Edges("points", points=tuple(edges))
        elif isinstance(edges, Anchor):
            selection = Edges.from_anchor(edges)
        else:
            selection = edges
        if isinstance(selection, Edges):
            selection = self._normalize_edges(selection)
        result = Shape(
            ShapeIR(
                EdgeModifierIR(
                    self._intent,
                    dimension_value(size),
                    selection,
                    kind=kind,
                    distance2=None if distance2 is None else dimension_value(distance2),
                    flip=flip,
                    tangent_chain=tangent_chain,
                ),
                name=self.name,
                operation_name=name,
            )
        )
        register(result, self)
        return result

    def _normalize_edges(self, selection: Edges) -> Edges:
        """Resolve authored names and ownership independently for each member."""
        if selection.kind == "union":
            return replace(
                selection,
                members=tuple(
                    self._normalize_edges(member) for member in selection.members
                ),
            )
        if selection.kind in ("vertices", "profile"):
            collection = (
                self.vertices if selection.kind == "vertices" else self.segments
            )
            names: list[str] = []
            for item in selection.names:
                if isinstance(item, str):
                    if item in collection:
                        matches = [item]
                    else:
                        matches = [
                            name for name in collection if fnmatchcase(name, item)
                        ]
                else:
                    actual = collection.get(item.name)
                    matches = (
                        [item.name]
                        if actual is not None
                        and actual.source is item.source
                        and actual.index == item.index
                        else []
                    )
                if not matches:
                    raise ForgeError(
                        "INVALID_EDGE_SELECTION",
                        "Unknown named edge or reference from another contour.",
                        "model_definition",
                    )
                names.extend(name for name in matches if name not in names)
            selection = replace(selection, names=tuple(names))
        return selection

    def _accepts_relation(self, relation: Relation) -> bool:
        return relation in {Relation.JOIN, Relation.CUT, Relation.INTERSECT}

    def _source_key(self) -> object:
        return self.to_ir()

    def _apply_to(self, receiver: ShapeIR, relation: Relation) -> Application:
        self._require_scalar_result()
        require_application(self)
        operation: Literal["join", "cut", "intersect"]
        if relation is Relation.JOIN:
            operation = "join"
        elif relation is Relation.CUT:
            operation = "cut"
        else:
            assert relation is Relation.INTERSECT
            operation = "intersect"
        intent = ShapeIR(
            BooleanIR(receiver, self.to_ir(), operation), name=receiver.name
        )
        return Application((intent,), (self,))

    def _apply_operand(self, other: object, relation: Relation) -> Shape:
        if not isinstance(other, Operand) or not other._accepts_relation(relation):
            return NotImplemented
        self._require_scalar_result()
        require_application(self)
        application = other._apply_to(self.to_ir(), relation)
        if (
            not isinstance(application, Application)
            or not isinstance(application.steps, tuple)
            or not application.steps
            or not all(isinstance(step, ShapeIR) for step in application.steps)
            or not isinstance(application.consumed, tuple)
            or not all(isinstance(root, Shape) for root in application.consumed)
        ):
            raise ForgeError(
                "INVALID_FEATURE", "Invalid prepared application.", "model_definition"
            )
        require_application(*application.consumed)
        previous = self.to_ir()
        for intent in application.steps:
            geometry = intent.geometry
            receiver = (
                geometry.left
                if isinstance(geometry, BooleanIR)
                else geometry.source
                if isinstance(geometry, SourceOperationIR)
                else None
            )
            if receiver is not previous:
                raise ForgeError(
                    "INVALID_FEATURE",
                    "Invalid applied receiver chain.",
                    "model_definition",
                )
            previous = intent
        intents, scope = prepare_capture(application.steps)
        results = []
        for intent in intents:
            result = Shape.__new__(Shape)
            result._configuration = None
            result._parameter_edits = ()
            result._intent = intent
            results.append(result)
        final = results[-1]
        prior_capture = scope._intent if scope is not None else None
        try:
            with atomic_registration():
                for intermediate in results[:-1]:
                    track_owned(intermediate)
                    track_owned(intermediate.to_ir())
                register(final, self, *application.consumed, intent=final.to_ir())
                if scope is not None:
                    scope._intent = final.to_ir()
        except BaseException:
            if scope is not None:
                scope._intent = prior_capture
            raise
        return final

    def _pattern_source(
        self,
        source: Shape
        | PlacedHole
        | PlacedPlasticFeature
        | Sequence[Shape | PlacedHole | PlacedPlasticFeature]
        | None,
        feature: Feature | None,
    ) -> tuple[str | None, int | None, int | None, tuple[int, ...] | None]:
        """Bind exact authored sources, preserving singular legacy selectors."""
        self._require_scalar_result()
        if source is None:
            name = None if feature is None else feature._reference(self._intent)
            return name, None, None, None
        if feature is not None:
            raise ForgeError(
                "INVALID_FEATURE",
                "Pass an applied source, or a named feature, not both.",
                "model_definition",
            )
        targets = self._applied_sources(source)
        if len(targets) > 1:
            refs = operation_offsets(self._intent, targets, eligible=is_pattern_source)
            return None, None, None, refs
        target = targets[0]
        for index, operation in enumerate(self._intent.pattern_history()):
            if operation is target:
                return None, index, None, None
        return (
            None,
            None,
            operation_offsets(self._intent, (target,), eligible=is_pattern_source)[0],
            None,
        )

    def _applied_sources(self, source: object) -> tuple[ShapeIR, ...]:
        """Normalize and resolve a nonempty selection for applied repetition."""
        sources = tuple(source) if isinstance(source, Sequence) else (source,)
        if not sources:
            raise ForgeError(
                "INVALID_FEATURE", "Expected applied sources.", "model_definition"
            )
        return tuple(self._resolve_applied_source(item) for item in sources)

    def _resolve_applied_source(self, source: object) -> ShapeIR:
        """Resolve one exact authored operand or applied result."""
        if not isinstance(source, Operand):
            raise ForgeError(
                "INVALID_FEATURE", "Expected an applied source.", "model_definition"
            )
        key = source._source_key()
        require_owned(self, key)
        return resolve_applied(self._intent, key, eligible=is_pattern_source)

    def _pattern(self, intent: BodyPatternIR) -> Shape:
        self._require_scalar_result()
        require_owned(self)
        result = Shape(ShapeIR(intent))
        register(result, self)
        return result
