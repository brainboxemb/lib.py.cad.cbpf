"""Receiver-relative point selectors for material scaling."""

from dataclasses import dataclass
from typing import Literal

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor import Anchor


@dataclass(frozen=True)
class ScalePivot:
    """Select a current bounds center or an original Box material corner."""

    kind: Literal["center", "vertex"]
    anchor: Anchor | None = None

    def __post_init__(self) -> None:
        """Require a complete three-axis corner for a vertex selector."""
        if self.kind == "center" and self.anchor is None:
            return
        if (
            self.kind == "vertex"
            and isinstance(self.anchor, Anchor)
            and all(self.anchor.vector)
        ):
            return
        raise ForgeError(
            "INVALID_SCALE",
            "Expected a center or complete Box corner selector.",
            "model_definition",
        )

    @classmethod
    def center(cls) -> "ScalePivot":
        """Select the midpoint of the receiver's current bounds."""
        return cls("center")

    @classmethod
    def vertex(cls, anchor: Anchor) -> "ScalePivot":
        """Select a material corner of the original authored Box."""
        return cls("vertex", anchor)

    def to_dict(self) -> dict[str, object]:
        """Retain the semantic point selection, not observed topology."""
        result: dict[str, object] = {"type": self.kind}
        if self.anchor is not None:
            result["anchor"] = self.anchor.value
        return result
