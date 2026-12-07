"""Native parameter declaration command."""

from dataclasses import dataclass

from cbpf.backend.solidcraft.commands.command import Command


@dataclass(frozen=True)
class AddParameterCommand(Command):
    """Create one named parameter before features reference it."""

    name: str
    expression: float | str
    unit: str
    expected_value: float

    def to_dict(self) -> dict[str, object]:
        """Return the native declaration request."""
        return {
            "command": "parameters.add",
            "params": {
                "name": self.name,
                "expression": self.expression,
                "unit": self.unit,
            },
        }


@dataclass(frozen=True)
class ChangeParametersCommand(Command):
    """Apply one native batch without rebuilding Python geometry."""

    changes: tuple[tuple[str, str], ...]

    def to_dict(self) -> dict[str, object]:
        """Return the native value-edit request."""
        return {
            "command": "parameters.change",
            "params": {"changes": dict(self.changes)},
        }
