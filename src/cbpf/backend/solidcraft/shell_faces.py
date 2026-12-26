"""Bind shell-relative intent to exact observed native face lineage."""

import math
from typing import Any

from cbpf.backend.solidcraft.faces import select_face
from cbpf.backend.solidcraft.translators.primitives3d.primitive import (
    repeat_join_placement_chain,
)
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import (
    Continuity,
    Relation,
    lineage_of,
    receiver_history,
)
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import scalar_value
from cbpf.ir.shape import (
    BodyPatternIR,
    BodyRotateIR,
    BooleanIR,
    Face,
    HoleIR,
    Shape3DIR,
    ShellIR,
)
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.faces import CARDINAL_FACES, Faces
from cbpf.shared.geometry.frame import XYZ, dot

# None records an ambiguous original source plane, rather than silently
# choosing one. Multiple generated matches remain ambiguous as well.
ShellFaceNames = dict[Faces, tuple[str, ...] | None]


def observe_shell_faces(
    shell: ShellIR,
    body: str,
    before: dict[str, Any],
    after: dict[str, Any],
    feature: int,
) -> ShellFaceNames:
    """Capture surviving exterior, inward offset and opening rim identities."""
    original_names = {face.get("name") for face in before["faces"]}
    generated = [
        face
        for face in after["faces"]
        if face.get("exact") is True
        and isinstance(face.get("name"), str)
        and face["name"] not in original_names
        and face["name"].startswith(f"F{feature}:")
    ]
    thickness = scalar_value(shell.thickness)
    result: ShellFaceNames = {}
    for cardinal in CARDINAL_FACES:
        roles = ("rim",) if cardinal in shell.open_faces else ("outer", "inner")
        try:
            source = select_face(Face(shell.source, cardinal), body, before)
        except ForgeError as error:
            if error.code not in (
                "FACE_NOT_FOUND",
                "AMBIGUOUS_FACE",
                "FACE_PICK_UNAVAILABLE",
            ):
                raise
            if error.code == "AMBIGUOUS_FACE":
                for role in roles:
                    result[Faces(f"{role}_{cardinal.value}")] = None
            continue
        if not source.exact or not source.name:
            continue
        for role in roles:
            normal = source.normal
            offset = dot(source.point, normal)
            if role == "inner":
                normal = (-normal[0], -normal[1], -normal[2])
                offset = -offset + thickness
            candidates = (
                [
                    face
                    for face in after["faces"]
                    if face.get("name") == source.name and face.get("exact") is True
                ]
                if role in ("outer", "rim")
                else generated
            )
            result[Faces(f"{role}_{cardinal.value}")] = tuple(
                face["name"] for face in candidates if _on_plane(face, normal, offset)
            )
    return result


def shell_face_name(reference: Face, observed: dict[int, ShellFaceNames]) -> str:
    """Find one exact identity from the same material receiver's shell history."""
    shell = _shell_source(reference.owner)
    if shell is None or id(shell) not in observed:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Shell-relative face requires an observed supported shell history.",
            "backend_execution",
        )
    matches = observed[id(shell)].get(reference.selector, ())
    if matches is None or len(matches) != 1:
        raise ForgeError(
            "AMBIGUOUS_FACE" if matches is None or matches else "FACE_NOT_FOUND",
            f"No unique shell lineage for {reference.selector.name}.",
            "backend_execution",
        )
    return matches[0]


def _shell_source(owner: Shape3DIR) -> ShellIR | None:
    """Follow receiver-preserving history, never a copied or mirrored body."""
    for snapshot in owner.operations.snapshots():
        geometry = snapshot.geometry
        if isinstance(geometry, ShellIR):
            return geometry
        lineage = lineage_of(snapshot)
        if lineage is None or lineage.continuity is Continuity.BOUNDARY:
            return None
        # A qualified receiver-preserving join pattern may retain shell lineage.
        # The current native face observation must still prove a unique match.
        if isinstance(geometry, BodyRotateIR) or (
            isinstance(geometry, BodyPatternIR)
            and (
                len(geometry.operation_refs or ()) != 1
                or not (
                    _retains_shell_cut_lineage(geometry)
                    or _retains_shell_join_lineage(geometry, geometry.feature_source())
                )
            )
        ):
            return None
        if lineage.relation not in (
            Relation.CUT,
            Relation.JOIN,
            Relation.MODIFIER,
            Relation.PATTERN,
            Relation.TRANSFORM,
        ):
            return None
    return None


def _retains_shell_cut_lineage(pattern: BodyPatternIR) -> bool:
    """Retain the measured shell lineage of singular cuts and revolve joins.

    This checks adapter capability, not a separate source index.
    Intervening rigid transforms and other feature families are outside
    the existing singular cut/revolve replay coverage.
    """
    sources = pattern.feature_sources()
    if len(sources) != 1:
        return False
    selected = sources[0]
    for node in receiver_history(pattern.source):
        geometry = node.geometry
        if node is selected:
            return isinstance(geometry, HoleIR) or (
                isinstance(geometry, BooleanIR)
                and (geometry.operation == "cut" or geometry.is_direct_revolve_join())
            )
        if not isinstance(geometry, (BooleanIR, HoleIR)):
            return False
    return False


def _retains_shell_join_lineage(pattern: BodyPatternIR, selected: Shape3DIR) -> bool:
    """Retain the measured shell topology contract for a joined feature."""
    applied = selected.geometry
    if (
        pattern.kind != "rectangular"
        or selected is not pattern.source
        or not isinstance(applied, BooleanIR)
        or applied.operation != "join"
    ):
        return False
    if repeat_join_placement_chain(pattern) is not None:
        return True
    tool = applied.right.geometry
    if isinstance(applied.right.literal_primitive_geometry(), CylinderIR):
        return True
    if (
        isinstance(tool, ExtrudeIR)
        and not tool.through_all
        and not tool.has_extended_extent
        and isinstance(tool.source, SketchIR)
        and isinstance(tool.source.plane, Face)
        and tool.source.plane.owner is applied.left
    ):
        return True
    return False


def _on_plane(face: dict[str, Any], normal: XYZ, offset: float) -> bool:
    """Check the observed normal and plane equation, not an arbitrary pick."""
    actual = face.get("plane_normal")
    point = face.get("point")
    return (
        isinstance(actual, list)
        and isinstance(point, list)
        and len(actual) == len(point) == 3
        and all(type(v) in (int, float) and math.isfinite(v) for v in actual + point)
        and all(
            math.isclose(a, b, rel_tol=0, abs_tol=1e-7)
            for a, b in zip(actual, normal, strict=True)
        )
        and math.isclose(
            sum(a * b for a, b in zip(point, normal, strict=True)),
            offset,
            rel_tol=0,
            abs_tol=1e-6,
        )
    )
