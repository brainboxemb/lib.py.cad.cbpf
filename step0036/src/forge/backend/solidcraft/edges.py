"""Resolve semantic edge selections against observed native topology."""

import math
from typing import Any

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Edges, Faces


_NORMALS = {
    Faces.TOP: (0, 0, 1),
    Faces.BOTTOM: (0, 0, -1),
    Faces.LEFT: (-1, 0, 0),
    Faces.RIGHT: (1, 0, 0),
    Faces.FRONT: (0, -1, 0),
    Faces.BACK: (0, 1, 0),
}


def select_edges(
    selection: Edges, edges: list[dict[str, Any]], faces: list[dict[str, Any]]
) -> tuple[int, ...]:
    """Resolve unambiguous planar adjacency; exclude vertical surface seams."""
    by_name = {face.get("name"): face for face in faces}
    if not faces or len(by_name) != len(faces) or None in by_name:
        raise _invalid("Missing or repeated native face names.")
    chosen: set[str] = set()
    if selection.kind == "faces":
        for face in selection.faces:
            matches = [
                record for record in faces
                if _matches_normal(record.get("plane_normal"), _NORMALS[face])
            ]
            if len(matches) != 1 or matches[0].get("exact") is not True:
                raise _invalid(f"Expected one exact {face.value} face.")
            chosen.add(matches[0]["name"])
    elif selection.kind != "vertical":
        raise _invalid("Expected a semantic edge selector.")

    result: list[int] = []
    observed: set[int] = set()
    for edge in edges:
        index = edge.get("index")
        name = edge.get("name")
        if type(index) is not int or index < 0 or index in observed:
            raise _invalid("Invalid native edge index.")
        observed.add(index)
        if not isinstance(name, str):
            raise _invalid("Missing native edge adjacency.")
        adjacent = set(name.split("|"))
        if not adjacent <= set(by_name):
            raise _invalid("Unresolved native edge adjacency.")
        if selection.kind == "faces":
            if adjacent & chosen and len(adjacent) == 2:
                result.append(index)
        elif len(adjacent) == 2 and all(
            by_name[n].get("plane_normal") is not None
            and by_name[n].get("exact") is True
            for n in adjacent
        ) and _straight_vertical(edge):
            result.append(index)
    if not result:
        raise _invalid("No matching edges on the target body.")
    return tuple(result)


def _matches_normal(normal: object, expected: tuple[int, int, int]) -> bool:
    return (
        isinstance(normal, list)
        and len(normal) == 3
        and all(isinstance(v, (int, float)) for v in normal)
        and math.dist(normal, expected) < 1e-7
    )


def _straight_vertical(edge: dict[str, Any]) -> bool:
    start, end = edge.get("start"), edge.get("end")
    if not all(
        isinstance(point, list)
        and len(point) == 3
        and all(type(v) in (int, float) and math.isfinite(v) for v in point)
        for point in (start, end)
    ):
        return False
    if start is None or end is None:
        return False
    dz = abs(end[2] - start[2])
    return (
        dz > 1e-7
        and math.dist(start[:2], end[:2]) < 1e-7
        and math.isclose(edge["length"], dz, rel_tol=1e-7, abs_tol=1e-7)
    )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_EDGE_SELECTION", message, "backend_execution")
