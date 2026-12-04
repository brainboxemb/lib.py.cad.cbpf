"""Native edge modifier command with late binding of observed edge identities."""

from dataclasses import dataclass, replace
from typing import Literal

from forge.backend.solidcraft.commands.command import Command
from forge.shared.geometry import Edges


@dataclass(frozen=True)
class EdgeModifierCommand(Command):
    """Preserve the selection until the target body exists."""

    size: float | str
    selection: Edges
    body: str | None = None
    references: tuple[int, ...] = ()
    kind: Literal["fillet", "chamfer"] = "fillet"
    distance2: float | str | None = None
    flip: bool = False
    tangent_chain: bool = False
    name: str | None = None

    def bind(self, target: str | None, tool: str | None) -> "EdgeModifierCommand":
        """Bind exactly one live body."""
        if target is None or tool is not None:
            raise ValueError("Expected one target body.")
        return replace(self, body=target)

    def bind_edges(self, references: tuple[int, ...]) -> "EdgeModifierCommand":
        """Bind native edge indices observed immediately before the operation."""
        if not references or len(set(references)) != len(references):
            raise ValueError("Expected nonempty distinct edge indices.")
        return replace(self, references=references)

    def to_dict(self) -> dict[str, object]:
        """Serialize exact native picks or observed body-qualified indices."""
        if self.body is None:
            raise ValueError("Missing target body.")
        picks: list[object]
        if self.selection.kind == "points":
            picks = [list(point) for point in self.selection.points]
        else:
            if not self.references:
                raise ValueError("Missing native edge references.")
            picks = [{"body": self.body, "index": i} for i in self.references]
        params: dict[str, object] = {
            "body": self.body,
            "edges": picks,
            "tangent_chain": self.tangent_chain,
        }
        if self.name is not None:
            params["name"] = self.name
        if self.kind == "fillet":
            params.update(radius=self.size, fit="exact")
        else:
            params["distance"] = self.size
            if self.distance2 is not None:
                params["distance2"] = self.distance2
            if self.flip:
                params["flip"] = True
        return {"command": f"solid.{self.kind}", "params": params}
