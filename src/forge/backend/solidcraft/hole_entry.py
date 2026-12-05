"""Validate absolute entry using exact native geometry observations."""

import math
from typing import Any

from forge.backend.core.references import require_unique_entry
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ

_RAY_OFFSET = 1e-3
_POINT_TOLERANCE = 1e-6


def entry_rays(point: XYZ, topology: dict[str, Any]) -> list[dict[str, object]]:
    """Aim rays along observed plane normals; exact native hits decide membership."""
    faces = topology.get("faces")
    if not isinstance(faces, list):
        raise _invalid("Missing native receiver faces.")
    directions: set[XYZ] = set()
    for face in faces:
        if not isinstance(face, dict):
            raise _invalid("Invalid native receiver face.")
        normal = face.get("plane_normal")
        if normal is None:
            continue
        reference = face.get("point")
        if (
            not isinstance(normal, list)
            or len(normal) != 3
            or not isinstance(reference, list)
            or len(reference) != 3
            or any(
                type(value) not in (int, float) or not math.isfinite(value)
                for value in normal + reference
            )
            or not math.isclose(math.hypot(*normal), 1, abs_tol=1e-7)
        ):
            raise _invalid("Invalid observed native plane.")
        distance = math.fsum(
            (value - origin) * axis
            for value, origin, axis in zip(point, reference, normal, strict=True)
        )
        if abs(distance) <= _POINT_TOLERANCE:
            directions.add((normal[0], normal[1], normal[2]))
    if not directions:
        raise ForgeError(
            "HOLE_ENTRY_NOT_FOUND",
            "No observed receiver plane at the hole entry.",
            "backend_execution",
        )
    return [
        {
            "origin": [
                value + _RAY_OFFSET * axis
                for value, axis in zip(point, normal, strict=True)
            ],
            "dir": [-axis for axis in normal],
        }
        for normal in sorted(directions)
    ]


def validate_entry(
    body: str,
    point: XYZ,
    picks: dict[str, Any],
    topology: dict[str, Any],
) -> int:
    """Return the index of the actual unique planar face interior."""
    hits = picks.get("hits")
    if (
        picks.get("frame") != "rays"
        or picks.get("warnings")
        or not isinstance(hits, list)
        or len(hits) != len(entry_rays(point, topology))
        or topology.get("body") != body
        or not isinstance(topology.get("faces"), list)
    ):
        raise _invalid("Incomplete native entry observations.")
    observed: set[int] = set()
    boundary = False
    for hit in hits:
        if hit is None:
            continue
        if not isinstance(hit, dict) or hit.get("body") != body:
            raise _invalid("Unexpected ray hit body.")
        actual = hit.get("point")
        if (
            not isinstance(actual, list)
            or len(actual) != 3
            or any(type(v) not in (int, float) or not math.isfinite(v) for v in actual)
        ):
            raise _invalid("Invalid native entry hit point.")
        if math.dist(actual, point) > _POINT_TOLERANCE:
            continue
        boundary |= hit.get("edge") is not None or hit.get("vertex") is not None
        identity = hit.get("face")
        if type(identity) not in (int, str):
            raise _invalid("Missing actual ray face identity.")
        matches = [
            record
            for record in topology["faces"]
            if isinstance(record, dict)
            and (
                record.get("index") == identity
                if type(identity) is int
                else record.get("name") == identity
            )
        ]
        if len(matches) != 1 or type(matches[0].get("index")) is not int:
            raise _invalid("Ray face cannot be bound to the receiver topology.")
        observed.add(matches[0]["index"])
    selected = require_unique_entry(observed, boundary=boundary)
    face = next(record for record in topology["faces"] if record["index"] == selected)
    if face.get("plane_normal") is None:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Inferred absolute hole direction requires an observed planar face.",
            "backend_execution",
        )
    return selected


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
