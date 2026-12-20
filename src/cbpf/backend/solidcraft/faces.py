"""Resolve an authored face selector from observed native topology."""

import math
from dataclasses import dataclass
from typing import Any

from cbpf.backend.core.references import ObservedFace, select_planar_face
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.faces import Faces, shell_selector
from cbpf.shared.geometry.frame import XYZ


@dataclass(frozen=True)
class NativeFace:
    """Session-local selection evidence, never persisted in neutral IR."""

    body: str
    index: int
    point: XYZ
    normal: XYZ
    exact: bool
    name: str | None = None


def select_face(
    reference: Face,
    body: str,
    response: dict[str, Any],
    *,
    exact_name: str | None = None,
) -> NativeFace:
    """Require one native planar match; use its pick point, not its centroid."""
    if response.get("body") != body or not isinstance(response.get("faces"), list):
        raise _invalid("Face query did not identify the requested body.")
    entries: dict[int, dict[str, Any]] = {}
    observations: list[ObservedFace[int]] = []
    for entry in response["faces"]:
        if not isinstance(entry, dict):
            raise _invalid("Invalid native face record.")
        index = entry.get("index")
        if type(index) is not int or index < 0 or index in entries:
            raise _invalid("Invalid or repeated native face index.")
        if "plane_normal" not in entry:
            raise _invalid("Missing native face normal.")
        entries[index] = entry
        value = entry["plane_normal"]
        point = entry.get("point")
        observations.append(
            ObservedFace(
                index,
                None if value is None else _xyz(value),
                None if point is None else _xyz(point),
            )
        )
    relative = shell_selector(reference.selector)
    if relative is not None:
        if exact_name is None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Shell-relative faces require observed native shell lineage.",
                "backend_execution",
            )
        role, cardinal = relative
        if role == "inner":
            cardinal = {
                Faces.TOP: Faces.BOTTOM,
                Faces.BOTTOM: Faces.TOP,
                Faces.FRONT: Faces.BACK,
                Faces.BACK: Faces.FRONT,
                Faces.LEFT: Faces.RIGHT,
                Faces.RIGHT: Faces.LEFT,
            }[cardinal]
        reference = Face(reference.owner, cardinal)
        matches = [
            item
            for item in observations
            if _same_lineage(entries[item.handle].get("name"), exact_name)
        ]
        if len(matches) > 1:
            raise ForgeError(
                "AMBIGUOUS_FACE",
                f"Multiple surviving native faces of shell lineage {exact_name}.",
                "backend_execution",
            )
        observations = [
            item for item in matches if entries[item.handle].get("exact") is True
        ]
    selected = select_planar_face(reference, body, observations)
    index, actual = selected.handle, selected.normal
    assert actual is not None
    entry = entries[index]
    if entry.get("point") is None:
        raise ForgeError(
            "FACE_PICK_UNAVAILABLE",
            f"Native face {index} on {body} has no pick point.",
            "backend_execution",
        )
    exact = entry.get("exact")
    if type(exact) is not bool:
        raise _invalid("Missing native face history indicator.")
    name = entry.get("name")
    if name is not None and (not isinstance(name, str) or not name):
        raise _invalid("Invalid native face name.")
    return NativeFace(body, index, _xyz(entry["point"]), actual, exact, name)


def select_named_planar_face(
    name: str, body: str, response: dict[str, Any]
) -> NativeFace:
    """Require one exact planar face with the observed source name on this body."""
    if response.get("body") != body or not isinstance(response.get("faces"), list):
        raise _invalid("Face query did not identify the requested body.")
    matches = [
        entry
        for entry in response["faces"]
        if isinstance(entry, dict) and entry.get("name") == name
    ]
    if len(matches) != 1:
        raise _invalid("Expected one surviving exact named planar face.")
    entry = matches[0]
    index = entry.get("index")
    if (
        type(index) is not int
        or index < 0
        or entry.get("exact") is not True
        or entry.get("plane_normal") is None
        or entry.get("point") is None
    ):
        raise _invalid("Expected an exact named planar face.")
    normal = _xyz(entry["plane_normal"])
    if not math.isclose(math.hypot(*normal), 1.0, abs_tol=1e-6):
        raise _invalid("Invalid planar face normal.")
    return NativeFace(body, index, _xyz(entry["point"]), normal, True, name)


def shell_descendants(
    reference: Face, body: str, response: dict[str, Any], exact_name: str
) -> tuple[NativeFace, ...]:
    """Expose exact lineage candidates for a subsequent explicit point pick."""
    if response.get("body") != body or not isinstance(response.get("faces"), list):
        raise _invalid("Face query did not identify the requested body.")
    matches = [
        entry
        for entry in response["faces"]
        if isinstance(entry, dict) and _same_lineage(entry.get("name"), exact_name)
    ]
    if not matches:
        raise ForgeError(
            "FACE_NOT_FOUND", "Missing exact shell descendants.", "backend_execution"
        )
    candidates = tuple(
        select_face(
            reference, body, {**response, "faces": [entry]}, exact_name=exact_name
        )
        for entry in matches
    )
    if len({face.index for face in candidates}) != len(candidates) or len(
        {face.name for face in candidates}
    ) != len(candidates):
        raise _invalid("Repeated exact shell descendant identity.")
    return candidates


def _same_lineage(name: object, source: str) -> bool:
    """Recognize an exact original name or a native split discriminator."""
    if not isinstance(name, str):
        return False
    return name == source or (name.startswith(source + "#[") and name.endswith("]"))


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
