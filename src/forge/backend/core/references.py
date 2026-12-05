"""Shared selection policy over normalized observations of actual topology."""

import math
from collections.abc import Hashable, Iterable
from dataclasses import dataclass
from typing import Generic, TypeVar

from forge.ir.extrude import ExtrudeIR
from forge.ir.shape import (
    BodyCopyIR,
    BodyMoveIR,
    BodyPatternIR,
    BodyRenameIR,
    BooleanIR,
    EdgeModifierIR,
    Face,
    HoleIR,
    PlasticIR,
    ShellIR,
)
from forge.ir.sketch import SketchIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Faces, Plane
from forge.shared.geometry.faces import CARDINAL_FACES
from forge.shared.geometry.frame import XYZ, Frame, dot
from forge.shared.geometry.plane import standard_frame

FaceHandle = TypeVar("FaceHandle", bound=Hashable)
_TOLERANCE = 1e-7


@dataclass(frozen=True)
class ObservedFace(Generic[FaceHandle]):
    """One opaque adapter-local face identity and its observed planar normal."""

    handle: FaceHandle
    normal: XYZ | None
    point: XYZ | None = None


def select_planar_face(
    reference: Face,
    body: Hashable,
    candidates: Iterable[ObservedFace[FaceHandle]],
) -> ObservedFace[FaceHandle]:
    """Resolve a cardinal TOP datum or an explicit unique-normal face."""
    if reference.selector not in CARDINAL_FACES:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Shell-relative faces require observed native shell lineage.",
            "backend_execution",
        )
    normal: XYZ = {
        Faces.TOP: (0, 0, 1),
        Faces.BOTTOM: (0, 0, -1),
        Faces.LEFT: (-1, 0, 0),
        Faces.RIGHT: (1, 0, 0),
        Faces.FRONT: (0, -1, 0),
        Faces.BACK: (0, 1, 0),
    }[reference.selector]
    if reference.local:
        normal = local_owner_orientation(reference).vector(normal)
    matches: list[ObservedFace[FaceHandle]] = []
    seen: set[FaceHandle] = set()
    for candidate in candidates:
        if candidate.handle is None or candidate.handle in seen:
            raise _invalid("Invalid or repeated observed face identity.")
        seen.add(candidate.handle)
        actual = candidate.normal
        if actual is None:
            continue
        if (
            len(actual) != 3
            or not all(math.isfinite(value) for value in actual)
            or not math.isclose(math.hypot(*actual), 1, abs_tol=_TOLERANCE)
        ):
            raise _invalid("Expected a unit planar normal.")
        if all(abs(a - b) <= _TOLERANCE for a, b in zip(actual, normal, strict=True)):
            matches.append(candidate)
    if reference.local and reference.selector is Faces.TOP and len(matches) > 1:
        heights = []
        for candidate in matches:
            point = candidate.point
            if (
                point is None
                or len(point) != 3
                or not all(math.isfinite(value) for value in point)
            ):
                raise ForgeError(
                    "FACE_PICK_UNAVAILABLE",
                    f"Missing planar support point on {body}.",
                    "backend_execution",
                )
            heights.append(dot(point, normal))
        highest = max(heights)
        matches = [
            candidate
            for candidate, height in zip(matches, heights, strict=True)
            if math.isclose(height, highest, rel_tol=0, abs_tol=_TOLERANCE)
        ]
    if len(matches) != 1:
        raise ForgeError(
            "FACE_NOT_FOUND" if not matches else "AMBIGUOUS_FACE",
            f"{reference.selector.name} on {body}: {len(matches)} planar matches.",
            "backend_execution",
        )
    return matches[0]


def require_unique_entry(
    candidates: Iterable[FaceHandle], *, boundary: bool
) -> FaceHandle:
    """Require one observed face interior, not an ambiguous edge or vertex."""
    identities = set(candidates)
    if boundary or len(identities) > 1:
        raise ForgeError(
            "AMBIGUOUS_HOLE_ENTRY",
            "Hole entry lies on an ambiguous surface boundary; specify direction.",
            "backend_execution",
        )
    if not identities:
        raise ForgeError(
            "HOLE_ENTRY_NOT_FOUND",
            "No actual receiver face was observed at the hole entry.",
            "backend_execution",
        )
    return next(iter(identities))


def local_owner_orientation(reference: Face) -> Frame:
    """Follow preserved authored orientation, never evaluate support height."""
    owner = reference.owner
    while True:
        geometry = owner.geometry
        if isinstance(
            geometry,
            (
                BodyCopyIR,
                BodyMoveIR,
                BodyPatternIR,
                BodyRenameIR,
                EdgeModifierIR,
                HoleIR,
                PlasticIR,
                ShellIR,
            ),
        ):
            owner = geometry.source
        elif (
            isinstance(geometry, BooleanIR)
            and geometry.operation == "join"
            and reference.selector is Faces.TOP
        ):
            owner = geometry.left
        else:
            break
    if (
        isinstance(owner.geometry, ExtrudeIR)
        and isinstance(owner.geometry.source, SketchIR)
        and owner.geometry.source.plane is Plane.XY
        and not owner.geometry.through_all
        and reference.selector in (Faces.TOP, Faces.BOTTOM)
    ):
        # The signed extent affects material placement, not the sketch basis.
        # Only the actual native topology establishes the support point.
        return standard_frame(owner.geometry.source.plane)
    try:
        return owner.orientation_frame()
    except ForgeError as error:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Local face orientation is not qualified for this body history; "
            "use an explicit component-cardinal Face.",
            "backend_execution",
        ) from error


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
