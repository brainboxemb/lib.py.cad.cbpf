"""Owner-local edge selectors without native topology identities."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import ClassVar, Literal

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.anchor import Anchor
from forge.shared.geometry.axis import Axis
from forge.shared.geometry.faces import Faces
from forge.shared.geometry.vector import Vector


@dataclass(frozen=True)
class Edges:
    """Semantic edge selection in the owning component's coordinates."""

    kind: Literal[
        "vertical", "horizontal", "all", "parallel", "faces", "pair", "points"
    ]
    faces: tuple[Faces, ...] = ()
    points: tuple[tuple[float, float, float], ...] = ()
    direction: tuple[float, float, float] | None = None

    VERTICAL: ClassVar[Edges]
    HORIZONTAL: ClassVar[Edges]
    ALL: ClassVar[Edges]

    def __post_init__(self) -> None:
        """Validate one immutable selection without native geometry."""
        face_values = (
            isinstance(self.faces, tuple)
            and bool(self.faces)
            and all(isinstance(face, Faces) for face in self.faces)
            and len(set(self.faces)) == len(self.faces)
        )
        valid = (
            (
                self.kind in ("vertical", "horizontal", "all")
                and not self.faces
                and not self.points
                and self.direction is None
            )
            or (
                self.kind == "parallel"
                and not self.faces
                and not self.points
                and isinstance(self.direction, tuple)
                and len(self.direction) == 3
                and all(
                    type(v) in (float, int) and math.isfinite(v) for v in self.direction
                )
                and math.isclose(math.hypot(*self.direction), 1.0, abs_tol=1e-12)
            )
            or (
                self.kind == "faces"
                and face_values
                and not self.points
                and self.direction is None
            )
            or (
                self.kind == "pair"
                and face_values
                and len(self.faces) == 2
                and sum(
                    a * b
                    for a, b in zip(
                        Anchor(self.faces[0].value).vector,
                        Anchor(self.faces[1].value).vector,
                    )
                )
                == 0
                and not self.points
                and self.direction is None
            )
            or (
                self.kind == "points"
                and not self.faces
                and self.direction is None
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
                "INVALID_EDGE_SELECTION",
                "Expected one valid edge selection.",
                "model_definition",
            )

    @classmethod
    def from_faces(cls, *faces: Faces) -> Edges:
        """Select all boundary edges of unique planar faces."""
        return cls("faces", faces=faces)

    @classmethod
    def parallel(cls, direction: Axis | Vector) -> Edges:
        """Select straight edges parallel or antiparallel to a direction."""
        if not isinstance(direction, (Axis, Vector)):
            raise ForgeError(
                "INVALID_EDGE_SELECTION", "Expected Axis or Vector.", "model_definition"
            )
        return cls("parallel", direction=direction.unit_vector())

    @classmethod
    def from_anchor(cls, anchor: Anchor) -> Edges:
        """Normalize an orthogonal two-direction edge selector."""
        if not isinstance(anchor, Anchor) or sum(abs(v) for v in anchor.vector) != 2:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected two orthogonal cardinal directions.",
                "model_definition",
            )
        faces = tuple(
            face
            for face in Faces
            if sum(a * b for a, b in zip(Anchor(face.value).vector, anchor.vector)) == 1
        )
        return cls("pair", faces=faces)

    def to_dict(self) -> dict[str, object]:
        """Retain the semantic selection for inspection."""
        result: dict[str, object] = {
            "kind": self.kind,
            "faces": [face.value for face in self.faces],
            "points": [list(point) for point in self.points],
        }
        if self.direction is not None:
            result["direction"] = list(self.direction)
        return result


Edges.VERTICAL = Edges("vertical")
Edges.HORIZONTAL = Edges("horizontal")
Edges.ALL = Edges("all")
