"""Typed interface for translating one placed solid primitive."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from cbpf.backend.solidcraft.commands.command import BodyCommand
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import add_scalar
from cbpf.ir.shape import (
    BodyPatternIR,
    BooleanIR,
    ScalarXYZ,
    Shape3DIR,
    Translation3DIR,
)

T = TypeVar("T")


class PrimitiveTranslator(Generic[T], ABC):
    """Convert one primitive without knowing Boolean traversal or execution."""

    geometry_type: type[T]
    name: str

    @abstractmethod
    def translate(
        self, geometry: T, position: ScalarXYZ, operation: str, name: str | None
    ) -> BodyCommand:
        """Convert centered world placement to the native command convention.

        Args:
            geometry: The authored primitive dimensions and orientation.
            position: World center in millimeters.
            operation: Native new, join, cut or intersect intent.
            name: Requested new-body name; None defers binding to execution.

        Returns:
            A typed native command, not an executed body.
        """


def repeat_join_placement_chain(
    pattern: BodyPatternIR,
) -> tuple[Shape3DIR, ...] | None:
    """Recognize only an immediate singular repeat of a relative cylinder move."""
    if (
        len(pattern.operation_refs or ()) != 1
        or pattern.feature_source() is not pattern.source
        or pattern.kind != "rectangular"
        or pattern.direction != (1, 0, 0)
        or pattern.direction2 != (0, 1, 0)
        or pattern.alignment != ("start", "start")
        or pattern.reversed != (False, False)
        or pattern.suppress
    ):
        return None
    applied = pattern.source.geometry
    if not isinstance(applied, BooleanIR) or applied.operation != "join":
        return None
    return moved_cylinder_chain(applied.right)


def moved_cylinder_chain(node: Shape3DIR) -> tuple[Shape3DIR, ...] | None:
    """Recognize an unannotated relative move chain ending in a cylinder."""
    if not isinstance(node.geometry, Translation3DIR):
        return None
    chain = []
    for snapshot in node.operations.snapshots():
        if (
            snapshot.name is not None
            or snapshot.feature_name is not None
            or snapshot.operation_name is not None
            or snapshot.material is not None
            or snapshot.appearance is not None
        ):
            return None
        chain.append(snapshot)
        if isinstance(snapshot.geometry, Translation3DIR):
            continue
        if isinstance(snapshot.geometry, CylinderIR):
            return tuple(chain)
        return None
    return None


def moved_primitive_center(
    chain: tuple[Shape3DIR, ...], position: tuple[float, float, float]
) -> tuple[Shape3DIR, ScalarXYZ]:
    """Compose relative offsets without evaluating the primitive parameters."""
    offset: ScalarXYZ = position
    for node in chain[:-1]:
        move = node.geometry
        assert isinstance(move, Translation3DIR)
        x, y, z = offset
        px, py, pz = node.position
        dx, dy, dz = move.displacement()
        offset = (
            add_scalar(add_scalar(x, px), dx),
            add_scalar(add_scalar(y, py), dy),
            add_scalar(add_scalar(z, pz), dz),
        )
    seed = chain[-1]
    x, y, z = offset
    cx, cy, cz = seed.primitive_center_coordinates()
    center = (add_scalar(x, cx), add_scalar(y, cy), add_scalar(z, cz))
    return seed, center
