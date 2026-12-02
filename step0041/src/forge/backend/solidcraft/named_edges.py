"""Bounded named extrusion picks matched against observed native edges."""

import math
from dataclasses import dataclass
from typing import Any

from forge.backend.solidcraft.translators.extrude import ExtrudeTranslator
from forge.ir.extrude import ExtrudeIR
from forge.ir.scalar import scalar_value
from forge.ir.shape import EdgeModifierIR, ShapeIR
from forge.ir.sketch import ContourIR, LineSegmentIR
from forge.shared.diagnostics import ForgeError
from forge.shared.geometry import Edges, Plane

XYZ = tuple[float, float, float]
_TOL = 1e-6


@dataclass(frozen=True)
class NamedPick:
    """One exact expected straight source edge, with semantic label."""

    name: str
    start: XYZ
    end: XYZ


def plan_named_edges(
    source: ShapeIR, selection: Edges, position: XYZ
) -> tuple[NamedPick, ...]:
    """Plan a bounded unshifted contour extrusion and modifier chain."""
    while isinstance(source.geometry, EdgeModifierIR):
        if source.position != (0, 0, 0):
            raise _unsupported()
        source = source.geometry.source
    geometry = source.geometry
    if (
        not isinstance(geometry, ExtrudeIR)
        or geometry.through_all
        or geometry.profiles is not None
        or source.position != (0, 0, 0)
        or position != (0, 0, 0)
    ):
        raise _unsupported()
    plan = ExtrudeTranslator().translate(geometry)
    if (
        len(plan.sketch.entities) != 1
        or plan.sketch.patterns
        or not isinstance(plan.sketch.plane, Plane)
        or not isinstance(plan.sketch.entities[0], ContourIR)
    ):
        raise _unsupported()
    contour = plan.sketch.entities[0]
    plane = plan.sketch.plane
    lower, upper = geometry.bounds()
    x_offset, y_offset = (scalar_value(v) for v in contour.position)

    def point(index: int, extent: float) -> XYZ:
        x, y = (scalar_value(v) for v in contour.vertices[index].point)
        x, y = x + x_offset, y + y_offset
        if plane is Plane.XY:
            return (x, y, extent)
        if plane is Plane.XZ:
            return (x, extent, -y)
        return (extent, x, y)

    result: list[NamedPick] = []
    for name in selection.names:
        if not isinstance(name, str):
            raise _unsupported()
        if selection.kind == "vertices":
            matches = [
                i for i, vertex in enumerate(contour.vertices) if vertex.name == name
            ]
            if len(matches) != 1 or contour.vertices[matches[0]].radius is not None:
                raise _unsupported()
            index = matches[0]
            result.append(NamedPick(name, point(index, lower), point(index, upper)))
        else:
            matches = [
                i
                for i, segment in enumerate(contour.segments)
                if segment.name == name and isinstance(segment, LineSegmentIR)
            ]
            if len(matches) != 1:
                raise _unsupported()
            index = matches[0]
            following = (index + 1) % len(contour.vertices)
            if any(contour.vertices[i].radius is not None for i in (index, following)):
                raise _unsupported()
            start, end = (upper, lower) if upper == 0 else (lower, upper)
            extents = (
                (start, end)
                if selection.sides == "both"
                else (start if selection.sides == "start" else end,)
            )
            for extent in extents:
                result.append(
                    NamedPick(name, point(index, extent), point(following, extent))
                )
    return tuple(result)


def bind_named_edges(
    picks: tuple[NamedPick, ...],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
) -> tuple[int, ...]:
    """Bind each pick to one exact native straight edge, never guess."""
    exact = {face["name"] for face in faces if face.get("exact") is True}
    result: list[int] = []
    for pick in picks:
        matches = []
        for edge in edges:
            name = edge.get("name")
            if not isinstance(name, str):
                continue
            adjacent = set(name.split("|"))
            if len(adjacent) != 2 or not adjacent <= exact:
                continue
            a, b = edge.get("start"), edge.get("end")
            if not isinstance(a, list) or not isinstance(b, list):
                continue
            if len(a) != 3 or len(b) != 3:
                continue
            direct = (
                math.dist(a, pick.start) < _TOL and math.dist(b, pick.end) < _TOL
            )
            reverse = (
                math.dist(b, pick.start) < _TOL and math.dist(a, pick.end) < _TOL
            )
            if (direct or reverse) and math.isclose(
                edge["length"], math.dist(pick.start, pick.end), abs_tol=_TOL
            ):
                matches.append(edge["index"])
        if len(matches) != 1 or type(matches[0]) is not int or matches[0] in result:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                f"Expected one surviving exact edge for {pick.name!r}.",
                "backend_execution",
            )
        result.append(matches[0])
    return tuple(result)


def _unsupported() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Named selection currently requires an unshifted straight contour extrusion.",
        "backend_translation",
    )
