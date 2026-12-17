"""Create and register a solid from its original authored operation."""

from cbpf.frontend.authoring import register
from cbpf.frontend.bodies.shape import Shape
from cbpf.ir.operations.history import OperationIR
from cbpf.ir.shape import ShapeIR


def create_solid(
    operation: OperationIR, *participants: object, name: str | None = None
) -> Shape:
    """Retain the prepared producer and consume its exact authored roots."""
    result = Shape(ShapeIR(operation, name=name))
    register(result, *participants)
    return result
