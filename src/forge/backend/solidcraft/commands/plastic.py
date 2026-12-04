"""Native plastic operations on a single live body."""

from dataclasses import dataclass, replace
from typing import Literal

from forge.backend.solidcraft.commands.command import Command
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class PlasticCommand(Command):
    """Bind the receiver to a native plastic command."""

    kind: Literal["boss", "lip", "rest", "snap_fit"]
    position: XYZ
    dimensions: tuple[tuple[str, float | str], ...]
    vectors: tuple[tuple[str, XYZ], ...] = ()
    body: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "PlasticCommand":
        """Bind exactly one live receiver."""
        if target is None or tool is not None:
            raise ValueError("Expected one plastic feature receiver.")
        return replace(self, body=target)

    def to_dict(self) -> dict[str, object]:
        """Render the native request without absent options."""
        if self.body is None:
            raise ValueError("Missing plastic feature receiver.")
        params: dict[str, object] = {
            "body": self.body,
            "face" if self.kind == "lip" else "position": list(self.position),
        }
        params.update(dict(self.dimensions))
        params.update((name, list(value)) for name, value in self.vectors)
        return {"command": f"plastic.{self.kind}", "params": params}
