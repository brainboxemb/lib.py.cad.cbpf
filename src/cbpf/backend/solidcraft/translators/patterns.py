"""Lower exact body and applied-feature patterns into native command plans."""

import math

from cbpf.backend.solidcraft.commands import CombineCommand
from cbpf.backend.solidcraft.commands.pattern import (
    PatternCommand,
    rectangular_row_fields,
)
from cbpf.backend.solidcraft.pattern_alignment import (
    native_alignment,
    native_grid_skips,
)
from cbpf.backend.solidcraft.pattern_sources import (
    is_consuming_join_row,
    is_cut_or_revolve_pattern,
    is_eligible_additive_group,
    is_eligible_additive_source,
    is_immediate_additive_pattern,
    is_immediate_feature_pattern,
)
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.backend.solidcraft.translators.plan import (
    PlanContext,
    PlannedCommand,
    has_applied_feature_targets,
    planning_error,
    resolve_feature_spans,
)
from cbpf.ir.operations.history import is_applied_repeat
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Shape3DIR
from cbpf.shared.diagnostics import ForgeError


def plan_pattern(
    shape: Shape3DIR,
    geometry: BodyPatternIR,
    parent: tuple[float, float, float],
    context: PlanContext,
) -> int:
    """Emit one native pattern with its exact qualified feature-source span."""
    selected_sources = geometry.feature_sources()
    singular = len(selected_sources) == 1
    cut_or_revolve = singular and is_cut_or_revolve_pattern(geometry)
    if singular and not cut_or_revolve:
        if not (
            is_applied_repeat(selected_sources[0])
            or is_immediate_feature_pattern(geometry)
        ):
            raise _unqualified_pattern()
    elif len(selected_sources) > 1:
        for selected in selected_sources:
            applied = selected.geometry
            if (
                isinstance(applied, BooleanIR)
                and applied.operation == "join"
                and not (
                    is_eligible_additive_source(geometry, selected)
                    or (
                        geometry.kind == "rectangular"
                        and is_eligible_additive_group(
                            geometry.source, selected, selected_sources
                        )
                    )
                )
            ):
                raise _unqualified_pattern()
    if parent != (0, 0, 0) or shape.position != (0, 0, 0):
        raise planning_error("Pattern requires an unshifted owner-local source.")
    source = context.realize(geometry.source, parent)
    feature_indices: tuple[int, ...] = ()
    if geometry.has_feature_source:
        _, feature_indices = resolve_feature_spans(context, source, selected_sources)
        if singular and not cut_or_revolve:
            if len(feature_indices) != 1:
                raise _unqualified_pattern()
            seed = context.step(feature_indices[0])
            if feature_indices[0] != source and not is_applied_repeat(
                geometry.feature_source()
            ):
                raise _unqualified_pattern()
            consuming_index = None
            if is_immediate_additive_pattern(geometry):
                if getattr(seed.command, "operation", None) != "join":
                    raise _unqualified_pattern()
                if seed.tool is not None:
                    if not (
                        isinstance(seed.command, CombineCommand)
                        and is_consuming_join_row(geometry)
                    ):
                        raise _unqualified_pattern()
                    consuming_index = feature_indices[0]
            if not has_applied_feature_targets(
                context, feature_indices, consuming_index=consuming_index
            ):
                raise _unqualified_pattern()
        if len(selected_sources) > 1:
            if not has_applied_feature_targets(context, feature_indices):
                raise _unqualified_pattern()
        elif len(feature_indices) > 1 and geometry.kind != "rectangular":
            raise planning_error("Composed cut patterns require a rectangular pattern.")
    complete_set = False
    if context.step(source).result_role == "terminal_pattern":
        prior = geometry.source.geometry
        if (
            geometry.has_feature_source
            or not isinstance(prior, BodyPatternIR)
            or prior.kind != "rectangular"
            or prior.has_feature_source
            or geometry.source.name is not None
            or geometry.source.feature_name is not None
            or geometry.kind != "circular"
            or geometry.direction != (0, 0, 1)
            or geometry.alignment != ("start",)
            or geometry.reversed != (False,)
            or geometry.suppress
            or shape.name is not None
            or shape.feature_name is not None
        ):
            raise planning_error(
                "Body pattern results are terminal outside complete-set repeat."
            )
        complete_set = True
        feature_indices = (source,)
    return emit_pattern(
        geometry, source, feature_indices, context, complete_set=complete_set
    )


def emit_pattern(
    geometry: BodyPatternIR,
    source: int,
    feature_indices: tuple[int, ...],
    context: PlanContext,
    *,
    complete_set: bool = False,
) -> int:
    """Emit the existing pattern quantities on already resolved feature indices."""
    params: dict[str, object] = {
        "alignment": native_alignment(geometry.alignment[0]),
        "reversed": geometry.reversed[0],
    }
    if geometry.kind == "path":
        assert geometry.counts[0] is not None and geometry.spacing[0] is not None
        params = {
            "count": native_scalar(geometry.counts[0], ""),
            "spacing": native_scalar(geometry.spacing[0]),
            "orientation": "identical",
        }
        kind = "path"
    elif geometry.kind == "circular":
        assert geometry.counts[0] is not None
        params.update(
            count=native_scalar(geometry.counts[0], ""),
            angle=native_scalar(geometry.angle, "deg"),
            axis={"dir": list(geometry.direction)},
        )
        kind = "circular"
    else:
        params.update(
            rectangular_row_fields(
                native_scalar(geometry.counts[0], "")
                if geometry.counts and geometry.counts[0] is not None
                else None,
                native_scalar(geometry.spacing[0])
                if geometry.spacing and geometry.spacing[0] is not None
                else None,
                native_scalar(geometry.extent) if geometry.extent is not None else None,
                spacing_list=(
                    tuple(native_scalar(gap) for gap in geometry.spacing_list)
                    if geometry.spacing_list is not None
                    else None
                ),
                copy_at_end=geometry.copy_at_end,
            )
        )
        params["dir1"] = list(geometry.direction)
        kind = "rectangular"
        if geometry.kind == "rectangular":
            assert geometry.direction2 is not None
            params.update(
                rectangular_row_fields(
                    native_scalar(geometry.counts[1], "")
                    if geometry.counts[1] is not None
                    else None,
                    native_scalar(geometry.spacing[1])
                    if geometry.spacing[1] is not None
                    else None,
                    native_scalar(geometry.extent2)
                    if geometry.extent2 is not None
                    else None,
                    spacing_list=(
                        tuple(native_scalar(gap) for gap in geometry.spacing_list2)
                        if geometry.spacing_list2 is not None
                        else None
                    ),
                    copy_at_end=geometry.copy_at_end2,
                    axis=2,
                )
            )
            params.update(
                dir2=list(geometry.direction2),
                alignment2=native_alignment(geometry.alignment[1]),
                reversed2=geometry.reversed[1],
            )
    if geometry.suppress:
        counts = geometry.initial_counts
        grid_shape = (counts[0], counts[1] if len(counts) == 2 else 1)
        alignment, reversed_axes = geometry.suppression_axes()
        params["skip"] = native_grid_skips(
            grid_shape, alignment, reversed_axes, geometry.suppression_grid()
        )
    count = math.prod(geometry.initial_counts)
    return context.emit(
        PlannedCommand(
            PatternCommand(
                kind, params, count, feature_indices, complete_set=complete_set
            ),
            source,
            pattern_path=geometry.path,
        )
    )


def _unqualified_pattern() -> ForgeError:
    return ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Native lowering for this applied pattern source is not qualified.",
        "backend_translation",
    )
