"""Bind internal sketch relationships to observed SolidCraft identities."""

import math
from dataclasses import replace
from typing import Any

from cbpf.backend.solidcraft.commands.sketch import (
    SketchAlignmentCommand,
    SketchArcCommand,
    SketchDimensionCommand,
    SketchEntityCommand,
    SketchFixPointsCommand,
    SketchPairConstraintCommand,
    SketchPointCoordinateCommand,
    SketchPolylineCommand,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.primitives2d.contour import ContourIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_dimensions import (
    SketchAngleDimensionIR,
    SketchCoordinateDimensionIR,
    SketchDimensionIR,
    SketchLengthDimensionIR,
)
from cbpf.ir.sketch_reference import (
    ProjectedCurveReferenceIR,
    SketchReferenceIR,
    resolve_sketch_reference,
)
from cbpf.shared.diagnostics import ForgeError

BoundDimensionCommand = SketchDimensionCommand | SketchPointCoordinateCommand


def bind_seed_topology(
    sketch: SketchIR,
    command: SketchEntityCommand,
    boundaries: list[list[str]],
    reversed_arcs: set[str] | None = None,
) -> SketchEntityCommand:
    """Connect only authored adjacent vertices, not nearby seed coordinates."""
    if not isinstance(command, (SketchArcCommand, SketchPolylineCommand)):
        return command
    boundary = boundaries[-1]
    source = (
        sketch.open_chain
        if sketch.open_chain is not None
        else sketch.entities[len(boundaries) - 1]
    )
    if not isinstance(source, (ContourIR, OpenChainIR)):
        raise _invalid("Expected an authored seed boundary.")
    if bool(boundary) != command.continues_boundary:
        raise _invalid("Invalid seed boundary continuation.")
    reversed_arcs = reversed_arcs or set()
    start_ref = _endpoint(boundary[-1], "end", reversed_arcs) if boundary else None
    closing = (
        isinstance(source, ContourIR)
        and bool(boundary)
        and len(boundary) + command.curve_count == len(source.segments)
    )
    end_ref = _endpoint(boundary[0], "start", reversed_arcs) if closing else None
    return replace(command, start_ref=start_ref, end_ref=end_ref)


def observe_arc_order(
    command: SketchArcCommand, identity: str, inspected: dict[str, Any]
) -> bool:
    """Verify which native endpoint represents the authored arc start."""
    curves = inspected.get("curves")
    if not isinstance(curves, list):
        raise _invalid("Missing observed seed arc.")
    matches = [c for c in curves if isinstance(c, dict) and c.get("id") == identity]
    if len(matches) != 1 or matches[0].get("type") != "arc":
        raise _invalid("Missing or ambiguous observed seed arc.")
    start, end = matches[0].get("start_at"), matches[0].get("end_at")
    forward = _same_point(start, command.start) and _same_point(end, command.end)
    reverse = _same_point(start, command.end) and _same_point(end, command.start)
    if forward == reverse:
        raise _invalid("Observed arc endpoint roles differ from authored seed.")
    return reverse


def bind_dimensions(
    sketch: SketchIR,
    boundaries: list[list[str]],
    reversed_arcs: set[str] | None = None,
) -> tuple[SketchFixPointsCommand, tuple[BoundDimensionCommand, ...]]:
    """Bind the existing boundary order, never guessed engine identifiers."""
    relations = sketch.dimensions
    if relations is None:
        raise _invalid("Expected authored sketch dimensions.")
    sources = (sketch.open_chain,) if sketch.open_chain is not None else sketch.entities
    if len(boundaries) != len(sources):
        raise _invalid("Missing observed dimension source.")
    seen: set[str] = set()
    for source, boundary in zip(sources, boundaries, strict=True):
        expected = (
            len(source.segments) if isinstance(source, (ContourIR, OpenChainIR)) else 1
        )
        if (
            len(boundary) != expected
            or not all(isinstance(item, str) and item for item in boundary)
            or len(set(boundary)) != expected
            or seen.intersection(boundary)
        ):
            raise _invalid("Invalid or reused observed dimension curves.")
        seen.update(boundary)
    reversed_arcs = reversed_arcs or set()
    anchors = tuple(
        _bind(sketch, ref, boundaries, reversed_arcs) for ref in relations.anchors
    )
    if len(set(anchors)) != len(anchors):
        raise _invalid("Duplicate observed point anchors.")
    return (
        SketchFixPointsCommand(anchors),
        tuple(
            _bind_dimension(sketch, dimension, boundaries, reversed_arcs)
            for dimension in relations.dimensions
        ),
    )


def bind_constraints(
    sketch: SketchIR,
    boundaries: list[list[str]],
    reversed_arcs: set[str] | None = None,
    projected: tuple[str, ...] = (),
) -> tuple[SketchAlignmentCommand | SketchPairConstraintCommand, ...]:
    """Bind geometric operands after the observed boundary inventory is validated."""
    if sketch.dimensions is None:
        raise _invalid("Expected authored sketch relationships.")
    if (
        len(projected) != len(sketch.projections)
        or not all(isinstance(curve, str) and curve for curve in projected)
        or len(set(projected)) != len(projected)
        or set(projected).intersection(
            curve for boundary in boundaries for curve in boundary
        )
    ):
        raise _invalid("Invalid observed projected curve inventory.")
    commands: list[SketchAlignmentCommand | SketchPairConstraintCommand] = []
    for constraint in sketch.dimensions.constraints:
        refs = tuple(
            projected[ref.index]
            if isinstance(ref, ProjectedCurveReferenceIR)
            else _bind(sketch, ref, boundaries, reversed_arcs or set())
            for ref in constraint.references
        )
        if len(set(refs)) != len(refs):
            raise _invalid("Repeated observed constraint operand.")
        if constraint.kind in ("horizontal", "vertical"):
            if len(refs) == 1:
                commands.append(
                    SketchAlignmentCommand(
                        constraint.kind, line=refs[0], refuse_redundant=True
                    )
                )
            else:
                commands.append(
                    SketchAlignmentCommand(
                        constraint.kind,
                        points=(refs[0], refs[1]),
                        refuse_redundant=True,
                    )
                )
        else:
            commands.append(
                SketchPairConstraintCommand(constraint.kind, refs[0], refs[1])
            )
    return tuple(commands)


def verify_constraint(result: dict[str, Any]) -> str:
    """Require a newly added explicit geometric constraint and a valid solve."""
    identity = result.get("constraint")
    solve = result.get("sketch")
    if (
        not isinstance(identity, str)
        or not identity
        or result.get("redundant", False) is not False
        or result.get("existing", False) is not False
        or "point" in result
        or "constraints" in result
        or not isinstance(solve, dict)
        or solve.get("solved") is not True
        or type(solve.get("dof")) is not int
        or solve["dof"] < 0
    ):
        raise _invalid("Invalid new geometric constraint or solve evidence.")
    return identity


def verify_dimension(
    dimension: SketchDimensionIR,
    command: BoundDimensionCommand,
    result: dict[str, Any],
) -> str:
    """Require a solved driving value, unit, kind and preserved expression."""
    if not isinstance(
        dimension,
        (SketchLengthDimensionIR, SketchAngleDimensionIR, SketchCoordinateDimensionIR),
    ):
        raise _invalid("Unsupported driving dimension binding.")
    unit = dimension.unit()
    kind = {
        "length": "LinearDimension",
        "radius": "RadialDimension",
        "diameter": "DiameterDimension",
        "angle": "AngularDimension",
        "sweep": "AngularDimension",
        "coordinate": "LinearDimension",
    }[dimension.kind]
    name = result.get("param")
    expression = result.get("expression")
    measured = result.get("measured")
    solve = result.get("sketch")
    if (
        not isinstance(name, str)
        or not name
        or not isinstance(expression, str)
        or not expression.strip()
        or result.get("driven", False) is not False
        or result.get("redundant", False) is not False
        or result.get("type") != kind
        or result.get("unit") != unit
        or not isinstance(measured, (int, float))
        or isinstance(measured, bool)
        or not math.isfinite(measured)
        or not math.isclose(measured, scalar_value(dimension.value), abs_tol=1e-6)
        or not isinstance(solve, dict)
        or solve.get("solved") is not True
        or type(solve.get("dof")) is not int
        or solve["dof"] < 0
    ):
        raise _invalid("Invalid driving dimension or solve evidence.")
    if isinstance(command.value, str) and (
        "".join(expression.split()) != "".join(command.value.split())
    ):
        raise _invalid("Driving dimension expression was not preserved.")
    return name


def verify_arc_constraints(
    expected: dict[str, SketchPairConstraintCommand],
    inspected: dict[str, Any],
) -> None:
    """Check the observed kind and exact operands of each new arc relationship."""
    if not expected:
        return
    constraints = inspected.get("constraints")
    if not isinstance(constraints, list):
        raise _invalid("Missing observed arc constraint inventory.")
    for identity, command in expected.items():
        matches = [
            item
            for item in constraints
            if isinstance(item, dict) and item.get("id") == identity
        ]
        if len(matches) != 1 or matches[0].get("type") != command.kind:
            raise _invalid("Observed arc constraint differs from authored kind.")
        observed = matches[0]
        if command.kind == "tangent":
            a = _observed_index(inspected, "curves", command.a)
            b = _observed_index(inspected, "curves", command.b)
            actual = observed.get("a"), observed.get("b")
            if any(type(index) is not int for index in actual) or set(actual) != {a, b}:
                raise _invalid("Observed tangent operands differ from authored pair.")
        elif command.kind == "point_on_curve":
            if command.a == "origin":
                point_id = "origin"
            else:
                point_id, _ = _observed_member(command.a, inspected)
            p = _observed_index(inspected, "points", point_id)
            c = _observed_index(inspected, "curves", command.b)
            if (
                type(observed.get("p")) is not int
                or type(observed.get("c")) is not int
                or (observed["p"], observed["c"]) != (p, c)
            ):
                raise _invalid("Observed point-on-curve operands differ from intent.")
        else:
            raise _invalid("Unsupported observed arc constraint kind.")


def verify_coordinate_positions(
    dimensions: tuple[SketchDimensionIR, ...],
    commands: tuple[BoundDimensionCommand, ...],
    inspected: dict[str, Any],
) -> None:
    """Require the actual solved local point side, not just a distance magnitude."""
    for dimension, command in zip(dimensions, commands, strict=True):
        if not isinstance(dimension, SketchCoordinateDimensionIR):
            continue
        if not isinstance(command, SketchPointCoordinateCommand):
            raise _invalid("Missing bound point coordinate command.")
        point = _observed_point(command.point, inspected)
        axis = 0 if dimension.axis == "x" else 1
        if not math.isclose(
            point[axis], scalar_value(dimension.value), rel_tol=0, abs_tol=1e-6
        ):
            raise _invalid("Solved point coordinate differs from authored value.")


def _bind_dimension(
    sketch: SketchIR,
    dimension: SketchDimensionIR,
    boundaries: list[list[str]],
    reversed_arcs: set[str],
) -> BoundDimensionCommand:
    target = _bind(sketch, dimension.target, boundaries, reversed_arcs)
    if isinstance(dimension, SketchCoordinateDimensionIR):
        return SketchPointCoordinateCommand(
            target, dimension.axis, native_scalar(dimension.value, "mm")
        )
    if not isinstance(dimension, (SketchLengthDimensionIR, SketchAngleDimensionIR)):
        raise _invalid("Unsupported driving dimension binding.")
    return SketchDimensionCommand(
        target, dimension.kind, native_scalar(dimension.value, dimension.unit())
    )


def _observed_index(inspected: dict[str, Any], group: str, identity: str) -> int:
    """Resolve an exact identity in the inspected engine index order."""
    items = inspected.get(group)
    if not isinstance(items, list):
        raise _invalid("Missing observed coordinate or constraint inventory.")
    matches = [
        index
        for index, item in enumerate(items)
        if isinstance(item, dict) and item.get("id") == identity
    ]
    if len(matches) != 1:
        raise _invalid("Missing or ambiguous observed geometry identity.")
    return matches[0]


def _observed_member(alias: str, inspected: dict[str, Any]) -> tuple[str, object]:
    curve_id, _, member = alias.rpartition(".")
    if member not in ("start", "end", "center") or not curve_id:
        raise _invalid("Missing observed coordinate point inventory.")
    index = _observed_index(inspected, "curves", curve_id)
    curve = inspected["curves"][index]
    point_id = curve.get(member)
    if not isinstance(point_id, str) or not point_id:
        raise _invalid("Missing coordinate member point identity.")
    return point_id, curve.get(f"{member}_at")


def _observed_point(alias: str, inspected: dict[str, Any]) -> tuple[float, float]:
    point_id, member_at = _observed_member(alias, inspected)
    index = _observed_index(inspected, "points", point_id)
    at = inspected["points"][index].get("at")
    if (
        not isinstance(at, (list, tuple))
        or len(at) != 2
        or any(
            type(value) not in (int, float) or not math.isfinite(value) for value in at
        )
        or not _same_point(member_at, (at[0], at[1]))
    ):
        raise _invalid("Invalid observed coordinate point geometry.")
    return float(at[0]), float(at[1])


def _same_point(actual: object, expected: tuple[float | str, float | str]) -> bool:
    return (
        isinstance(actual, (list, tuple))
        and len(actual) == 2
        and all(
            isinstance(a, (int, float))
            and not isinstance(a, bool)
            and isinstance(b, (int, float))
            and math.isclose(a, b, rel_tol=0, abs_tol=1e-6)
            for a, b in zip(actual, expected, strict=True)
        )
    )


def _endpoint(curve: str, role: str, reversed_arcs: set[str]) -> str:
    if curve in reversed_arcs:
        role = "end" if role == "start" else "start"
    return f"{curve}.{role}"


def _bind(
    sketch: SketchIR,
    ref: SketchReferenceIR,
    boundaries: list[list[str]],
    reversed_arcs: set[str],
) -> str:
    source = resolve_sketch_reference(sketch, ref)
    if ref.kind == "origin":
        return "origin"
    boundary = boundaries[0 if ref.entity is None else ref.entity]
    member = ref.member
    if ref.kind == "vertex":
        assert member is not None
        if isinstance(source, OpenChainIR) and member == len(source.segments):
            return _endpoint(boundary[-1], "end", reversed_arcs)
        return _endpoint(boundary[member], "start", reversed_arcs)
    curve = boundary[0 if member is None else member]
    if ref.kind == "center":
        return f"{curve}.center"
    return curve


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
