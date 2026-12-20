"""Construction of solid edge, face and partition modifiers."""

from __future__ import annotations

from typing import Literal

import cbpf.frontend.shapes.shape3d as material
from cbpf.frontend.authoring import require_owned
from cbpf.frontend.construction_plane import plane_intent
from cbpf.frontend.named_references import SegmentReference
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.ir.shape import DraftIR, EdgeModifierIR, Shape3DIR, ShellIR, SplitIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Axis, Edges, Faces, Keep, Plane, Vector
from cbpf.shared.geometry.plane import ConstructionPlane


def split_solid(
    body: Shape3D, plane: Plane | ConstructionPlane, *, keep: Keep = Keep.BOTH
) -> Shape3D:
    """Prepare a split with exact material ownership and retained roles."""
    body._require_scalar_result()
    remaining = material._require_exclusive_roots(
        body, operation="Split", code="INVALID_SPLIT"
    )
    support = plane_intent(plane) if isinstance(plane, ConstructionPlane) else plane
    intent = Shape3DIR(SplitIR(body._intent, support, keep))
    return material._commit_exclusive(intent, remaining, body)


def draft_solid(
    body: Shape3D,
    angle_deg: Scalar,
    *,
    faces: (
        Faces
        | SegmentReference
        | list[Faces | SegmentReference]
        | tuple[Faces | SegmentReference, ...]
    ),
    neutral_plane: Plane | ConstructionPlane,
    pull: Axis | Vector | None = None,
) -> Shape3D:
    """Resolve exact authored face references and prepare a Draft."""
    body._require_scalar_result()
    require_owned(body)
    requested: tuple[Faces | SegmentReference, ...]
    if isinstance(faces, (Faces, SegmentReference)):
        requested = (faces,)
    elif isinstance(faces, (tuple, list)):
        requested = tuple(faces)
    else:
        raise ForgeError(
            "INVALID_DRAFT",
            "Expected cardinal Faces or authored segment references.",
            "model_definition",
        )
    selection: list[Faces | str] = []
    for face in requested:
        if isinstance(face, Faces):
            selection.append(face)
        elif isinstance(face, SegmentReference):
            actual = body.segments.get(face.name)
            if (
                actual is None
                or actual.source is not face.source
                or actual.index != face.index
            ):
                raise ForgeError(
                    "INVALID_DRAFT",
                    "Segment reference does not belong to the authored contour.",
                    "model_definition",
                )
            selection.append(face.name)
        else:
            raise ForgeError(
                "INVALID_DRAFT",
                "Expected cardinal Faces or authored segment references.",
                "model_definition",
            )
    if pull is not None and not isinstance(pull, (Axis, Vector)):
        raise ForgeError(
            "INVALID_DRAFT", "Expected Axis or Vector pull.", "model_definition"
        )
    support = (
        plane_intent(neutral_plane)
        if isinstance(neutral_plane, ConstructionPlane)
        else neutral_plane
    )
    prepared = Shape3DIR(
        DraftIR(
            body._intent,
            dimension_value(angle_deg),
            tuple(selection),
            support,
            None if pull is None else pull.unit_vector(),
        ),
        name=body.name,
    )
    return material._commit_application((prepared,), body)


def shell_solid(
    body: Shape3D,
    thickness: Scalar,
    *,
    open: Faces | list[Faces] | tuple[Faces, ...] = Faces.TOP,
) -> Shape3D:
    """Prepare shell openings and thickness."""
    body._require_scalar_result()
    require_owned(body)
    openings: tuple[Faces, ...]
    if isinstance(open, Faces):
        openings = (open,)
    elif isinstance(open, (list, tuple)):
        openings = tuple(open)
    else:
        raise ForgeError(
            "INVALID_SHELL", "Expected cardinal Faces.", "model_definition"
        )
    prepared = Shape3DIR(
        ShellIR(body._intent, dimension_value(thickness), openings),
        name=body.name,
    )
    return material._commit_application((prepared,), body)


def modify_edges(
    body: Shape3D,
    kind: Literal["fillet", "chamfer"],
    size: Scalar,
    edges: Edges | Anchor | list[tuple[float, float, float]],
    distance2: Scalar | None = None,
    flip: bool = False,
    tangent_chain: bool = False,
    name: str | None = None,
) -> Shape3D:
    """Prepare fillet or chamfer using the owner's exact edge references."""
    body._require_scalar_result()
    require_owned(body)
    if isinstance(edges, list):
        selection = Edges("points", points=tuple(edges))
    elif isinstance(edges, Anchor):
        selection = Edges.from_anchor(edges)
    else:
        selection = edges
    if isinstance(selection, Edges):
        selection = body._normalize_edges(selection)
    prepared = Shape3DIR(
        EdgeModifierIR(
            body._intent,
            dimension_value(size),
            selection,
            kind=kind,
            distance2=None if distance2 is None else dimension_value(distance2),
            flip=flip,
            tangent_chain=tangent_chain,
        ),
        name=body.name,
        operation_name=name,
    )
    return material._commit_application((prepared,), body)
