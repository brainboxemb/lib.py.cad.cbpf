"""Immutable native command plans and exact dependency metadata."""

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Literal, Protocol

from cbpf.backend.core.execution import (
    ResultKey,
    ResultRef,
    result_producer,
    valid_result_key,
)
from cbpf.backend.solidcraft.commands import (
    BoxCommand,
    CombineCommand,
    Command,
    CylinderCommand,
    SphereCommand,
)
from cbpf.backend.solidcraft.commands.cone import ConeCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.mirror import RemoveCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.split import SplitCommand
from cbpf.backend.solidcraft.commands.torus import TorusCommand
from cbpf.backend.solidcraft.named_edges import NamedPick
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.loft import LoftPlan
from cbpf.backend.solidcraft.translators.revolve import RevolvePlan
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.backend.solidcraft.translators.sheet_metal import SheetPlan
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.shape import Face, ScalarXYZ, ShapeIR, ShellIR
from cbpf.ir.sketch import SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Faces
from cbpf.shared.geometry.rotation import Matrix4


@dataclass(frozen=True)
class AttachmentPlan:
    """Nonconsuming support dependency and exact authored face selectors."""

    support: int
    child_face: Face
    target_face: Face


@dataclass(frozen=True)
class JoinEdgePlan:
    """One demanded cross-operand edge on an exact native join spine."""

    joins: tuple[int, ...]
    join: int
    faces: tuple[Faces, ...]


@dataclass(frozen=True)
class PlannedCommand:
    """One SolidCraft command with keys of prior observed material results."""

    command: Command
    target: ResultKey | None = None
    tool: ResultKey | None = None
    extrusion: ExtrudePlan | None = None
    expected_name: str | None = None
    named_feature: str | None = None
    feature_suppressed: bool = False
    feature_target: ShapeIR | None = None
    operation_sources: tuple[int | None, ...] = ()
    face_pairs: tuple[tuple[int | str, int | str] | None, ...] = ()
    pattern_source: bool = False
    pattern_path: SketchIR | None = None
    named_picks: tuple[NamedPick, ...] = ()
    named_groups: tuple[tuple[NamedPick, ...], ...] = ()
    named_source: int | None = None
    named_transforms: tuple[Matrix4, ...] = ()
    hole_face: Face | None = None
    plastic_face: Face | None = None
    attachment: AttachmentPlan | None = None
    material: MaterialIR | None = None
    appearance: str | None = None
    presentation_owner: int | None = None
    section_feature: SectionFeaturePlan | None = None
    shell: ShellIR | None = None
    edge_owner: ShapeIR | None = None
    join_edges: tuple[JoinEdgePlan | None, ...] = ()
    sheet: SheetPlan | None = None
    sheet_receiver: bool = False
    initially_suppressed: bool = False
    sheet_continuation_sketch: SketchIR | None = None
    projection_sources: tuple[int, ...] = ()
    fixed_targets: tuple[ResultKey, ...] = ()
    authored_result: ShapeIR | None = field(default=None, compare=False, repr=False)

    def __post_init__(self) -> None:
        """Keep fixed participation distinct from a single material input."""
        if self.fixed_targets and (
            self.target is not None
            or self.tool is not None
            or not isinstance(self.command, ExtrudeCommand)
            or self.command.operation != "cut"
            or self.command.target is not None
            or self.command.targets
            or self.extrusion is None
            or len(self.fixed_targets) < 2
            or any(not valid_result_key(index) for index in self.fixed_targets)
            or len(set(self.fixed_targets)) != len(self.fixed_targets)
        ):
            raise planning_error("Invalid fixed-participant command plan.")

    @property
    def revolution(self) -> RevolvePlan | None:
        """Retain the existing typed inspection view without duplicate storage."""
        feature = self.section_feature
        return feature if isinstance(feature, RevolvePlan) else None

    @property
    def loft(self) -> LoftPlan | None:
        """Retain the existing typed inspection view without duplicate storage."""
        feature = self.section_feature
        return feature if isinstance(feature, LoftPlan) else None

    @property
    def target_index(self) -> int | None:
        """Return the producer command index for metadata, not material binding."""
        return None if self.target is None else result_producer(self.target)

    @property
    def tool_index(self) -> int | None:
        """Return the tool producer for metadata only."""
        return None if self.tool is None else result_producer(self.tool)

    @property
    def target_demand(self) -> Literal["single", "complete_set", "fixed"]:
        """Distinguish scalar, complete-set and fixed material operands."""
        if self.fixed_targets:
            return "fixed"
        if isinstance(self.command, PatternCommand) and self.command.complete_set:
            return "complete_set"
        return "single"

    @property
    def result_role(
        self,
    ) -> Literal[
        "single",
        "terminal_text",
        "terminal_pattern",
        "terminal_joint",
        "terminal_split",
        "variable",
        "none",
    ]:
        """Describe the planned material result, not an observed body count."""
        if self.fixed_targets:
            return "terminal_joint"
        if self.extrusion is not None and self.extrusion.independent_text:
            return "terminal_text"
        command = self.command
        if isinstance(command, SplitCommand):
            return "terminal_split"
        if isinstance(command, PatternCommand) and (
            command.complete_set or not command.feature_sources
        ):
            return "terminal_pattern"
        if isinstance(command, RemoveCommand):
            return "none"
        if isinstance(command, CombineCommand) or (
            isinstance(
                command,
                (
                    BoxCommand,
                    CylinderCommand,
                    ConeCommand,
                    SphereCommand,
                    TorusCommand,
                ),
            )
            and command.operation != "new"
        ):
            return "variable"
        return "single"

    def bind_material(
        self,
        operand: Callable[[ResultKey | None], str | None],
        operands: Callable[[ResultKey], tuple[str, ...]] | None,
        fixed_operands: Callable[[tuple[ResultKey, ...]], tuple[str, ...]],
    ) -> tuple[Command, str | None, str | None]:
        """Bind the exact material demand with one scalar/set/fixed resolver path."""
        command = self.command
        if self.target_demand == "fixed":
            if (
                not isinstance(command, ExtrudeCommand)
                or self.target is not None
                or self.tool is not None
            ):
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    "Invalid fixed participant command.",
                    "backend_execution",
                )
            return command.bind_targets(fixed_operands(self.fixed_targets)), None, None
        if self.target_demand == "complete_set":
            if (
                not isinstance(command, PatternCommand)
                or self.target is None
                or self.tool is not None
                or command.feature_sources != (self.target,)
            ):
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    "Missing exact complete-set producer.",
                    "backend_execution",
                )
            if operands is None:
                raise ValueError("Expected one source body.")
            return command.bind_set(operands(self.target)), None, None
        target, tool = operand(self.target), operand(self.tool)
        return command.bind(target, tool), target, tool

    def bind(self, results: list[str]) -> Command:
        """Inspect scalar-index binding without pretending a list is a live ledger."""
        if any(
            isinstance(key, ResultRef)
            for key in (self.target, self.tool, *self.fixed_targets)
        ):
            raise planning_error("Bind a material role through the execution ledger.")

        def operand(key: ResultKey | None) -> str | None:
            return None if key is None else results[result_producer(key)]

        command, _, _ = self.bind_material(
            operand,
            None,
            lambda keys: tuple(results[result_producer(key)] for key in keys),
        )
        return command


class PlanContext(Protocol):
    """Only the current plan dependencies needed by operation lowering."""

    def realize(self, shape: ShapeIR, parent: tuple[float, float, float]) -> int:
        """Resolve an operand whose command index is required by the planner."""
        ...

    def realize_material(
        self, shape: ShapeIR, parent: tuple[float, float, float]
    ) -> ResultKey:
        """Resolve the exact material result, including a selected output role."""
        ...

    def next_index(self) -> int:
        """Index reserved for the next emitted command."""
        ...

    def emit(self, step: PlannedCommand) -> int:
        """Append one command and return its exact operation index."""
        ...

    def step(self, index: int) -> PlannedCommand:
        """Inspect the immutable plan at an existing operation index."""
        ...

    def feature_indices(self, node: ShapeIR) -> tuple[int, ...]:
        """Get the demanded ordered native feature span of an applied operation."""
        ...

    def mirror_source_name(self, name: str) -> str:
        """Reserve a deterministic temporary mirror source name."""
        ...

    def is_copy_dependency(self, node: ShapeIR) -> bool:
        """Whether the exact operand must remain independently realizable."""
        ...

    def is_direct_pattern_source(self, node: ShapeIR) -> bool:
        """Whether an authored applied operation demands an exact native span."""
        ...

    def record_feature_indices(self, node: ShapeIR, indices: tuple[int, ...]) -> None:
        """Record the existing ordered native feature span for an applied node."""
        ...

    def attach(self, shape: ShapeIR, support: int) -> int:
        """Realize the existing observed-support attachment."""
        ...

    def apply_primitive(
        self,
        shape: ShapeIR,
        parent: tuple[float, float, float],
        operation: str,
        target: int,
        *,
        center: ScalarXYZ | None = None,
        pattern_source: bool = False,
    ) -> int:
        """Emit one registered native primitive tool on its exact receiver."""
        ...


def authored_source_path(
    context: PlanContext, source: int, origin: ShapeIR
) -> tuple[int, ...]:
    """Map one resolved authored origin to its exact planned receiver path."""
    path: list[int] = []
    while source not in path:
        path.append(source)
        step = context.step(source)
        if step.authored_result is origin:
            return tuple(path)
        if not isinstance(step.target, int):
            break
        source = step.target
    raise ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Missing exact authored source in planned receiver history.",
        "backend_translation",
    )


def resolve_feature_spans(
    context: PlanContext,
    receiver: int,
    sources: tuple[ShapeIR, ...],
    *,
    named: bool = False,
) -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]:
    """Resolve exact applied spans on a single planned receiver history."""
    spans = tuple(context.feature_indices(node) for node in sources)
    indices = tuple(sorted(index for span in spans for index in span))
    ancestors: set[int] = set()
    ancestor: int | None = receiver
    while ancestor is not None:
        ancestors.add(ancestor)
        target = context.step(ancestor).target
        ancestor = target if isinstance(target, int) else None
    if (
        any(not span for span in spans)
        or len(set(indices)) != len(indices)
        or not set(indices) <= ancestors
    ):
        if named:
            raise planning_error("Missing named feature in source history.")
        raise planning_error("Missing exact applied operation in native history.")
    return spans, indices


def has_applied_feature_targets(
    context: PlanContext,
    indices: tuple[int, ...],
    *,
    consuming_index: int | None = None,
) -> bool:
    """Require a bound target and no tool except the validated consuming source."""
    for index in indices:
        step = context.step(index)
        if step.target is None or (step.tool is not None and index != consuming_index):
            return False
    return True


def planning_error(message: str) -> ForgeError:
    """Preserve the existing owner/copy planning diagnostic."""
    return ForgeError("INVALID_BODY_COPY", message, "backend_translation")
