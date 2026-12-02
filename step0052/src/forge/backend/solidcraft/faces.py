"""Resolve an authored face selector from observed native topology."""

import math
from dataclasses import dataclass
from typing import Any

from forge.ir.shape import (
    BodyCopyIR,
    BodyMoveIR,
    BodyPatternIR,
    BodyRenameIR,
    EdgeModifierIR,
    Face,
    HoleIR,
)
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Faces
from forge.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class NativeFace:
    """Session-local selection evidence, never persisted in neutral IR."""

    body: str
    index: int
    point: XYZ
    normal: XYZ
    exact: bool


def select_face(reference: Face, body: str, response: dict[str, Any]) -> NativeFace:
    """Require one native planar match; use its pick point, not its centroid."""
    if response.get("body") != body or not isinstance(response.get("faces"), list):
        raise _invalid("Face query did not identify the requested body.")
    normal: XYZ = {
        Faces.TOP: (0, 0, 1),
        Faces.BOTTOM: (0, 0, -1),
        Faces.LEFT: (-1, 0, 0),
        Faces.RIGHT: (1, 0, 0),
        Faces.FRONT: (0, -1, 0),
        Faces.BACK: (0, 1, 0),
    }[reference.selector]
    if reference.local:
        normal = _local_normal(reference, normal)
    matches: list[tuple[int, XYZ, dict[str, Any]]] = []
    indices: set[int] = set()
    for entry in response["faces"]:
        if not isinstance(entry, dict):
            raise _invalid("Invalid native face record.")
        index = entry.get("index")
        if type(index) is not int or index < 0 or index in indices:
            raise _invalid("Invalid or repeated native face index.")
        indices.add(index)
        if "plane_normal" not in entry:
            raise _invalid("Missing native face normal.")
        if entry["plane_normal"] is None:
            continue
        actual = _xyz(entry["plane_normal"])
        if not math.isclose(math.hypot(*actual), 1, abs_tol=1e-7):
            raise _invalid("Expected a unit planar normal.")
        if all(abs(a - b) <= 1e-7 for a, b in zip(actual, normal, strict=True)):
            matches.append((index, actual, entry))
    if len(matches) != 1:
        raise ForgeError(
            "FACE_NOT_FOUND" if not matches else "AMBIGUOUS_FACE",
            f"{reference.selector.name} on {body}: {len(matches)} planar matches.",
            "backend_execution",
        )
    index, actual, entry = matches[0]
    if entry.get("point") is None:
        raise ForgeError(
            "FACE_PICK_UNAVAILABLE",
            f"Native face {index} on {body} has no pick point.",
            "backend_execution",
        )
    exact = entry.get("exact")
    if type(exact) is not bool:
        raise _invalid("Missing native face history indicator.")
    return NativeFace(body, index, _xyz(entry["point"]), actual, exact)


def _local_normal(reference: Face, normal: XYZ) -> XYZ:
    """Resolve the authored frame, not the geometry of the selected face."""
    owner = reference.owner
    while isinstance(
        owner.geometry,
        (BodyCopyIR, BodyMoveIR, BodyPatternIR, BodyRenameIR, EdgeModifierIR, HoleIR),
    ):
        owner = owner.geometry.source
    try:
        return owner.orientation_frame().vector(normal)
    except ForgeError as error:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Local face orientation is not qualified for this body history; "
            "use an explicit component-cardinal Face.",
            "backend_execution",
        ) from error


def _xyz(value: object) -> XYZ:
    if (
        not isinstance(value, list)
        or len(value) != 3
        or any(type(v) not in (int, float) or not math.isfinite(v) for v in value)
    ):
        raise _invalid("Invalid native XYZ value.")
    return (float(value[0]), float(value[1]), float(value[2]))


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
