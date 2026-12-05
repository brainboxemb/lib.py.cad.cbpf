"""Bind only observed Mitcad topology and normalize planar candidates."""

import math
from typing import Any

from forge.backend.core.references import ObservedFace, select_planar_face
from forge.ir.shape import Face
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry.frame import XYZ


def select_face(
    reference: Face, body: str, rows: list[dict[str, Any]]
) -> tuple[str, XYZ]:
    """Bind the shared selector to one actual native face and plane origin."""
    observations = []
    by_name = {}
    aliases: set[str] = set()
    for row in rows:
        names = row.get("names")
        if (
            not isinstance(names, list)
            or not names
            or not all(isinstance(name, str) and name for name in names)
            or aliases.intersection(names)
        ):
            raise invalid("Missing or repeated native face aliases.")
        aliases.update(names)
        name = min(names, key=lambda value: (len(value), value))
        normal = xyz(row["normal"]) if row.get("surface") == "plane" else None
        observations.append(ObservedFace(name, normal))
        by_name[name] = row
    selected = select_planar_face(reference, body, observations)
    return selected.handle, xyz(by_name[selected.handle]["origin"])


def vertical_edges(rows: list[dict[str, Any]]) -> list[str]:
    """Select four actual vertical straight edges of the qualified Box."""
    selected = []
    for row in rows:
        if row.get("curve") != "line":
            continue
        a, b = xyz(row["start"]), xyz(row["end"])
        if (
            abs(a[0] - b[0]) <= 1e-7
            and abs(a[1] - b[1]) <= 1e-7
            and abs(a[2] - b[2]) > 1e-7
        ):
            name = row.get("name")
            if not isinstance(name, str) or not name:
                raise invalid("Missing native edge identity.")
            selected.append(name)
    if len(selected) != 4 or len(set(selected)) != 4:
        raise invalid("Expected four distinct observed vertical Box edges.")
    return sorted(selected)


def xyz(value: object) -> XYZ:
    """Validate a native coordinate or unit normal before use."""
    if (
        not isinstance(value, list)
        or len(value) != 3
        or any(type(v) not in (float, int) or not math.isfinite(v) for v in value)
    ):
        raise invalid("Invalid native XYZ observation.")
    return (float(value[0]), float(value[1]), float(value[2]))


def invalid(message: str) -> ForgeError:
    """Return a structured native observation failure."""
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
