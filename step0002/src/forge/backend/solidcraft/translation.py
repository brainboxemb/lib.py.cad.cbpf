"""Translate neutral model intent into native SolidCraft commands."""

from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.model import ModelIR


def translate(model: ModelIR) -> list[dict[str, object]]:
    """Return native creation commands without starting a runtime.

    Step0002 supports exactly one box. Geometry semantics and native command
    parameters are owned here, not by the session or execution coordinator.

    Args:
        model: Backend-neutral model intent.

    Returns:
        Native SolidCraft command dictionaries in execution order.

    Raises:
        ForgeError: The model is outside the supported step scope.
    """
    if len(model.objects) != 1 or not isinstance(model.objects[0], BoxIR):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Step0002 supports exactly one BoxIR in SolidCraft.",
            "backend_translation",
        )
    box = model.objects[0]
    return [
        {
            "command": "solid.box",
            "params": {
                "length": box.length,
                "width": box.width,
                "height": box.height,
                "corner": [-box.length / 2, -box.width / 2, 0],
                "operation": "new",
                "body_name": "Box",
            },
        }
    ]
