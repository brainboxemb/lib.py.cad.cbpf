"""Bind and verify exact linked construction projections."""

from dataclasses import dataclass
from typing import Any

from cbpf.backend.solidcraft.commands.sketch import SketchProjectCommand
from cbpf.ir.sketch_reference import SketchProjectionIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ObservedProjection:
    """One observed link and the exact geometry it created."""

    command: SketchProjectCommand
    link: str
    curve: str
    points: tuple[str, ...]


def bind_projection(
    projection: SketchProjectionIR,
    identity: int,
    boundaries: tuple[tuple[str, ...], ...],
) -> SketchProjectCommand:
    """Resolve the original authored member from the earlier observed sketch."""
    ref = projection.reference
    if ref.entity is None or ref.entity >= len(boundaries):
        raise _invalid("Missing projected source boundary.")
    boundary = boundaries[ref.entity]
    member = 0 if ref.member is None else ref.member
    if member >= len(boundary):
        raise _invalid("Missing projected source curve.")
    return SketchProjectCommand(identity, boundary[member], projection.curve_kind())


def observe_projection(
    command: SketchProjectCommand, result: dict[str, Any]
) -> ObservedProjection:
    """Require one new live link and its exact expected geometry inventory."""
    links = result.get("links")
    if (
        not isinstance(links, list)
        or len(links) != 1
        or not isinstance(links[0], dict)
        or result.get("already_projected", []) != []
    ):
        raise _invalid("Expected one new sketch projection.")
    entry = links[0]
    link = entry.get("link")
    curves = entry.get("curves")
    points = entry.get("points")
    if (
        not isinstance(link, str)
        or not link
        or not isinstance(curves, list)
        or len(curves) != 1
        or not isinstance(curves[0], str)
        or not curves[0]
        or not isinstance(points, list)
        or len(points) != (1 if command.kind == "circle" else 2)
        or not all(isinstance(point, str) and point for point in points)
        or len(set(points)) != len(points)
    ):
        raise _invalid("Invalid linked projection geometry inventory.")
    return ObservedProjection(command, link, curves[0], tuple(points))


def verify_projections(
    projections: tuple[ObservedProjection, ...], inspected: dict[str, Any]
) -> None:
    """Prove link source, fixed geometry and exclusion from material profiles."""
    if not projections:
        return
    links = inspected.get("links")
    profiles = inspected.get("profiles")
    if not isinstance(links, list) or not isinstance(profiles, list):
        raise _invalid("Missing projection or profile inspection.")
    if len(links) != len(projections):
        raise _invalid("Unexpected saved sketch link inventory.")
    for projection in projections:
        link = _entry(links, projection.link)
        command = projection.command
        if (
            link.get("kind") != "project"
            or link.get("source") != {
                "type": "sketch_curve",
                "sketch": command.sketch,
                "curve": command.curve,
            }
            or link.get("lost", False) is not False
            or link.get("frozen", False) is not False
        ):
            raise _invalid("Saved projection does not reference its exact live source.")
        curve = _entry(inspected.get("curves"), projection.curve)
        if (
            curve.get("link") != projection.link
            or curve.get("type") != command.kind
            or curve.get("construction") is not True
            or curve.get("fixed") is not True
            or curve.get("fully_constrained") is not True
        ):
            raise _invalid("Projected curve is not fixed linked construction geometry.")
        roles = ("center",) if command.kind == "circle" else ("start", "end")
        members = [curve.get(role) for role in roles]
        if (
            not all(isinstance(member, str) for member in members)
            or set(members) != set(projection.points)
        ):
            raise _invalid("Projected member point identities differ.")
        for identity in projection.points:
            point = _entry(inspected.get("points"), identity)
            if point.get("link") != projection.link or point.get("fixed") is not True:
                raise _invalid("Projected point is not fixed to its link.")
        for profile in profiles:
            if not isinstance(profile, dict):
                raise _invalid("Invalid inspected profile.")
            holes = profile.get("holes", [])
            if not isinstance(holes, list):
                raise _invalid("Invalid inspected profile holes.")
            loops = [profile.get("curves"), *holes]
            if any(
                not isinstance(loop, list) or projection.curve in loop for loop in loops
            ):
                raise _invalid("Projected construction curve entered material profile.")


def _entry(items: object, identity: str) -> dict[str, Any]:
    if not isinstance(items, list):
        raise _invalid("Missing observed projection inventory.")
    matches = [
        item for item in items if isinstance(item, dict) and item.get("id") == identity
    ]
    if len(matches) != 1:
        raise _invalid("Missing or ambiguous projection identity.")
    return matches[0]


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
