"""Native physical material and visual assignments for observed final bodies."""

from collections.abc import Callable
from dataclasses import dataclass, fields, is_dataclass
from typing import Any

from forge.backend.solidcraft.commands.command import Command
from forge.ir.presentation import MaterialIR
from forge.ir.shape import ShapeIR
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class PresentationCommand(Command):
    """One native material or appearance request, separate from geometry."""

    operation: str
    params: dict[str, object]

    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool arguments."""
        return {"command": self.operation, "params": self.params}


def has_presentation(value: object, seen: set[int] | None = None) -> bool:
    """Detect authored presentation without changing ordinary model planning."""
    if seen is None:
        seen = set()
    if id(value) in seen:
        return False
    seen.add(id(value))
    if isinstance(value, ShapeIR) and (
        value.material is not None or value.appearance is not None
    ):
        return True
    if isinstance(value, tuple):
        return any(has_presentation(item, seen) for item in value)
    if is_dataclass(value) and not isinstance(value, type):
        return any(has_presentation(getattr(value, f.name), seen) for f in fields(value))
    return False


def apply_presentation(
    call: Callable[[PresentationCommand], dict[str, Any]],
    body: str,
    material: MaterialIR | None,
    appearance: str | None,
) -> None:
    """Assign physical material first and explicit color last to one body."""
    if material is not None:
        native_name = _material_name(call, material)
        assigned = call(
            PresentationCommand(
                "material.assign", {"bodies": [body], "material": native_name}
            )
        )
        if assigned.get("material") != native_name or assigned.get("bodies") != [body]:
            raise _invalid("Unexpected material assignment identity.")
    if appearance is not None:
        painted = call(
            PresentationCommand(
                "appearance.assign", {"bodies": [body], "color": appearance}
            )
        )
        look = painted.get("appearance")
        if (
            painted.get("bodies") != [body]
            or not isinstance(look, dict)
            or str(look.get("color")).upper() != appearance
        ):
            raise _invalid("Unexpected appearance assignment identity or color.")


def _material_name(
    call: Callable[[PresentationCommand], dict[str, Any]], material: MaterialIR
) -> str:
    items = call(PresentationCommand("material.list", {})).get("materials")
    if not isinstance(items, list):
        raise _invalid("Missing material list.")
    matching = [
        item for item in items
        if isinstance(item, dict)
        and str(item.get("name", "")).casefold() == material.name.casefold()
    ]
    if len(matching) > 1:
        raise _invalid("Ambiguous native material name.")
    if matching:
        definition = call(
            PresentationCommand("material.inspect", {"material": matching[0]["name"]})
        )
    else:
        definition = call(PresentationCommand("material.create", material.to_dict()))
    look = definition.get("appearance")
    color = str(look.get("color")).upper() if isinstance(look, dict) else None
    name = definition.get("name")
    if (
        definition.get("user") is not True
        or not isinstance(name, str)
        or name.casefold() != material.name.casefold()
        or definition.get("density_g_cm3") != material.density_g_cm3
        or color != material.color
    ):
        raise ForgeError(
            "MATERIAL_CONFLICT", material.name, "backend_execution"
        )
    return name


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_NATIVE_RESPONSE", message, "backend_execution")
