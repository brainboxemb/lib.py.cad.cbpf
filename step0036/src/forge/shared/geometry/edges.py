"""Owner-local edge selectors without native topology identities."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import ClassVar, Literal

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.faces import Faces


@dataclass(frozen=True)
class Edges:
    """Select straight Z edges, planar face boundaries or fixed XYZ picks."""

    kind: Literal["vertical", "faces", "points"]
    faces: tuple[Faces, ...] = ()
    points: tuple[tuple[float, float, float], ...] = ()
    VERTICAL: ClassVar[Edges]

    def __post_init__(self) -> None:
        """Validate one unambiguous immutable selection."""
        valid = (
            (self.kind == "vertical" and not self.faces and not self.points)
            or (
                self.kind == "faces"
                and isinstance(self.faces, tuple)
                and bool(self.faces)
                and all(isinstance(face, Faces) for face in self.faces)
                and len(set(self.faces)) == len(self.faces)
                and not self.points
            )
            or (
                self.kind == "points"
                and not self.faces
                and isinstance(self.points, tuple)
                and bool(self.points)
                and all(
                    isinstance(point, tuple)
                    and len(point) == 3
                    and all(type(v) in (float, int) and math.isfinite(v) for v in point)
                    for point in self.points
                )
                and len(set(self.points)) == len(self.points)
            )
        )
        if not valid:
            raise ForgeError(
                "INVALID_EDGE_SELECTION", "Expected one valid edge selection.", "model_definition"
            )

    @classmethod
    def from_faces(cls, *faces: Faces) -> Edges:
        """Select all boundary edges of unique planar faces."""
        return cls("faces", faces=faces)

    def to_dict(self) -> dict[str, object]:
        """Retain the semantic selection for inspection."""
        return {
            "kind": self.kind,
            "faces": [face.value for face in self.faces],
            "points": [list(point) for point in self.points],
        }


Edges.VERTICAL = Edges("vertical")
