"""Native physical material and visual assignments for observed final bodies."""

from collections.abc import Callable, Iterator
from dataclasses import dataclass, fields, is_dataclass
from typing import Any

from forge.backend.solidcraft.commands.command import Command
from forge.ir.component import ComponentIR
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


def presentation_owners(
    value: object, seen: set[int] | None = None
) -> Iterator[ShapeIR | ComponentIR]:
    """Find exact annotated body and component identities throughout a model."""
    if seen is None:
        seen = set()
    if id(value) in seen:
        return
    seen.add(id(value))
    if isinstance(value, (ShapeIR, ComponentIR)) and (
        value.material is not None or value.appearance is not None
    ):
        yield value
    if isinstance(value, tuple):
        for item in value:
            yield from presentation_owners(item, seen)
    elif is_dataclass(value) and not isinstance(value, type):
        for field in fields(value):
            yield from presentation_owners(getattr(value, field.name), seen)


def validate_existing_material(
    call: Callable[[PresentationCommand], dict[str, Any]], material: MaterialIR
) -> None:
    """Reject conflicting document definitions without creating any material."""
    _existing_material(call, material)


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
    existing = _existing_material(call, material)
    if existing is not None:
        return existing
    definition = call(PresentationCommand("material.create", material.to_dict()))
    return _validate_definition(definition, material)


def _existing_material(
    call: Callable[[PresentationCommand], dict[str, Any]], material: MaterialIR
) -> str | None:
    items = call(PresentationCommand("material.list", {})).get("materials")
    if not isinstance(items, list):
        raise _invalid("Missing material list.")
    matching = [
        item
        for item in items
        if isinstance(item, dict)
        and str(item.get("name", "")).casefold() == material.name.casefold()
    ]
    if len(matching) > 1:
        raise _invalid("Ambiguous native material name.")
    if not matching:
        return None
    definition = call(
        PresentationCommand("material.inspect", {"material": matching[0]["name"]})
    )
    return _validate_definition(definition, material)


def _validate_definition(definition: dict[str, Any], material: MaterialIR) -> str:
    look = definition.get("appearance")
    color = str(look.get("color")).upper() if isinstance(look, dict) else None
    name = definition.get("name")
    if (
        definition.get("user") is not True
        or not isinstance(name, str)
        or name.casefold() != material.name.casefold()
        or definition.get("density_g_cm3") != material.density_g_cm3
        or color != material.color
        or definition.get("physical_card") is not None
        or (
            isinstance(look, dict)
            and (
                look.get("opacity") != 1
                or look.get("pbr") is not None
                or look.get("name") != name
            )
        )
    ):
        raise ForgeError("MATERIAL_CONFLICT", material.name, "backend_execution")
    return name


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_NATIVE_RESPONSE", message, "backend_execution")
