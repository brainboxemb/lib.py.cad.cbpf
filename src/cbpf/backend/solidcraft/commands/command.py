"""Common contract for native SolidCraft command objects."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import is_dataclass, replace
from typing import ClassVar, Literal

from cbpf.ir.operations.history import MaterialUse

ResultRole = Literal[
    "single",
    "terminal_text",
    "terminal_pattern",
    "terminal_joint",
    "terminal_split",
    "variable",
    "none",
]
TargetDemand = Literal["single", "complete_set", "fixed"]


class Command(ABC):
    """A native CAD operation, independent of transport and execution state."""

    material_use: ClassVar[MaterialUse] = MaterialUse.OTHER
    preserves_target_result: ClassVar[bool] = False

    @property
    def result_role(self) -> ResultRole:
        """Describe the planned result, independently of observed cardinality."""
        return "single"

    @property
    def target_demand(self) -> TargetDemand:
        """Return the material input demand of this command."""
        return "single"

    @abstractmethod
    def to_dict(self) -> dict[str, object]:
        """Return the native execute-tool arguments."""

    def bind(self, target: str | None, tool: str | None) -> Command:
        """Bind observed body identities, if supported by this command."""
        if target is not None or tool is not None:
            raise ValueError("This command does not accept body dependencies.")
        return self


class BodyCommand(Command):
    """A dataclass command with a body_name input supplied by its subclass."""

    body_name: str | None

    def bind(self, target: str | None, tool: str | None) -> BodyCommand:
        """Bind the observed target while preserving this command's fields."""
        if tool is not None:
            raise ValueError("A single-body command cannot consume a tool.")
        if target is None:
            return self
        assert is_dataclass(self)
        return replace(self, body_name=target)


class PrimitiveCommand(BodyCommand):
    """Common creation and Boolean target semantics for analytic primitives."""

    primitive_name: ClassVar[str]
    operation: str

    @property
    def result_role(self) -> ResultRole:
        """An applied primitive can change material cardinality."""
        return "single" if self.operation == "new" else "variable"

    def to_dict(self) -> dict[str, object]:
        """Serialize geometry and the exact creation or Boolean target."""
        if not self.body_name:
            raise ValueError(f"Native {self.primitive_name} target has not been bound.")
        params = self.geometry_parameters()
        params["operation"] = self.operation
        if self.operation == "new":
            params.update(self.creation_parameters())
        elif self.operation in {"join", "cut", "intersect"}:
            params["targets"] = [self.body_name]
        else:
            raise ValueError(
                f"Unsupported {self.primitive_name} operation: {self.operation}"
            )
        return {"command": f"solid.{self.primitive_name}", "params": params}

    @abstractmethod
    def geometry_parameters(self) -> dict[str, object]:
        """Return the primitive-specific geometric input fields."""

    def creation_parameters(self) -> dict[str, object]:
        """Return fields used only when creating a body."""
        return {"body_name": self.body_name}
