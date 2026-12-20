"""Construction of solid transforms and datum placement operations."""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

import cbpf.frontend.shapes.shape3d as material
from cbpf.frontend.authoring import (
    atomic_registration,
    require_body_copy_source,
    require_material_roots,
    require_owned,
)
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.frontend.transformations.rotation import rotation_arguments
from cbpf.ir.operations.history import MaterialUse, is_pattern_source
from cbpf.ir.shape import (
    AlignmentIR,
    AttachmentIR,
    BodyCopyIR,
    BodyMirrorIR,
    FeatureMirrorIR,
    Reference,
    ScalarValue,
    ScalarXYZ,
    ScaleIR,
    Shape3DIR,
    SplitSideIR,
    split_history,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Plane
from cbpf.shared.geometry.frame import XYZ
from cbpf.shared.geometry.plane import ConstructionPlane
from cbpf.shared.geometry.scale_pivot import ScalePivot

if TYPE_CHECKING:
    from cbpf.frontend.features.feature import Feature
    from cbpf.frontend.primitives3d.hole import PlacedHole
    from cbpf.frontend.primitives3d.plastic import PlacedPlasticFeature


def move_solid(body: Shape3D, x: Scalar = 0, y: Scalar = 0, z: Scalar = 0) -> Shape3D:
    """Retain relative displacement and exact Split-side activation."""
    body._require_scalar_result(MaterialUse.MOVE)
    partition = split_history(body._intent)
    if isinstance(partition, SplitSideIR):
        intent = body._intent.translated(
            dimension_value(x), dimension_value(y), dimension_value(z)
        )
        with atomic_registration():
            body._activate_split_side()
            require_material_roots(body, operation="Move", code="INVALID_SPLIT")
            if intent is body._intent:
                return body
            return material._commit_application((intent,), body)
    if partition is not None:
        require_material_roots(body, operation="Move", code="INVALID_SPLIT")
    else:
        require_owned(body)
    intent = body._intent.translated(
        dimension_value(x), dimension_value(y), dimension_value(z)
    )
    return material._commit_application((intent,), body)


def rotate_solid(
    body: Shape3D,
    axis: Axis | None = None,
    angle: Scalar | None = None,
    *,
    x: Scalar | None = None,
    y: Scalar | None = None,
    z: Scalar | None = None,
) -> Shape3D:
    """Convert the existing axis-angle or XYZ rotation form."""
    body._require_scalar_result(MaterialUse.ROTATE)
    require_owned(body)
    angles = rotation_arguments(axis, angle, x=x, y=y, z=z)
    prepared = body._intent.rotated(
        dimension_value(angles[0]),
        dimension_value(angles[1]),
        dimension_value(angles[2]),
    )
    return material._commit_application((prepared,), body)


def scale_solid(
    body: Shape3D,
    factor: Scalar | tuple[Scalar, Scalar, Scalar],
    *,
    origin: XYZ | ScalePivot = (0, 0, 0),
) -> Shape3D:
    """Prepare the existing exclusive scaling operation."""
    body._require_scalar_result(MaterialUse.SCALE)
    remaining = material._require_exclusive_roots(
        body, operation="Scale", code="INVALID_SCALE"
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
    intent = Shape3DIR(ScaleIR(body._intent, value, origin), name=body.name)
    return material._commit_exclusive(intent, remaining, body)


def mirror_solid(
    body: Shape3D,
    plane: Plane | ConstructionPlane,
    *,
    source: Shape3D
    | PlacedHole
    | PlacedPlasticFeature
    | Sequence[Shape3D | PlacedHole | PlacedPlasticFeature]
    | None = None,
    feature: Feature | None = None,
) -> Shape3D:
    """Reflect either a body or exact applied operations."""
    body._require_scalar_result()
    require_owned(body)
    support = plane_intent(plane) if isinstance(plane, ConstructionPlane) else plane
    if source is None and feature is None:
        intent = Shape3DIR(BodyMirrorIR(body._intent, support), name=body.name)
    else:
        if source is not None and feature is not None:
            raise ForgeError(
                "INVALID_FEATURE",
                "Pass an applied source, or a named feature, not both.",
                "model_definition",
            )
        targets: tuple[Shape3DIR, ...]
        if feature is not None:
            target = feature._configuration_target()
            require_owned(body, target)
            targets = (target,)
        else:
            targets = body._applied_sources(source)
        refs = body._intent.operations.offsets(targets, eligible=is_pattern_source)
        intent = Shape3DIR(FeatureMirrorIR(body._intent, support, refs), name=body.name)
    return material._commit_application((intent,), body)


def copy_solid(body: Shape3D, *, name: str | None = None) -> Shape3D:
    """Create an independent body copy."""
    body._require_scalar_result()
    require_body_copy_source(body)
    return Shape3D(Shape3DIR(BodyCopyIR(body._intent), name=name))


def position_solid(
    body: Shape3D,
    x: Scalar = 0,
    y: Scalar = 0,
    z: Scalar = 0,
    *,
    anchor: Anchor | str | None = None,
) -> Shape3D:
    """Position the body at absolute coordinates."""
    body._require_scalar_result()
    require_owned(body)
    prepared = body._intent.positioned(
        dimension_value(x), dimension_value(y), dimension_value(z), anchor
    )
    return material._commit_application((prepared,), body)


def attach_solid(body: Shape3D, target: Reference, child: Reference) -> Shape3D:
    """Attach the exact child datum to a target datum."""
    _require_child_reference(body, child)
    _require_target_reference(body, target)
    prepared = Shape3DIR(AttachmentIR(target, child), name=body.name)
    return material._commit_application((prepared,), body)


def place_on_solid(
    body: Shape3D, target: Reference, *, x: Scalar = 0, y: Scalar = 0
) -> Shape3D:
    """Place the local bottom on a target datum."""
    _require_target_reference(body, target)
    prepared = Shape3DIR(
        AttachmentIR(target, body.bottom, (dimension_value(x), dimension_value(y))),
        name=body.name,
    )
    return material._commit_application((prepared,), body)


def align_solid(body: Shape3D, target: Reference, child: Reference) -> Shape3D:
    """Align the exact child datum without changing its orientation."""
    _require_child_reference(body, child)
    _require_target_reference(body, target)
    prepared = Shape3DIR(AlignmentIR(target, child), name=body.name)
    return material._commit_application((prepared,), body)


def _require_child_reference(body: Shape3D, child: Reference) -> None:
    if not isinstance(child, Reference) or child.owner is not body._intent:
        raise ForgeError(
            "INVALID_REFERENCE",
            "Child reference must belong to this shape.",
            "model_definition",
        )


def _require_target_reference(body: Shape3D, target: Reference) -> None:
    body._require_scalar_result()
    require_owned(body)
    if isinstance(target, Reference):
        require_owned(target.owner)
