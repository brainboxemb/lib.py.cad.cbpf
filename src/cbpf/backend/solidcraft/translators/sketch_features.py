"""Plan existing sketch-derived features through shared native dependencies."""

from collections.abc import Callable
from dataclasses import dataclass, replace
from typing import Any, Generic, TypeVar

from cbpf.backend.solidcraft.commands import MoveCommand
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.loft import translate_loft
from cbpf.backend.solidcraft.translators.plan import PlanContext, PlannedCommand
from cbpf.backend.solidcraft.translators.profile_path import ProfilePathPlan
from cbpf.backend.solidcraft.translators.revolve import translate_revolve
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.loft import LoftIR
from cbpf.ir.operations.history import OperationIR
from cbpf.ir.profile_path import CoilIR, PipeIR, SweepIR
from cbpf.ir.revolve import RevolveIR
from cbpf.ir.shape import BooleanIR, Face, Shape3DIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError

OperationT = TypeVar("OperationT", bound=OperationIR)


@dataclass(frozen=True)
class SectionFeatureTranslator(Generic[OperationT]):
    """Register one qualified operation type and its actual plan translator."""

    geometry_type: type[OperationT]
    name: str
    translate: Callable[[OperationT], SectionFeaturePlan]


class SectionFeaturePlanner:
    """Share standalone and direct material application of registered sections."""

    def __init__(self) -> None:
        """Install the existing supported section-derived feature families."""
        translators: tuple[SectionFeatureTranslator[Any], ...] = (
            SectionFeatureTranslator(SweepIR, "sweep", ProfilePathPlan),
            SectionFeatureTranslator(PipeIR, "pipe", ProfilePathPlan),
            SectionFeatureTranslator(CoilIR, "coil", ProfilePathPlan),
            SectionFeatureTranslator(RevolveIR, "revolve", translate_revolve),
            SectionFeatureTranslator(LoftIR, "loft", translate_loft),
        )
        self._translators = {item.geometry_type: item for item in translators}

    def supports(self, geometry: object) -> bool:
        """Only explicit engine mappings admit a section-derived feature."""
        return type(geometry) in self._translators

    def standalone(
        self,
        shape: Shape3DIR,
        position: tuple[float, float, float],
        context: PlanContext,
    ) -> int:
        """Emit one native feature followed by the shared optional translation."""
        translator = self._translators.get(type(shape.geometry))
        if translator is None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"No section feature translator for {type(shape.geometry).__name__}.",
                "backend_translation",
            )
        feature = translator.translate(shape.geometry)
        step = PlannedCommand(
            feature.command_for("new", shape.name),
            section_feature=feature,
            expected_name=shape.name,
        )
        return _emit_feature(step, position, context)

    def direct(
        self,
        shape: Shape3DIR,
        geometry: BooleanIR,
        position: tuple[float, float, float],
        context: PlanContext,
    ) -> int | None:
        """Apply a registered section feature to its exact material receiver."""
        tool = geometry.right
        translator = self._translators.get(type(tool.geometry))
        if translator is None:
            return None
        if (
            geometry.operation not in {"join", "cut"}
            or position != (0, 0, 0)
            or tool.position != (0, 0, 0)
            or tool.name is not None
            or context.is_copy_dependency(tool)
        ):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"Direct {translator.name} requires an unshifted unnamed "
                "join or cut tool.",
                "backend_translation",
            )
        left = context.realize(geometry.left, position)
        feature = translator.translate(tool.geometry)
        return context.emit(
            PlannedCommand(
                feature.command_for(geometry.operation, None),
                left,
                section_feature=feature,
                expected_name=shape.name,
            )
        )


def plan_extrusion(
    shape: Shape3DIR,
    geometry: ExtrudeIR,
    position: tuple[float, float, float],
    context: PlanContext,
    translate: Callable[[ExtrudeIR, str], ExtrudePlan],
) -> int:
    """Preserve the extrusion-specific selection and standalone restrictions."""
    if geometry.is_unbounded or (
        isinstance(geometry.source, SketchIR)
        and isinstance(geometry.source.plane, Face)
    ):
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Use a native face extrusion on its exact Boolean source.",
            "backend_translation",
        )
    extrusion = translate(geometry, f"Profile{context.next_index() + 1}")
    if extrusion.independent_text and shape.name is not None:
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Independent lettering cannot have a single body name.",
            "backend_translation",
        )
    step = PlannedCommand(
        replace(extrusion.command, body_name=shape.name),
        extrusion=extrusion,
        expected_name=shape.name,
    )
    return _emit_feature(step, position, context)


def _emit_feature(
    step: PlannedCommand, position: tuple[float, float, float], context: PlanContext
) -> int:
    """Emit the existing feature and one shared optional post-feature Move."""
    result = context.emit(step)
    if position != (0, 0, 0):
        result = context.emit(PlannedCommand(MoveCommand(position, None), result))
    return result
