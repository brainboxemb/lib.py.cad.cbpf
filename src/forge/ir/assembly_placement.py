"""Deterministic authored datum placement, without native handles or a solver."""

import math
from typing import Literal, cast

from forge.ir.component import (
    ComponentIR,
    OccurrenceDatum,
    OccurrenceIR,
    OwnerObject,
    PlacementIR,
    RelativePlacementIR,
    definition_of,
)
from forge.ir.coordinates import (
    ScalarValue,
    ScalarXYZ,
    add_xyz,
    project_xyz,
    rotate_vector,
    rotate_xyz,
    scale_xyz,
    subtract_xyz,
)
from forge.ir.parameter import DimensionedLiteralIR, ParameterIR
from forge.ir.pose import Pose
from forge.ir.primitives3d import BoxIR, CylinderIR, SphereIR
from forge.ir.scalar import (
    BinaryIR,
    FunctionIR,
    LiteralIR,
    NegateIR,
    ScalarIR,
    scale_scalar,
)
from forge.ir.shape import BodyMoveIR, BodyRenameIR, BodyRotateIR, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ, Frame, dot
from forge.shared.geometry.rotation import Matrix3, multiply, rotation_matrix


def resolve_relative(
    relative: RelativePlacementIR, objects: tuple[OwnerObject, ...]
) -> PlacementIR:
    """Resolve ordered semantic datums to a typed absolute placement action.

    Preserve the original support and child paths in the IR. The existing
    backend's first editable placement boundary still applies.
    """
    poses = _owner_poses(objects)
    support = relative.support
    child = relative.child
    root = child.path[0]
    if id(root) not in poses or id(support.path[0]) not in poses:
        raise _invalid("Both datum roots must belong to the current assembly owner.")
    target_point, target_basis = _world_datum(support, poses)
    child_point, child_basis = _world_datum(child, poses)
    root_pose = poses[id(root)]
    if relative.mode == "align":
        if not math.isclose(
            abs(dot(target_basis.z, child_basis.z)), 1, rel_tol=0, abs_tol=1e-9
        ):
            raise _invalid("Alignment requires parallel datum planes.")
        delta = project_xyz(subtract_xyz(target_point, child_point), target_basis.z)
        position = add_xyz(root_pose.position, scale_xyz(delta, target_basis.z))
        return PlacementIR(root, "at", position, relative=relative)

    if child.anchor.value != "bottom":
        raise _invalid("Surface placement requires a local bottom datum.")
    x, y = relative.offset
    desired = add_xyz(
        target_point,
        add_xyz(scale_xyz(x, target_basis.x), scale_xyz(y, target_basis.y)),
    )
    mated = target_basis.mated()
    delta_rotation = multiply(_basis(mated), _transpose(_basis(child_basis)))
    rotation = multiply(delta_rotation, root_pose.rotation)
    lever = subtract_xyz(child_point, root_pose.position)
    position = subtract_xyz(desired, rotate_xyz(delta_rotation, lever))
    return PlacementIR(root, "at", position, _euler(rotation), relative=relative)


def validate_relative_snapshot(
    action: PlacementIR, objects: tuple[OwnerObject, ...]
) -> None:
    """Require derived placement to agree with its exact authored datum history."""
    assert action.relative is not None
    expected = resolve_relative(action.relative, objects)
    if action.target is not expected.target or not all(
        _same_scalar(a, b) for a, b in zip(action.xyz, expected.xyz, strict=True)
    ):
        raise _invalid("Relative datum snapshot has inconsistent coordinates.")
    if action.rotation is None or expected.rotation is None:
        if action.rotation is not expected.rotation:
            raise _invalid("Relative datum snapshot has inconsistent rotation.")
    else:
        actual_matrix = rotation_matrix(action.rotation)
        expected_matrix = rotation_matrix(expected.rotation)
        if any(
            not math.isclose(a, b, rel_tol=0, abs_tol=1e-8)
            for actual, wanted in zip(actual_matrix, expected_matrix, strict=True)
            for a, b in zip(actual, wanted, strict=True)
        ):
            raise _invalid("Relative datum snapshot has inconsistent rotation.")


def _same_scalar(a: ScalarValue, b: ScalarValue) -> bool:
    if isinstance(a, ParameterIR) or isinstance(b, ParameterIR):
        return a is b
    if isinstance(a, BinaryIR) and isinstance(b, BinaryIR):
        return (
            a.operator == b.operator
            and _same_scalar(a.left, b.left)
            and _same_scalar(a.right, b.right)
        )
    if isinstance(a, NegateIR) and isinstance(b, NegateIR):
        return _same_scalar(a.operand, b.operand)
    if isinstance(a, FunctionIR) and isinstance(b, FunctionIR):
        return (
            a.name == b.name
            and len(a.arguments) == len(b.arguments)
            and all(
                _same_scalar(x, y)
                for x, y in zip(a.arguments, b.arguments, strict=True)
            )
        )
    if isinstance(a, (LiteralIR, DimensionedLiteralIR)):
        return type(a) is type(b) and a == b
    return not isinstance(a, ScalarIR) and not isinstance(b, ScalarIR) and a == b


def _owner_poses(objects: tuple[OwnerObject, ...]) -> dict[int, Pose]:
    poses: dict[int, Pose] = {}
    for item in objects:
        if isinstance(item, ComponentIR):
            poses[id(item)] = Pose()
        elif isinstance(item, OccurrenceIR):
            if id(item.source) not in poses:
                raise _invalid("Linked datum occurrence must retain its source.")
            poses[id(item)] = poses[id(item.source)] if item.inherit_pose else Pose()
        elif isinstance(item, PlacementIR):
            if id(item.target) not in poses:
                raise _invalid("Missing earlier occurrence placement.")
            poses[id(item.target)] = poses[id(item.target)].apply(item)
    return poses


def _world_datum(
    datum: OccurrenceDatum, poses: dict[int, Pose]
) -> tuple[ScalarXYZ, Frame]:
    pose = poses[id(datum.path[0])]
    for parent, child in zip(datum.path, datum.path[1:], strict=False):
        local = _owner_poses(definition_of(parent).objects)
        pose = pose.compose(local[id(child)])
    point, basis = _local_datum(datum)
    return add_xyz(pose.position, rotate_xyz(pose.rotation, point)), Frame(
        x=rotate_vector(pose.rotation, basis.x),
        y=rotate_vector(pose.rotation, basis.y),
        z=rotate_vector(pose.rotation, basis.z),
    )


def _local_datum(datum: OccurrenceDatum) -> tuple[ScalarXYZ, Frame]:
    name = cast(
        Literal["top", "bottom", "left", "right", "front", "back"],
        datum.anchor.value,
    )
    reference = Reference(datum.shape, name)
    geometry = datum.shape.geometry
    if reference.is_extrusion_datum or isinstance(
        geometry, (BoxIR, BodyMoveIR, BodyRotateIR, BodyRenameIR)
    ):
        # The existing authored extrusion datum resolver also handles Box
        # and supported rigid history. Do not invent bounds for other shapes.
        return reference.extrusion_datum()
    if isinstance(geometry, CylinderIR):
        size = geometry.height if datum.anchor.vector[2] else geometry.diameter
    elif isinstance(geometry, SphereIR):
        size = scale_scalar(geometry.radius, 2)
    else:
        raise _invalid(
            "Datum requires supported authored primitive or extrusion geometry."
        )
    basis = reference.orientation_frame()
    point = add_xyz(
        datum.shape.primitive_center_coordinates(),
        scale_xyz(scale_scalar(size, 0.5), basis.z),
    )
    return point, basis


def _basis(frame: Frame) -> Matrix3:
    return _transpose((frame.x, frame.y, frame.z))


def _transpose(matrix: Matrix3) -> Matrix3:
    return tuple(tuple(matrix[j][i] for j in range(3)) for i in range(3))


def _euler(matrix: Matrix3) -> XYZ:
    """Invert the existing XYZ rotation convention, including cardinal gimbal lock."""
    y = math.asin(max(-1, min(1, -matrix[2][0])))
    if abs(math.cos(y)) > 1e-9:
        x = math.atan2(matrix[2][1], matrix[2][2])
        z = math.atan2(matrix[1][0], matrix[0][0])
    else:
        x = 0.0
        z = math.atan2(-matrix[0][1], matrix[1][1])
    angles = (math.degrees(x), math.degrees(y), math.degrees(z))
    actual = rotation_matrix(angles)
    if any(
        not math.isclose(actual[i][j], matrix[i][j], rel_tol=0, abs_tol=1e-8)
        for i in range(3)
        for j in range(3)
    ):
        raise _invalid("Cannot express datum orientation as a proper rigid rotation.")
    return angles


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_OCCURRENCE_DATUM", message, "model_definition")
