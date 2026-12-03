"""Resolve semantic edge selections against observed native topology."""

import math
from typing import Any

from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Edges, Faces

_TOL = 1e-7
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
    """Bind the owner-local selector to actual native edge indices."""
    if selection.kind == "union":
        return tuple(
            dict.fromkeys(
                index
                for member in selection.members
                for index in select_edges(member, edges, faces)
            )
        )
    by_name: dict[str, dict[str, Any]] = {}
    for face in faces:
        name = face.get("name")
        if not isinstance(name, str) or name in by_name:
            raise _invalid("Missing or repeated native face names.")
        by_name[name] = face
    if not by_name:
        raise _invalid("Missing or repeated native face names.")
    chosen: set[str] = set()
    if selection.kind in ("faces", "pair"):
        for cardinal_face in selection.faces:
            matches = [
                record
                for record in faces
                if _matches_normal(record.get("plane_normal"), _NORMALS[cardinal_face])
            ]
            if len(matches) != 1 or matches[0].get("exact") is not True:
                raise _invalid(f"Expected one exact {cardinal_face.value} face.")
            chosen.add(matches[0]["name"])
    elif selection.kind not in ("vertical", "horizontal", "all", "parallel"):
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
        adjacent = adjacent_faces(name, set(by_name))
        if adjacent is None:
            raise _invalid(
                f"Unresolved native edge adjacency: {name!r}; "
                f"observed faces: {sorted(by_name)!r}."
            )
        if len(adjacent) == 1:
            # SolidCraft seam representation, qualified on cylinders.
            continue
        if len(adjacent) != 2:
            raise _invalid("Unsupported native edge adjacency.")
        if selection.kind == "all":
            match = True
        elif selection.kind == "faces":
            match = bool(adjacent & chosen)
        elif selection.kind == "pair":
            match = adjacent == chosen
        elif selection.kind == "horizontal":
            match = _horizontal(edge, [by_name[n] for n in adjacent])
        else:
            direction = (
                (0.0, 0.0, 1.0) if selection.kind == "vertical" else selection.direction
            )
            assert direction is not None
            delta = _straight_direction(edge)
            match = delta is not None and math.isclose(
                abs(sum(a * b for a, b in zip(delta, direction))), 1.0, abs_tol=_TOL
            )
        if match:
            result.append(index)
    if not result:
        raise _invalid("No matching edges on the target body.")
    if selection.kind == "pair" and len(result) != 1:
        raise _invalid("Expected one shared edge of the two cardinal faces.")
    return tuple(result)


def adjacent_faces(name: str, names: set[str]) -> frozenset[str] | None:
    """Resolve native adjacency against complete observed face names.

    History names can contain separators and numeric suffixes. A repeated
    edge may append ~N to its pair; consider both exact and numbered
    interpretations and accept only one distinct observed adjacency.
    """
    matches: set[frozenset[str]] = set()
    if name in names:
        matches.add(frozenset((name,)))
    candidates = [name]
    base, separator, number = name.rpartition("~")
    if (
        separator
        and number.isascii()
        and number.isdecimal()
        and not number.startswith("0")
    ):
        candidates.append(base)
    for candidate in candidates:
        for i, char in enumerate(candidate):
            if char == "|" and candidate[:i] in names and candidate[i + 1 :] in names:
                matches.add(frozenset((candidate[:i], candidate[i + 1 :])))
    if len(matches) != 1:
        return None
    return next(iter(matches))


def _matches_normal(normal: object, expected: tuple[int, int, int]) -> bool:
    return (
        isinstance(normal, list)
        and len(normal) == 3
        and all(isinstance(v, (int, float)) for v in normal)
        and math.dist(normal, expected) < _TOL
    )


def _straight_direction(edge: dict[str, Any]) -> tuple[float, float, float] | None:
    start, end = edge.get("start"), edge.get("end")
    if not all(
        isinstance(point, list)
        and len(point) == 3
        and all(type(v) in (int, float) and math.isfinite(v) for v in point)
        for point in (start, end)
    ):
        return None
    if start is None or end is None:
        return None
    x, y, z = (b - a for a, b in zip(start, end))
    chord = math.hypot(x, y, z)
    length = edge.get("length")
    if (
        chord <= _TOL
        or not isinstance(length, (int, float))
        or not math.isclose(length, chord, rel_tol=_TOL, abs_tol=_TOL)
    ):
        return None
    return (x / chord, y / chord, z / chord)


def _horizontal(edge: dict[str, Any], faces: list[dict[str, Any]]) -> bool:
    # A boundary of an exact horizontal plane lies in that plane, even
    # when it is an arc or circle and the reported length is approximate.
    if any(
        f.get("exact") is True
        and any(
            _matches_normal(f.get("plane_normal"), n) for n in ((0, 0, 1), (0, 0, -1))
        )
        for f in faces
    ):
        return True
    delta = _straight_direction(edge)
    if delta is not None:
        return abs(delta[2]) < _TOL
    start, end = edge.get("start"), edge.get("end")
    if (
        isinstance(start, list)
        and isinstance(end, list)
        and len(start) == len(end) == 3
    ):
        if abs(start[2] - end[2]) > _TOL:
            return False
    # Endpoints alone cannot establish planarity of an arbitrary curve.
    raise _invalid(
        "Cannot prove horizontal membership for an unclassified curved edge."
    )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_EDGE_SELECTION", message, "backend_execution")
