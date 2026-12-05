"""Deterministic authored datum placement, without native handles or a solver."""

import math
from dataclasses import dataclass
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
from forge.ir.coordinates import ScalarValue, ScalarXYZ
from forge.ir.primitives3d import BoxIR, CylinderIR, SphereIR
from forge.ir.scalar import add_scalar, scalar_value, scale_scalar
from forge.ir.shape import BodyMoveIR, BodyRenameIR, BodyRotateIR, Reference
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ, Frame, dot
from forge.shared.geometry.rotation import Matrix3, multiply, rotation_matrix

_IDENTITY: Matrix3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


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
        delta = _project(_subtract(target_point, child_point), target_basis.z)
        position = _add(root_pose.position, _scale(delta, target_basis.z))
        return PlacementIR(root, "at", position, relative=relative)

    if child.anchor.value != "bottom":
        raise _invalid("Surface placement requires a local bottom datum.")
    x, y = relative.offset
    desired = _add(
        target_point,
        _add(_scale(x, target_basis.x), _scale(y, target_basis.y)),
    )
    mated = target_basis.mated()
    delta_rotation = multiply(_basis(mated), _transpose(_basis(child_basis)))
    rotation = multiply(delta_rotation, root_pose.rotation)
    lever = _subtract(child_point, root_pose.position)
    position = _subtract(desired, _rotate(delta_rotation, lever))
    return PlacementIR(root, "at", position, _euler(rotation), relative=relative)


@dataclass(frozen=True)
class _Pose:
    position: ScalarXYZ = (0, 0, 0)
    rotation: Matrix3 = _IDENTITY

    def apply(self, action: PlacementIR) -> "_Pose":
        if action.operation == "move":
            return _Pose(_add(self.position, action.xyz), self.rotation)
        if action.operation == "rotate":
            x, y, z = (scalar_value(value) for value in action.xyz)
            return _Pose(
                self.position, multiply(rotation_matrix((x, y, z)), self.rotation)
            )
        return _Pose(
            action.xyz,
            self.rotation
            if action.rotation is None
            else rotation_matrix(action.rotation),
        )

    def compose(self, child: "_Pose") -> "_Pose":
        return _Pose(
            _add(self.position, _rotate(self.rotation, child.position)),
            multiply(self.rotation, child.rotation),
        )


def _owner_poses(objects: tuple[OwnerObject, ...]) -> dict[int, _Pose]:
    poses: dict[int, _Pose] = {}
    for item in objects:
        if isinstance(item, ComponentIR):
            poses[id(item)] = _Pose()
        elif isinstance(item, OccurrenceIR):
            if id(item.source) not in poses:
                raise _invalid("Linked datum occurrence must retain its source.")
            poses[id(item)] = poses[id(item.source)] if item.inherit_pose else _Pose()
        elif isinstance(item, PlacementIR):
            if id(item.target) not in poses:
                raise _invalid("Missing earlier occurrence placement.")
            poses[id(item.target)] = poses[id(item.target)].apply(item)
    return poses


def _world_datum(
    datum: OccurrenceDatum, poses: dict[int, _Pose]
) -> tuple[ScalarXYZ, Frame]:
    pose = poses[id(datum.path[0])]
    for parent, child in zip(datum.path, datum.path[1:], strict=False):
        local = _owner_poses(definition_of(parent).objects)
        pose = pose.compose(local[id(child)])
    point, basis = _local_datum(datum)
    return _add(pose.position, _rotate(pose.rotation, point)), Frame(
        x=_rotate_vector(pose.rotation, basis.x),
        y=_rotate_vector(pose.rotation, basis.y),
        z=_rotate_vector(pose.rotation, basis.z),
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
    point = _add(
        datum.shape.primitive_center_coordinates(),
        _scale(scale_scalar(size, 0.5), basis.z),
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


def _factor(value: float) -> float:
    for exact in (-1.0, 0.0, 1.0):
        if math.isclose(value, exact, abs_tol=1e-12, rel_tol=0):
            return exact
    return value


def _add(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    return add_scalar(a[0], b[0]), add_scalar(a[1], b[1]), add_scalar(a[2], b[2])


def _subtract(a: ScalarXYZ, b: ScalarXYZ) -> ScalarXYZ:
    return (
        add_scalar(a[0], scale_scalar(b[0], -1)),
        add_scalar(a[1], scale_scalar(b[1], -1)),
        add_scalar(a[2], scale_scalar(b[2], -1)),
    )


def _scale(value: ScalarValue, direction: XYZ) -> ScalarXYZ:
    x, y, z = direction
    return (
        scale_scalar(value, _factor(x)),
        scale_scalar(value, _factor(y)),
        scale_scalar(value, _factor(z)),
    )


def _project(point: ScalarXYZ, direction: tuple[float, ...]) -> ScalarValue:
    x, y, z = (
        scale_scalar(value, _factor(factor))
        for value, factor in zip(point, direction, strict=True)
    )
    return add_scalar(add_scalar(x, y), z)


def _rotate(matrix: Matrix3, point: ScalarXYZ) -> ScalarXYZ:
    return (
        _project(point, matrix[0]),
        _project(point, matrix[1]),
        _project(point, matrix[2]),
    )


def _rotate_vector(matrix: Matrix3, vector: XYZ) -> XYZ:
    x, y, z = _rotate(matrix, vector)
    return scalar_value(x), scalar_value(y), scalar_value(z)


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_OCCURRENCE_DATUM", message, "model_definition")
