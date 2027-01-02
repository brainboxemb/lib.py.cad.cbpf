"""Owner-local edge selectors without native topology identities."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import ClassVar, Literal

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.anchor import Anchor
from cbpf.shared.geometry.axis import Axis
from cbpf.shared.geometry.contour_reference import (
    ProfileAddress,
    ProfileReference,
    SegmentReference,
    VertexReference,
)
from cbpf.shared.geometry.faces import CARDINAL_FACES, Faces
from cbpf.shared.geometry.vector import Vector


@dataclass(frozen=True)
class Edges:
    """Select edges in the owning component's coordinate system."""

    kind: Literal[
        "vertical",
        "horizontal",
        "all",
        "parallel",
        "faces",
        "pair",
        "points",
        "vertices",
        "profile",
        "profile_group",
        "profile_between",
        "between",
        "join_between",
        "at_start",
        "at_end",
        "union",
        "operation",
    ]
    faces: tuple[Faces, ...] = ()
    points: tuple[tuple[float, float, float], ...] = ()
    direction: tuple[float, float, float] | None = None

    names: tuple[
        str | VertexReference | SegmentReference | ProfileReference | ProfileAddress,
        ...,
    ] = ()
    sides: Literal["both", "top", "bottom"] = "both"
    members: tuple[Edges, ...] = ()
    include_repeated: bool = False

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
        cardinal_values = face_values and all(
            face in CARDINAL_FACES for face in self.faces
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
                and cardinal_values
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
                        Anchor(self.faces[0].value.rsplit("_", 1)[-1]).vector,
                        Anchor(self.faces[1].value.rsplit("_", 1)[-1]).vector,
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
        if self.kind in ("vertices", "profile"):
            reference_type = (
                VertexReference if self.kind == "vertices" else SegmentReference
            )
            valid = (
                not self.faces
                and not self.points
                and self.direction is None
                and bool(self.names)
                and isinstance(self.names, tuple)
                and all(
                    (isinstance(name, str) and bool(name.strip()))
                    or isinstance(name, reference_type)
                    for name in self.names
                )
                and (
                    self.sides == "both"
                    or self.kind == "profile"
                    and self.sides in ("top", "bottom")
                )
            )
        elif self.kind in ("profile_group", "profile_between"):
            valid = (
                not self.faces
                and not self.points
                and self.direction is None
                and isinstance(self.names, tuple)
                and bool(self.names)
                and (
                    all(isinstance(item, ProfileAddress) for item in self.names)
                    or all(
                        isinstance(item, (ProfileReference, SegmentReference))
                        for item in self.names
                    )
                )
                and (
                    (
                        self.kind == "profile_group"
                        and self.sides in ("both", "top", "bottom")
                    )
                    or (
                        self.kind == "profile_between"
                        and len(self.names) == 2
                        and self.sides == "both"
                    )
                )
            )
        elif self.kind in ("at_start", "at_end"):
            valid = (
                not self.faces
                and not self.points
                and self.direction is None
                and isinstance(self.names, tuple)
                and len(self.names) == 1
                and isinstance(self.names[0], str)
                and bool(self.names[0].strip())
                and self.sides == "both"
            )
        elif self.kind == "operation":
            valid = (
                not self.points
                and self.direction is None
                and (self.faces == () or cardinal_values)
                and isinstance(self.names, tuple)
                and len(self.names) == 1
                and isinstance(self.names[0], str)
                and 1 <= len(self.names[0]) <= 128
                and self.names[0] == self.names[0].strip()
                and self.sides == "both"
            )
        elif self.kind == "union":
            valid = (
                not self.faces
                and not self.points
                and self.direction is None
                and not self.names
                and self.sides == "both"
                and isinstance(self.members, tuple)
                and len(self.members) >= 2
                and all(
                    isinstance(member, Edges) and member.kind != "union"
                    for member in self.members
                )
            )
        elif self.kind == "join_between":
            valid = (
                isinstance(self.faces, tuple)
                and len(self.faces) == 2
                and all(face in CARDINAL_FACES for face in self.faces)
                and not self.points
                and self.direction is None
                and isinstance(self.names, tuple)
                and len(self.names) == 2
                and all(
                    isinstance(name, str) and bool(name) and name == name.strip()
                    for name in self.names
                )
                and self.names[0] != self.names[1]
                and self.sides == "both"
            )
        elif self.kind == "between":
            valid = (
                not self.faces
                and not self.points
                and self.direction is None
                and isinstance(self.names, tuple)
                and len(self.names) == 2
                and all(isinstance(name, str) and name.strip() for name in self.names)
                and self.names[0] != self.names[1]
                and self.sides == "both"
            )
        elif self.names or self.sides != "both":
            valid = False
        if self.kind != "union" and self.members:
            valid = False
        if type(self.include_repeated) is not bool or (
            self.include_repeated and (self.kind != "operation" or not cardinal_values)
        ):
            valid = False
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
        """Select the shared edge of two perpendicular cardinal faces."""
        if not isinstance(anchor, Anchor) or sum(abs(v) for v in anchor.vector) != 2:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected two orthogonal cardinal directions.",
                "model_definition",
            )
        faces = tuple(
            face
            for face in CARDINAL_FACES
            if sum(a * b for a, b in zip(Anchor(face.value).vector, anchor.vector)) == 1
        )
        return cls("pair", faces=faces)

    @classmethod
    def from_vertices(cls, *names: str | VertexReference) -> Edges:
        """Select edges generated by named vertices of the original profile."""
        return cls("vertices", names=names)

    @classmethod
    def from_profile(
        cls,
        *names: str | SegmentReference | ProfileReference,
        sides: Literal["both", "top", "bottom"] = "both",
    ) -> Edges:
        """Select named profile edges at one or both ends of an extrusion."""
        if any(isinstance(name, ProfileReference) for name in names):
            return cls("profile_group", names=names, sides=sides)
        return cls("profile", names=names, sides=sides)

    @classmethod
    def between(
        cls,
        first: str | Faces | ProfileReference | SegmentReference,
        second: str | Faces | ProfileReference | SegmentReference,
        *,
        faces: tuple[Faces, Faces] | None = None,
    ) -> Edges:
        """Select a shared edge of named segments or selected faces.

        With faces, supply the names of two joined bodies and their
        original face directions in component coordinates.
        """
        if faces is not None:
            if isinstance(first, str) and isinstance(second, str):
                return cls("join_between", faces=faces, names=(first, second))
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected two named join operands with cardinal faces.",
                "model_definition",
            )
        if isinstance(first, (ProfileReference, SegmentReference)) and isinstance(
            second, (ProfileReference, SegmentReference)
        ):
            return cls("profile_between", names=(first, second))
        if isinstance(first, Faces) and isinstance(second, Faces):
            return cls("pair", faces=(first, second))
        if isinstance(first, str) and isinstance(second, str):
            return cls("between", names=(first, second))
        raise ForgeError(
            "INVALID_EDGE_SELECTION",
            "Expected two names or two Faces selectors.",
            "model_definition",
        )

    @classmethod
    def at_start(cls, segment: str) -> Edges:
        """Select the extrusion edge at the start of the named segment."""
        return cls("at_start", names=(segment,))

    @classmethod
    def at_end(cls, segment: str) -> Edges:
        """Select the extrusion edge at the end of the named segment."""
        return cls("at_end", names=(segment,))

    @classmethod
    def from_operation(
        cls,
        name: str,
        *,
        faces: tuple[Faces, ...] = (),
        include_repeated: bool = False,
    ) -> Edges:
        """Select named operation boundaries, optionally including applied mirrors."""
        return cls(
            "operation", names=(name,), faces=faces, include_repeated=include_repeated
        )

    def __add__(self, other: Edges) -> Edges:
        """Combine selectors without changing either operand."""
        if not isinstance(other, Edges):
            return NotImplemented
        return Edges("union", members=self.constituents() + other.constituents())

    def constituents(self) -> tuple[Edges, ...]:
        """Return the individual selectors in their original order."""
        return self.members if self.kind == "union" else (self,)

    def to_dict(self) -> dict[str, object]:
        """Return the edge selection as a dictionary for inspection."""
        result: dict[str, object] = {
            "kind": self.kind,
            "faces": [face.value for face in self.faces],
            "points": [list(point) for point in self.points],
        }
        if self.include_repeated:
            result["include_repeated"] = True
        if self.members:
            result["members"] = [member.to_dict() for member in self.members]
        if self.direction is not None:
            result["direction"] = list(self.direction)
        if self.names:
            result["names"] = [
                name
                if isinstance(name, str)
                else name.to_dict()
                if isinstance(name, ProfileAddress)
                else {"profile": "unresolved"}
                if isinstance(name, ProfileReference)
                else name.name
                for name in self.names
            ]
            if self.kind in ("profile", "profile_group"):
                result["sides"] = self.sides
        return result


Edges.VERTICAL = Edges("vertical")
Edges.HORIZONTAL = Edges("horizontal")
Edges.ALL = Edges("all")
