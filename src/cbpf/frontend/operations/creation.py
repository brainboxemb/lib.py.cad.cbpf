"""Create and register a solid from its original authored operation."""

from cbpf.frontend.shapes.shape3d import Shape3D, _commit_application
from cbpf.ir.operations.history import OperationIR
from cbpf.ir.shape import ShapeIR


def create_solid(
    operation: OperationIR, *participants: object, name: str | None = None
) -> Shape3D:
    """Retain the prepared producer and consume its exact authored roots."""
    return _commit_application((ShapeIR(operation, name=name),), *participants)
