"""Explicit model root."""

from forge.diagnostics import ForgeError
from forge.frontend.shapes.shape import Shape
from forge.ir import ModelIR


class Model:
    """An explicit collection of geometry objects; optional for a single Shape."""

    def __init__(self, *objects: Shape) -> None:
        """Create a model containing at least one geometry object.

        Args:
            *objects: Geometry objects in declaration order.

        Raises:
            ForgeError: The model has no shapes or contains an invalid object.
        """
        if not objects or any(not isinstance(obj, Shape) for obj in objects):
            raise ForgeError(
                "MODEL_INVALID_TYPE",
                "Model requires at least one Shape object.",
                "model_definition",
            )
        self._objects = objects

    def to_ir(self) -> ModelIR:
        """Convert each geometry object through its own IR contract."""
        return ModelIR(tuple(obj.to_ir() for obj in self._objects))
