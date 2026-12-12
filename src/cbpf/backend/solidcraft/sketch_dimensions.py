"""Bind internal sketch relationships to observed SolidCraft identities."""

import math
from dataclasses import replace
from typing import Any

from cbpf.backend.solidcraft.commands.sketch import (
    SketchArcCommand,
    SketchDimensionCommand,
    SketchEntityCommand,
    SketchFixPointsCommand,
    SketchPolylineCommand,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.primitives2d.contour import ContourIR
from cbpf.ir.primitives2d.open_chain import OpenChainIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_dimensions import SketchAngleDimensionIR, SketchDimensionIR
from cbpf.ir.sketch_reference import SketchReferenceIR, resolve_sketch_reference
from cbpf.shared.diagnostics import ForgeError


def bind_seed_topology(
    sketch: SketchIR, command: SketchEntityCommand, boundaries: list[list[str]]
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
    start_ref = f"{boundary[-1]}.end" if boundary else None
    closing = (
        isinstance(source, ContourIR)
        and bool(boundary)
        and len(boundary) + command.curve_count == len(source.segments)
    )
    end_ref = f"{boundary[0]}.start" if closing else None
    return replace(command, start_ref=start_ref, end_ref=end_ref)


def bind_dimensions(
    sketch: SketchIR, boundaries: list[list[str]]
) -> tuple[SketchFixPointsCommand, tuple[SketchDimensionCommand, ...]]:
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
    anchors = tuple(_bind(sketch, ref, boundaries) for ref in relations.anchors)
    if len(set(anchors)) != len(anchors):
        raise _invalid("Duplicate observed point anchors.")
    return (
        SketchFixPointsCommand(anchors),
        tuple(
            SketchDimensionCommand(
                _bind(sketch, dimension.target, boundaries),
                dimension.kind,
                native_scalar(
                    dimension.value,
                    "deg" if isinstance(dimension, SketchAngleDimensionIR) else "mm",
                ),
            )
            for dimension in relations.dimensions
        ),
    )


def verify_dimension(
    dimension: SketchDimensionIR,
    command: SketchDimensionCommand,
    result: dict[str, Any],
) -> str:
    """Require a solved driving value, unit, kind and preserved expression."""
    unit = "deg" if isinstance(dimension, SketchAngleDimensionIR) else "mm"
    kind = {
        "length": "LinearDimension",
        "radius": "RadialDimension",
        "diameter": "DiameterDimension",
        "angle": "AngularDimension",
        "sweep": "AngularDimension",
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


def _bind(sketch: SketchIR, ref: SketchReferenceIR, boundaries: list[list[str]]) -> str:
    source = resolve_sketch_reference(sketch, ref)
    boundary = boundaries[0 if ref.entity is None else ref.entity]
    member = ref.member
    if ref.kind == "vertex":
        assert member is not None
        if isinstance(source, OpenChainIR) and member == len(source.segments):
            return f"{boundary[-1]}.end"
        return f"{boundary[member]}.start"
    curve = boundary[0 if member is None else member]
    if ref.kind == "center":
        return f"{curve}.center"
    return curve


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
