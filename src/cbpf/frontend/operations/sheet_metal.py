"""Construction and validation of authored sheet-metal operations."""

from __future__ import annotations

from typing import TYPE_CHECKING

import cbpf.frontend.shapes.shape3d as material
from cbpf.frontend.authoring import require_application, require_owned
from cbpf.frontend.parameters import Scalar, dimension_value
from cbpf.frontend.shapes.shape3d import Shape3D, create_solid
from cbpf.ir.shape import Shape3DIR
from cbpf.ir.sheet_metal import (
    FixedPoint,
    SheetBaseIR,
    SheetContourFlangeIR,
    SheetEdgeFlangeIR,
    SheetFoldIR,
    SheetHemIR,
    SheetPathFlangeIR,
    SheetPerforateIR,
    SheetRuleIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor, Edges
from cbpf.shared.geometry.frame import XYZ

if TYPE_CHECKING:
    from cbpf.frontend.primitives2d.path import Path2D
    from cbpf.frontend.sketches.sketch import Sketch


def sheet_from_sketch(
    owner: Sketch,
    *,
    thickness: Scalar,
    bend_radius: Scalar,
    k_factor: Scalar = 0.5,
    rule_name: str = "Forge Sheet",
) -> Shape3D:
    """Create one sheet from a completed closed sketch."""
    require_owned(owner)
    blank = owner.to_ir()
    rule = _rule(rule_name, thickness, bend_radius, k_factor)
    return create_solid(SheetBaseIR(blank, rule), owner)


def sheet_from_path(
    path: Path2D,
    *,
    distance: Scalar,
    thickness: Scalar,
    bend_radius: Scalar,
    k_factor: Scalar = 0.5,
    rule_name: str = "Forge Sheet",
    flip: bool = False,
    reverse: bool = False,
) -> Shape3D:
    """Create one sheet from the exact completed open path."""
    owner = path._open_owner()
    require_owned(owner)
    sketch = owner.to_ir()
    rule = _rule(rule_name, thickness, bend_radius, k_factor)
    return create_solid(
        SheetContourFlangeIR(sketch, rule, dimension_value(distance), flip, reverse),
        owner,
    )


def fold_sheet(
    body: Shape3D,
    *,
    line: Path2D | tuple[FixedPoint, FixedPoint] | list[FixedPoint],
    angle: Scalar = 90,
    fixed: FixedPoint | None = None,
    position: str = "centerline",
    flip: bool = False,
) -> Shape3D:
    """Apply a fold while retaining its exact line source."""
    from cbpf.frontend.primitives2d.path import Path2D

    _require_sheet_receiver(body)
    if isinstance(line, Path2D):
        owner = line._open_owner()
        require_application(owner)
        sketch = owner.to_ir()
        if sketch.open_path is not line.to_ir():
            raise ForgeError(
                "INVALID_SHEET_METAL",
                "Expected the exact completed fold line.",
                "model_definition",
            )
        intent = SheetFoldIR(
            body._intent, sketch, dimension_value(angle), fixed, position, flip
        )
        prepared = Shape3DIR(intent, name=body.name)
        return material._commit_application((prepared,), body, owner)
    if not isinstance(line, (list, tuple)) or len(line) != 2:
        raise ForgeError(
            "INVALID_SHEET_METAL",
            "Fold requires a sketch line or two fixed points.",
            "model_definition",
        )
    intent = SheetFoldIR(
        body._intent,
        (line[0], line[1]),
        dimension_value(angle),
        fixed,
        position,
        flip,
    )
    prepared = Shape3DIR(intent, name=body.name)
    return material._commit_application((prepared,), body)


def flange_sheet(
    body: Shape3D,
    *,
    edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges,
    height: Scalar,
    angle: Scalar = 90,
    height_from: str | None = None,
    position: str | None = None,
    flip: bool = False,
) -> Shape3D:
    """Apply an edge flange to the existing sheet."""
    _require_sheet_receiver(body)
    selection = _sheet_edges(body, edges)
    intent = SheetEdgeFlangeIR(
        body._intent,
        selection,
        dimension_value(height),
        dimension_value(angle),
        height_from,
        position,
        flip,
    )
    prepared = Shape3DIR(intent, name=body.name)
    return material._commit_application((prepared,), body)


def hem_sheet(
    body: Shape3D,
    *,
    edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges,
    length: Scalar,
    gap: Scalar | None = None,
    flip: bool = False,
) -> Shape3D:
    """Apply a hem to the existing sheet."""
    _require_sheet_receiver(body)
    selection = _sheet_edges(body, edges)
    intent = SheetHemIR(
        body._intent,
        selection,
        dimension_value(length),
        None if gap is None else dimension_value(gap),
        flip,
    )
    prepared = Shape3DIR(intent, name=body.name)
    return material._commit_application((prepared,), body)


def path_flange_sheet(
    body: Shape3D,
    *,
    edge: XYZ,
    path: Path2D,
    radius: Scalar | None = None,
) -> Shape3D:
    """Apply a flange along the exact completed path."""
    from cbpf.frontend.primitives2d.path import Path2D

    _require_sheet_receiver(body)
    if not isinstance(path, Path2D):
        raise ForgeError(
            "INVALID_SHEET_METAL",
            "Sheet path flange requires a finished line-only chain.",
            "model_definition",
        )
    owner = path._open_owner()
    require_application(owner)
    sketch = owner.to_ir()
    if sketch.open_path is not path.to_ir():
        raise ForgeError(
            "INVALID_SHEET_METAL",
            "Expected the exact completed path flange chain.",
            "model_definition",
        )
    intent = SheetPathFlangeIR(
        body._intent,
        edge,
        sketch,
        None if radius is None else dimension_value(radius),
    )
    prepared = Shape3DIR(intent, name=body.name)
    return material._commit_application((prepared,), body, owner)


def perforate_sheet(
    body: Shape3D,
    *,
    diameter: Scalar,
    pitch: Scalar,
    margin: Scalar | None = None,
    pattern: str = "staggered",
) -> Shape3D:
    """Retain the sheet perforation manufacturing intent."""
    _require_sheet_receiver(body)
    intent = SheetPerforateIR(
        body._intent,
        dimension_value(diameter),
        dimension_value(pitch),
        None if margin is None else dimension_value(margin),
        pattern,
    )
    prepared = Shape3DIR(intent, name=body.name)
    return material._commit_application((prepared,), body)


def _rule(
    rule_name: str, thickness: Scalar, bend_radius: Scalar, k_factor: Scalar
) -> SheetRuleIR:
    return SheetRuleIR(
        rule_name,
        dimension_value(thickness),
        dimension_value(bend_radius),
        dimension_value(k_factor),
    )


def _require_sheet_receiver(body: Shape3D) -> None:
    body._require_scalar_result()
    require_application(body)


def _sheet_edges(
    body: Shape3D, edges: list[XYZ] | tuple[XYZ, ...] | Anchor | Edges
) -> tuple[XYZ, ...] | Edges:
    selection = Edges.from_anchor(edges) if isinstance(edges, Anchor) else edges
    if isinstance(selection, Edges):
        selection = body._normalize_edges(selection)
    return tuple(selection) if isinstance(selection, (tuple, list)) else selection
