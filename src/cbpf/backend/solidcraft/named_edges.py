"""Bind authored contour provenance to observed native topology."""

from __future__ import annotations

import math
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Any

from cbpf.backend.solidcraft.edges import adjacent_faces
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import MaterialUse, Relation, lineage_of
from cbpf.ir.primitives2d.path import LineSegmentIR
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.scalar import ScalarIR, scalar_value
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sketch import PathIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane
from cbpf.shared.geometry.frame import XYZ, Frame, add, cross, dot, sub
from cbpf.shared.geometry.rotation import Matrix4

if TYPE_CHECKING:
    from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan

_TOL = 1e-6


@dataclass(frozen=True)
class NamedPick(ABC):
    """One named source element with an operation-specific boundary mapping."""

    name: str
    kind: str
    curve: str
    previous: str

    @abstractmethod
    def observe(self, frame: Frame, curve: dict[str, Any], local: Any) -> ObservedPick:
        """Map the resolved sketch element to its expected native boundary."""
        ...


@dataclass(frozen=True)
class ObservedPick:
    """One native history boundary, supported by its initial edge geometry."""

    name: str
    start: XYZ
    end: XYZ
    center: XYZ | None = None
    radius: float | None = None
    edge_name: str | None = None
    adjacency: frozenset[str] = frozenset()
    normal: XYZ | None = None


@dataclass(frozen=True)
class LinearVertexPick(NamedPick):
    """The straight boundary swept by a vertex along a linear extent."""

    lower: float
    upper: float

    def observe(self, frame: Frame, curve: dict[str, Any], local: Any) -> ObservedPick:
        """Sweep the vertex along the two linear bounds."""
        return ObservedPick(
            self.name, _at(frame, local, self.lower), _at(frame, local, self.upper)
        )


@dataclass(frozen=True)
class CircularVertexPick(NamedPick):
    """The complete ring swept by a vertex around a revolution axis."""

    axis_origin: XYZ
    axis_direction: XYZ

    def observe(self, frame: Frame, curve: dict[str, Any], local: Any) -> ObservedPick:
        """Resolve the complete ring and reject an axis-degenerate vertex."""
        point = _at(frame, local, 0)
        axis = self.axis_direction
        delta = sub(point, self.axis_origin)
        station = dot(delta, axis)
        center = add(self.axis_origin, _scaled(axis, station))
        radius = math.dist(center, point)
        if radius <= _TOL:
            raise _invalid(f"Axis vertex {self.name!r} has no circular edge.")
        return ObservedPick(self.name, point, point, center, radius, normal=axis)


@dataclass(frozen=True)
class ProfilePick(NamedPick):
    """A straight or circular profile segment at one specific extent."""

    extent: float

    def observe(self, frame: Frame, curve: dict[str, Any], local: Any) -> ObservedPick:
        """Map the original segment at its selected extent."""
        center = None
        radius = None
        if curve["type"] == "arc":
            center = _at(frame, curve["center_at"], self.extent)
            radius = float(curve["radius"])
        return ObservedPick(
            self.name,
            _at(frame, curve["start_at"], self.extent),
            _at(frame, curve["end_at"], self.extent),
            center,
            radius,
        )


class ContourBoundary(ABC):
    """Translate semantic contour selections without classifying the receiver."""

    @property
    @abstractmethod
    def supports_profile_faces(self) -> bool:
        """Whether the pair of cap boundaries identifies a profile face."""
        ...

    @abstractmethod
    def vertex(self, name: str, curve: str, previous: str) -> NamedPick:
        """Map one exact shared vertex."""
        ...

    @abstractmethod
    def profile(self, name: str, sides: str) -> tuple[NamedPick, ...]:
        """Map one exact profile segment to the requested sides."""
        ...


@dataclass(frozen=True)
class LinearBoundary(ContourBoundary):
    """Contour mapping along a linear extent."""

    lower: float
    upper: float

    @property
    def supports_profile_faces(self) -> bool:
        """A linear extrusion has two profile cap boundaries."""
        return True

    def vertex(self, name: str, curve: str, previous: str) -> NamedPick:
        """Construct the expected linear vertex boundary."""
        return LinearVertexPick(name, "vertex", curve, previous, self.lower, self.upper)

    def profile(self, name: str, sides: str) -> tuple[NamedPick, ...]:
        """Construct the selected original profile cap boundaries."""
        extents: tuple[float, ...] = (self.lower, self.upper)
        if sides != "both":
            extents = (self.upper if sides == "top" else self.lower,)
        return tuple(ProfilePick(name, "profile", name, "", e) for e in extents)


@dataclass(frozen=True)
class CircularBoundary(ContourBoundary):
    """Contour mapping around a full revolution axis."""

    axis_origin: XYZ
    axis_direction: XYZ

    @property
    def supports_profile_faces(self) -> bool:
        """A full revolution has no extrusion caps."""
        return False

    def vertex(self, name: str, curve: str, previous: str) -> NamedPick:
        """Construct the expected complete circular boundary."""
        return CircularVertexPick(
            name, "vertex", curve, previous, self.axis_origin, self.axis_direction
        )

    def profile(self, name: str, sides: str) -> tuple[NamedPick, ...]:
        """Reject extrusion-cap selection on a full revolution."""
        raise _unsupported()


def plan_named_member(
    source: Shape3DIR,
    selection: Edges,
    position: XYZ,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
) -> tuple[tuple[NamedPick, ...], tuple[str, ...]]:
    """Resolve named members and classify operation/profile face operands."""
    if selection.kind == "between":
        operation_names = source.operation_names()
        operations = tuple(
            name
            for name in selection.names
            if isinstance(name, str) and name in operation_names
        )
        if operations:
            contour, boundary = _material_contour(source, position, translate)
            if not boundary.supports_profile_faces:
                raise _unsupported()
            profiles = contour.segment_names()
            if any(name in profiles for name in operations):
                raise ForgeError(
                    "INVALID_EDGE_SELECTION",
                    "Operation and profile face names collide.",
                    "backend_translation",
                )
            picks: list[NamedPick] = []
            for name in selection.names:
                if not isinstance(name, str):
                    raise _unsupported()
                if name in operations:
                    continue
                if name not in profiles:
                    raise ForgeError(
                        "INVALID_EDGE_SELECTION",
                        "Expected an exact profile face or receiver operation.",
                        "backend_translation",
                    )
                picks.extend(boundary.profile(name, selection.sides))
            return tuple(picks), operations
    if selection.kind in ("vertices", "profile", "between", "at_start", "at_end"):
        return plan_named_edges(source, selection, position, translate), ()
    return (), ()


def plan_named_edges(
    source: Shape3DIR,
    selection: Edges,
    position: XYZ,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
) -> tuple[NamedPick, ...]:
    """Resolve named elements once and delegate their physical boundaries."""
    contour, boundary = _material_contour(source, position, translate)
    result: list[NamedPick] = []
    names = selection.names
    if selection.kind == "between":
        first, second = names
        if not isinstance(first, str) or not isinstance(second, str):
            raise _unsupported()
        index = contour.shared_vertex_index(first, second)
        if index is None:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected two distinct segments sharing one authored vertex.",
                "backend_translation",
            )
        vertex = contour.vertices[index]
        if vertex.name is None:
            raise _unsupported()
        names = (vertex.name,)
    elif selection.kind in ("at_start", "at_end"):
        (segment,) = names
        matches = [i for i, item in enumerate(contour.segments) if item.name == segment]
        if len(matches) != 1:
            raise ForgeError(
                "INVALID_EDGE_SELECTION",
                "Expected one exact authored segment name.",
                "backend_translation",
            )
        index = (matches[0] + (selection.kind == "at_end")) % len(contour.vertices)
        vertex_name = contour.vertices[index].name
        if vertex_name is None:
            raise _unsupported()
        names = (vertex_name,)
    for name in names:
        if not isinstance(name, str):
            raise _unsupported()
        if selection.kind in ("vertices", "between", "at_start", "at_end"):
            matches = [
                i for i, vertex in enumerate(contour.vertices) if vertex.name == name
            ]
            if len(matches) != 1 or contour.vertices[matches[0]].radius is not None:
                raise _unsupported()
            index = matches[0]
            result.append(
                boundary.vertex(
                    name,
                    contour.segments[index].name,
                    contour.segments[index - 1].name,
                )
            )
        else:
            if name not in contour.segment_names():
                raise _unsupported()
            result.extend(boundary.profile(name, selection.sides))
    return tuple(result)


def plan_sheet_profile(
    sketch: SketchIR, thickness: float, selection: Edges
) -> tuple[NamedPick, ...]:
    """Plan a single original skin of straight named blank segments."""
    if selection.kind != "profile":
        return ()
    contour = sketch.entity_geometry(0) if len(sketch.entities) == 1 else None
    if (
        not isinstance(contour, PathIR)
        or not contour.closed
        or selection.sides not in ("top", "bottom")
    ):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Named sheet selection requires an exact straight base segment and one skin.",
            "backend_translation",
        )
    result = []
    for name in selection.names:
        if not isinstance(name, str):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Named sheet selection requires an exact straight base segment and one skin.",
                "backend_translation",
            )
        matches = [segment for segment in contour.segments if segment.name == name]
        if len(matches) != 1 or not isinstance(matches[0], LineSegmentIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Named sheet selection requires an exact straight base segment and one skin.",
                "backend_translation",
            )
        result.append(
            ProfilePick(
                name, "profile", name, "", thickness if selection.sides == "top" else 0
            )
        )
    return tuple(dict.fromkeys(result))


def observe_named_edges(
    picks: tuple[NamedPick, ...],
    bindings: dict[str, str],
    sketch: dict[str, Any],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
) -> dict[NamedPick, ObservedPick]:
    """Observe actual sketch curve IDs, endpoints and exact native face pairs."""
    plane = sketch["plane"]
    x, y = _xyz(plane["x_dir"]), _xyz(plane["y_dir"])
    frame = Frame(_xyz(plane["origin"]), x, y, cross(x, y))
    curves = {curve["id"]: curve for curve in sketch["curves"]}
    result: dict[NamedPick, ObservedPick] = {}
    for pick in picks:
        curve = curves.get(bindings.get(pick.curve))
        if (
            not curve
            or curve.get("construction")
            or curve["type"] not in ("line", "arc")
        ):
            raise _invalid(f"Missing native profile curve {pick.curve!r}.")
        local = None
        if pick.kind == "vertex":
            previous = curves.get(bindings.get(pick.previous))
            if not previous or previous.get("construction"):
                raise _invalid(f"Missing native adjacent curve for {pick.name!r}.")
            common = set((curve["start"], curve["end"])) & {
                previous["start"],
                previous["end"],
            }
            if len(common) != 1:
                raise _invalid(f"No unique surviving sketch vertex {pick.name!r}.")
            point_id = next(iter(common))
            local = curve["start_at"] if curve["start"] == point_id else curve["end_at"]
        observed = pick.observe(frame, curve, local)
        edge = _match(observed, edges, faces)
        exact = {face["name"] for face in faces if face.get("exact") is True}
        adjacency = adjacent_faces(edge["name"], exact)
        if adjacency is None or len(adjacency) != 2:
            raise _invalid("Expected exact source face adjacency.")
        result[pick] = ObservedPick(
            observed.name,
            observed.start,
            observed.end,
            observed.center,
            observed.radius,
            edge["name"],
            adjacency,
            observed.normal,
        )
    return result


def profile_faces(name: str, observed: dict[NamedPick, ObservedPick]) -> frozenset[str]:
    """Recover the one original side shared by both observed cap boundaries."""
    caps = [
        item.adjacency
        for pick, item in observed.items()
        if pick.kind == "profile" and pick.name == name
    ]
    if len(caps) != 2 or any(len(pair) != 2 for pair in caps):
        raise _invalid(f"Missing exact cap observations for profile {name!r}.")
    side = caps[0] & caps[1]
    if len(side) != 1:
        raise _invalid(f"Expected one exact side face for profile {name!r}.")
    return side


def bind_named_edges(
    picks: tuple[NamedPick, ...],
    observed: dict[NamedPick, ObservedPick],
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
    transforms: tuple[Matrix4, ...] = (),
) -> tuple[int, ...]:
    """Rebind exact original native face-pair lineage on the current body."""
    result: list[int] = []
    for pick in picks:
        if pick not in observed:
            raise _invalid(f"Missing observed source for {pick.name!r}.")
        current = observed[pick]
        for matrix in transforms:
            current = replace(
                current,
                start=_transform(matrix, current.start),
                end=_transform(matrix, current.end),
                center=(
                    None
                    if current.center is None
                    else _transform(matrix, current.center)
                ),
                normal=(
                    None
                    if current.normal is None
                    else sub(
                        _transform(matrix, current.normal),
                        _transform(matrix, (0, 0, 0)),
                    )
                ),
            )
        edge = _match(current, edges, faces)
        index = edge["index"]
        if type(index) is not int or index < 0 or index in result:
            raise _invalid("Invalid or repeated native named edge.")
        result.append(index)
    return tuple(result)


def _material_contour(
    source: Shape3DIR,
    position: XYZ,
    translate: Callable[[ExtrudeIR], ExtrudePlan],
) -> tuple[PathIR, ContourBoundary]:
    """Resolve the same bounded material history for all named selectors."""
    path = source.operations.source_path("profile")
    if not path or any(node.position != (0, 0, 0) for node in path):
        raise _unsupported()
    for node in path[:-1]:
        link = lineage_of(node)
        assert link is not None
        if link.use is MaterialUse.SCALE or link.relation is Relation.MIRROR:
            raise _unsupported()
    source = path[-1]
    geometry = source.geometry
    if isinstance(geometry, RevolveIR):
        sketch = geometry.source
        contour = sketch.entity_geometry(0) if len(sketch.entities) == 1 else None
        if (
            scalar_value(geometry.angle) != 360
            or isinstance(geometry.angle, ScalarIR)
            or geometry.sym
            or source.position != (0, 0, 0)
            or position != (0, 0, 0)
            or not isinstance(sketch.plane, Plane)
            or sketch.patterns
            or len(sketch.entities) != 1
            or not isinstance(contour, PathIR)
            or not contour.closed
        ):
            raise _unsupported()
        return contour, CircularBoundary(
            _axis_origin(geometry), geometry.axis.direction
        )
    if (
        not isinstance(geometry, ExtrudeIR)
        or geometry.through_all
        or geometry.has_extended_extent
        or geometry.profiles is not None
        or source.position != (0, 0, 0)
        or position != (0, 0, 0)
    ):
        raise _unsupported()
    plan = translate(geometry)
    contour = plan.sketch.entity_geometry(0) if len(plan.sketch.entities) == 1 else None
    if (
        len(plan.sketch.entities) != 1
        or plan.sketch.patterns
        or not isinstance(plan.sketch.plane, Plane)
        or not isinstance(contour, PathIR)
        or not contour.closed
    ):
        raise _unsupported()
    return contour, LinearBoundary(*geometry.bounds())


def _axis_origin(geometry: RevolveIR) -> XYZ:
    x, y, z = geometry.axis.origin
    return scalar_value(x), scalar_value(y), scalar_value(z)


def _scaled(vector: XYZ, scale: float) -> XYZ:
    return vector[0] * scale, vector[1] * scale, vector[2] * scale


def _transform(matrix: Matrix4, point: XYZ) -> XYZ:
    """Map expected source coordinates by the already planned rigid move."""
    x, y, z = point
    a, b, c = matrix[:3]
    return (
        a[0] * x + a[1] * y + a[2] * z + a[3],
        b[0] * x + b[1] * y + b[2] * z + b[3],
        c[0] * x + c[1] * y + c[2] * z + c[3],
    )


def _match(
    pick: ObservedPick,
    edges: list[dict[str, Any]],
    faces: list[dict[str, Any]],
) -> dict[str, Any]:
    exact = {face["name"]: face for face in faces if face.get("exact") is True}
    matches = []
    for edge in edges:
        name = edge.get("name")
        if not isinstance(name, str) or (
            pick.edge_name is not None and name != pick.edge_name
        ):
            continue
        adjacent = adjacent_faces(name, set(exact))
        if adjacent is None or len(adjacent) != 2:
            continue
        a, b = edge.get("start"), edge.get("end")
        if not isinstance(a, list) or not isinstance(b, list):
            continue
        if len(a) != 3 or len(b) != 3:
            continue
        if pick.normal is not None:
            match = _matches_revolved_ring(pick, edge, adjacent)
        elif pick.center is None:
            chord = math.dist(a, b)
            if not math.isclose(edge["length"], chord, abs_tol=_TOL):
                continue
            if pick.edge_name is None:
                direct = (
                    math.dist(a, pick.start) < _TOL and math.dist(b, pick.end) < _TOL
                )
                reverse = (
                    math.dist(b, pick.start) < _TOL and math.dist(a, pick.end) < _TOL
                )
                match = direct or reverse
            else:
                # A surviving exact face pair may have been shortened by a
                # preceding fillet. It must still be a subset of the source.
                match = all(_on_segment(_xyz(p), pick.start, pick.end) for p in (a, b))
        else:
            direct = math.dist(a, pick.start) < _TOL and math.dist(b, pick.end) < _TOL
            reverse = math.dist(b, pick.start) < _TOL and math.dist(a, pick.end) < _TOL
            # The exact cylinder proves a circular extrusion boundary.
            # Do not infer circularity from endpoint positions alone.
            match = (direct or reverse) and any(
                _circular_support(pick, exact[n]) for n in adjacent
            )
        if match:
            matches.append(edge)
    if len(matches) != 1:
        raise _invalid(f"Expected one surviving exact edge for {pick.name!r}.")
    return matches[0]


def _matches_revolved_ring(
    pick: ObservedPick, edge: dict[str, Any], adjacent: frozenset[str]
) -> bool:
    """Require one complete circle at the observed axial station and radius."""
    assert (
        pick.center is not None and pick.radius is not None and pick.normal is not None
    )
    if pick.adjacency and pick.adjacency != adjacent:
        return False
    if not math.isclose(edge["length"], 2 * math.pi * pick.radius, abs_tol=1e-5):
        return False
    for key in ("start", "end", "mid"):
        delta = sub(_xyz(edge.get(key)), pick.center)
        if abs(dot(delta, pick.normal)) >= _TOL or not math.isclose(
            math.hypot(*delta), pick.radius, abs_tol=_TOL
        ):
            return False
    return True


def _on_segment(point: XYZ, start: XYZ, end: XYZ) -> bool:
    direction = sub(end, start)
    length = math.hypot(*direction)
    if length <= _TOL:
        return False
    offset = sub(point, start)
    fraction = dot(offset, direction) / (length * length)
    return (
        -_TOL <= fraction <= 1 + _TOL
        and math.hypot(*cross(offset, direction)) / length < _TOL
    )


def _circular_support(pick: ObservedPick, face: dict[str, Any]) -> bool:
    cylinder = face.get("cylinder")
    if not cylinder or pick.center is None or pick.radius is None:
        return False
    origin, axis = _xyz(cylinder["origin"]), _xyz(cylinder["axis"])
    return (
        math.isclose(cylinder["radius"], pick.radius, abs_tol=_TOL)
        and math.hypot(*cross(sub(pick.center, origin), axis)) < _TOL
    )


def _xyz(value: Any) -> XYZ:
    if (
        not isinstance(value, (list, tuple))
        or len(value) != 3
        or not all(type(v) in (float, int) and math.isfinite(v) for v in value)
    ):
        raise _invalid("Invalid observed native XYZ coordinate.")
    return (float(value[0]), float(value[1]), float(value[2]))


def _at(frame: Frame, point: Any, extent: float) -> XYZ:
    if (
        not isinstance(point, list)
        or len(point) != 2
        or not all(type(v) in (float, int) and math.isfinite(v) for v in point)
    ):
        raise _invalid("Invalid observed native sketch point.")
    return add(frame.point, frame.vector((point[0], point[1], extent)))


def _unsupported() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Named selection requires a qualified single material contour extrusion or revolve.",
        "backend_translation",
    )


def _invalid(message: str) -> ForgeError:
    return ForgeError("INVALID_EDGE_SELECTION", message, "backend_execution")
