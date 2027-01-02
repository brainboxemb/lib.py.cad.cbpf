"""Immutable native command plans and exact dependency metadata."""

from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from typing import Protocol

from cbpf.backend.core.execution import (
    ResultKey,
    ResultRef,
    result_producer,
    valid_result_key,
)
from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.commands.command import Command, ResultRole, TargetDemand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.named_edges import NamedPick
from cbpf.backend.solidcraft.pattern_sources import (
    is_complete_join_cut_mirror,
    is_consuming_cut_row_mirror,
    is_consuming_join_row,
    material_history_contains,
    selected_relation,
)
from cbpf.backend.solidcraft.translators.extrude import ExtrudePlan
from cbpf.backend.solidcraft.translators.section_feature import SectionFeaturePlan
from cbpf.backend.solidcraft.translators.sheet_metal import SheetPlan
from cbpf.ir.operations.history import Relation, is_applied_repeat
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.shape import (
    BodyPatternIR,
    Face,
    FeatureMirrorIR,
    ScalarXYZ,
    Shape3DIR,
    ShellIR,
)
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
class ProfileGroupPlan:
    """Select an entity or segment from one exact planned extrusion."""

    source: int
    entity: int
    segment: str | None = None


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
    feature_target: Shape3DIR | None = None
    operation_sources: tuple[int | None, ...] = ()
    operation_repeats: tuple[tuple[int, ...], ...] = ()
    face_pairs: tuple[tuple[int | str, int | str] | None, ...] = ()
    pattern_source: bool = False
    pattern_path: SketchIR | None = None
    profile_groups: tuple[tuple[ProfileGroupPlan, ...], ...] = ()
    named_picks: tuple[NamedPick, ...] = ()
    named_groups: tuple[tuple[NamedPick, ...], ...] = ()
    named_source: int | None = None
    named_transforms: tuple[Matrix4, ...] = ()
    hole_face: Face | None = None
    plastic_face: Face | None = None
    attachment: AttachmentPlan | None = None
    material: MaterialIR | None = None
    appearance: str | None = None
    presentation_sources: tuple[int, ...] = ()
    section_feature: SectionFeaturePlan | None = None
    shell: ShellIR | None = None
    edge_owner: Shape3DIR | None = None
    join_edges: tuple[JoinEdgePlan | None, ...] = ()
    sheet: SheetPlan | None = None
    sheet_receiver: bool = False
    initially_suppressed: bool = False
    sheet_continuation_sketch: SketchIR | None = None
    projection_sources: tuple[int, ...] = ()
    fixed_targets: tuple[ResultKey, ...] = ()
    authored_result: Shape3DIR | None = field(default=None, compare=False, repr=False)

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
    def target_index(self) -> int | None:
        """Return the producer command index for metadata, not material binding."""
        return None if self.target is None else result_producer(self.target)

    @property
    def tool_index(self) -> int | None:
        """Return the tool producer for metadata only."""
        return None if self.tool is None else result_producer(self.tool)

    @property
    def target_demand(self) -> TargetDemand:
        """Distinguish scalar, complete-set and fixed material operands."""
        if self.fixed_targets:
            return "fixed"
        return self.command.target_demand

    @property
    def result_role(self) -> ResultRole:
        """Describe the planned material result, not an observed body count."""
        if self.fixed_targets:
            return "terminal_joint"
        if self.extrusion is not None and self.extrusion.independent_text:
            return "terminal_text"
        return self.command.result_role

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

    def realize(self, shape: Shape3DIR, parent: tuple[float, float, float]) -> int:
        """Resolve an operand whose command index is required by the planner."""
        ...

    def realize_material(
        self, shape: Shape3DIR, parent: tuple[float, float, float]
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

    def feature_indices(self, node: Shape3DIR) -> tuple[int, ...]:
        """Get the demanded ordered native feature span of an applied operation."""
        ...

    def mirror_source_name(self, name: str) -> str:
        """Reserve a deterministic temporary mirror source name."""
        ...

    def is_copy_dependency(self, node: Shape3DIR) -> bool:
        """Whether the exact operand must remain independently realizable."""
        ...

    def is_pattern_source(self, node: Shape3DIR) -> bool:
        """Whether an authored applied operation demands an exact native span."""
        ...

    def is_single_mirror_source(self, node: Shape3DIR) -> bool:
        """Whether a mirror selects this operation alone."""
        ...

    def can_apply_primitive(self, shape: Shape3DIR) -> bool:
        """Whether the primitive can be emitted directly without losing a dependency."""
        ...

    def record_feature_indices(self, node: Shape3DIR, indices: tuple[int, ...]) -> None:
        """Record the existing ordered native feature span for an applied node."""
        ...

    def attach(self, shape: Shape3DIR, support: int) -> int:
        """Realize the existing observed-support attachment."""
        ...

    def apply_primitive(
        self,
        shape: Shape3DIR,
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
    context: PlanContext, source: int, origin: Shape3DIR
) -> tuple[int, ...]:
    """Map one resolved authored origin to its exact planned receiver path."""
    path: list[int] = []
    for index, step in _receiver_history(context, source):
        path.append(index)
        if step.authored_result is origin:
            return tuple(path)
    raise ForgeError(
        "BACKEND_UNSUPPORTED_OPERATION",
        "Missing exact authored source in planned receiver history.",
        "backend_translation",
    )


def resolve_feature_spans(
    context: PlanContext,
    receiver: int,
    sources: tuple[Shape3DIR, ...],
) -> tuple[tuple[tuple[int, ...], ...], tuple[int, ...]]:
    """Resolve exact applied spans on a single planned receiver history."""
    spans = tuple(context.feature_indices(node) for node in sources)
    indices = tuple(sorted(index for span in spans for index in span))
    history = tuple(_receiver_history(context, receiver))
    ancestors = {index for index, _ in history}
    if (
        isinstance(history[-1][1].target, int)
        or any(not span for span in spans)
        or len(set(indices)) != len(indices)
        or not set(indices) <= ancestors
    ):
        raise planning_error("Missing exact applied operation in planned history.")
    return spans, indices


def has_applied_feature_targets(
    context: PlanContext,
    indices: tuple[int, ...],
    *,
    consuming_indices: tuple[int, ...] = (),
) -> bool:
    """Require a bound target and no tool except validated consuming sources."""
    for index in indices:
        step = context.step(index)
        if step.target is None or (
            step.tool is not None and index not in consuming_indices
        ):
            return False
    return True


def validate_repeat_sources(
    context: PlanContext,
    receiver: int,
    sources: tuple[Shape3DIR, ...],
    spans: tuple[tuple[int, ...], ...],
    *,
    repeat: BodyPatternIR | FeatureMirrorIR,
) -> bool:
    """Validate repeat capability of already resolved native command spans."""
    indices = tuple(sorted(index for span in spans for index in span))
    if isinstance(repeat, BodyPatternIR) and len(sources) == 1:
        selected = sources[0]
        if material_history_contains(repeat.source, selected):
            relation = selected_relation(selected)
            if relation is Relation.CUT:
                if len(indices) > 1 and repeat.kind != "rectangular":
                    raise planning_error(
                        "Composed cut patterns require a rectangular pattern."
                    )
                return all(_is_bound_cut(context.step(index)) for index in indices)
            if len(indices) != 1:
                return False
            seed = context.step(indices[0])
            if getattr(seed.command, "operation", None) != "join":
                return False
            if seed.tool is not None:
                if not (
                    isinstance(seed.command, CombineCommand)
                    and is_consuming_join_row(repeat)
                ):
                    return False
                return has_applied_feature_targets(
                    context, indices, consuming_indices=indices
                )
            return has_applied_feature_targets(context, indices)
        if len(indices) != 1 or (
            indices[0] != receiver and not is_applied_repeat(selected)
        ):
            return False
    if isinstance(repeat, FeatureMirrorIR) and is_complete_join_cut_mirror(
        repeat, sources
    ):
        if any(len(span) != 1 for span in spans) or indices[-1] != receiver:
            return False
        consuming = []
        for offset, (node, span) in enumerate(zip(sources, spans, strict=True)):
            (index,) = span
            step = context.step(index)
            relation = selected_relation(node)
            operation = "join" if relation is Relation.JOIN else "cut"
            if (
                index != indices[offset]
                or step.target is None
                or (offset > 0 and step.target != indices[offset - 1])
                or getattr(step.command, "operation", None) != operation
            ):
                return False
            if step.tool is not None:
                if not isinstance(step.command, CombineCommand):
                    return False
                consuming.append(index)
        return has_applied_feature_targets(
            context, indices, consuming_indices=tuple(consuming)
        )
    consuming_indices: tuple[int, ...] = ()
    if isinstance(repeat, FeatureMirrorIR) and is_consuming_cut_row_mirror(
        repeat, sources
    ):
        cut_span, repeat_span = spans
        if len(cut_span) == len(repeat_span) == 1:
            (cut_index,), (repeat_index,) = cut_span, repeat_span
            cut_step = context.step(cut_index)
            repeat_step = context.step(repeat_index)
            if (
                isinstance(cut_step.command, CombineCommand)
                and cut_step.command.operation == "cut"
                and cut_step.tool is not None
                and isinstance(repeat_step.command, PatternCommand)
                and repeat_step.command.feature_sources == (cut_index,)
                and repeat_step.target == cut_index
            ):
                consuming_indices = (cut_index,)
    return has_applied_feature_targets(
        context, indices, consuming_indices=consuming_indices
    )


def planning_error(message: str) -> ForgeError:
    """Preserve the existing owner/copy planning diagnostic."""
    return ForgeError("INVALID_BODY_COPY", message, "backend_translation")


def _receiver_history(
    context: PlanContext, source: int
) -> Iterator[tuple[int, PlannedCommand]]:
    """Visit scalar receiver steps in reverse order without flattening roles."""
    seen: set[int] = set()
    while source not in seen:
        seen.add(source)
        step = context.step(source)
        yield source, step
        if not isinstance(step.target, int):
            return
        source = step.target


def _is_bound_cut(step: PlannedCommand) -> bool:
    return step.target is not None and (
        step.tool is None
        or (
            isinstance(step.command, CombineCommand) and step.command.operation == "cut"
        )
    )
