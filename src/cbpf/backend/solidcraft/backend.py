"""Native SolidCraft implementation of independent CAD operations."""

from __future__ import annotations

import base64
import json
import math
from collections.abc import Set
from dataclasses import replace
from typing import TYPE_CHECKING, Any

from cbpf.backend import (
    Backend,
    BodyMeasurement,
    ComponentResult,
    Design,
    Drawing,
    ExportSource,
    OccurrenceResult,
    PlacementResult,
)
from cbpf.backend.core.assembly import AssemblyPlan, plan_assembly
from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.assembly_ownership import verify_assembly_ownership
from cbpf.backend.solidcraft.commands import CombineCommand, Command
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.component import (
    ActivateComponentCommand,
    CopyOccurrenceCommand,
    CreateComponentCommand,
    PlaceOccurrenceCommand,
)
from cbpf.backend.solidcraft.commands.cone import ConeCommand
from cbpf.backend.solidcraft.commands.cylinder import CylinderCommand
from cbpf.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.hole import HoleCommand, HolePointCommand
from cbpf.backend.solidcraft.commands.loft import LoftCommand
from cbpf.backend.solidcraft.commands.mirror import MirrorCommand, RemoveCommand
from cbpf.backend.solidcraft.commands.naming import RenameBodyCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.commands.plastic import PlasticCommand
from cbpf.backend.solidcraft.commands.revolve import RevolveCommand
from cbpf.backend.solidcraft.commands.sheet_metal import (
    SheetFlangeCommand,
    SheetFoldCommand,
    SheetPathFlangeCommand,
    SheetPerforateCommand,
)
from cbpf.backend.solidcraft.commands.shell import ShellCommand
from cbpf.backend.solidcraft.commands.sketch import (
    SketchCreateCommand,
    SketchEntityCommand,
    SketchFinishCommand,
    SketchFixPointsCommand,
    SketchSlotAngleCommand,
    SketchTextCommand,
)
from cbpf.backend.solidcraft.commands.sketch_pattern import (
    SketchConstructionCommand,
    SketchPatternCommand,
)
from cbpf.backend.solidcraft.configuration import (
    ConfigurationCommand,
    apply_configuration,
    record_suppressed_extrusion,
)
from cbpf.backend.solidcraft.connector import Connector, SolidCraftConnector
from cbpf.backend.solidcraft.drawing import (
    DrawingCommand,
    NativeDrawing,
    create_native_drawing,
    export_native_drawing,
    inspect_native_drawing,
)
from cbpf.backend.solidcraft.edges import (
    generated_faces,
    observe_join_inputs,
    select_edges,
    select_operation_edges,
    select_provenance_edges,
    validate_join_result,
)
from cbpf.backend.solidcraft.embedded_connector import EmbeddedConnector
from cbpf.backend.solidcraft.faces import NativeFace, select_face, shell_descendants
from cbpf.backend.solidcraft.hole_entry import entry_rays, validate_entry
from cbpf.backend.solidcraft.named_edges import (
    NamedPick,
    ObservedPick,
    bind_named_edges,
    observe_named_edges,
    profile_faces,
)
from cbpf.backend.solidcraft.presentation import (
    PresentationCommand,
    apply_presentation,
    presentation_owners,
    validate_existing_material,
)
from cbpf.backend.solidcraft.results import (
    allocate_component_sheet_rule,
    feature_identity,
    result_bodies,
    validate_new_sheet_rule,
    validate_sheet_perforation,
    validate_sheet_rule,
    validate_transition,
    verify_body_owner,
)
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.shell_faces import (
    ShellFaceNames,
    observe_shell_faces,
    shell_face_name,
)
from cbpf.backend.solidcraft.text import observe_text, text_regions
from cbpf.backend.solidcraft.translators import (
    JoinEdgePlan,
    ShapeTranslator,
    SketchTranslator,
)
from cbpf.backend.solidcraft.translators.datum import (
    CardinalDatumPlan,
    plan_extrusion_datum,
)
from cbpf.backend.solidcraft.translators.parameters import (
    native_scalar,
    translate_parameter_edit,
    translate_parameters,
)
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.configuration import SuppressionSwitchIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.pose import Matrix4, Pose
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.profile_selection import PatternProfileSelectionIR
from cbpf.ir.shape import Face, Reference, ShapeIR
from cbpf.ir.sketch import ProfileIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry.faces import CARDINAL_FACES
from cbpf.shared.geometry.frame import cross, dot, sub
from cbpf.shared.logging import Logger, get_logger

if TYPE_CHECKING:
    from pathlib import Path


class SolidCraftBackend(Backend):
    """Own a persistent native session and its supported operations."""

    def __init__(
        self,
        command: tuple[str, ...] = ("solidcraft-cli",),
        *,
        workspace: Path | None = None,
        connector: Connector | EmbeddedConnector | None = None,
    ) -> None:
        """Configure the executable and native filesystem permission boundary."""
        self._workspace = workspace.resolve() if workspace is not None else None
        if connector is None:
            from pathlib import Path

            self._workspace = self._workspace or Path.cwd().resolve()
            connector = SolidCraftConnector(command, self._workspace)
        self._connector = connector
        self._shape_translator = ShapeTranslator()
        self._sketch_translator = SketchTranslator()
        self._session: SolidCraftSession | EmbeddedConnector | None = None
        self._active = False
        self._parameter_edit_failed = False
        self._logger = get_logger(__name__)
        self._execution_sequence = 0
        self._last_commands: tuple[Command, ...] = ()
        self._shell_faces: dict[int, ShellFaceNames] = {}
        self._component_feature_names: set[str] | None = None
        self._completed_body_names: set[str] = set()
        self._executed_model: ModelIR | None = None
        self._execution_result: Design | None = None
        self._document_generation = -1
        self._drawing_instances: dict[int, tuple[int, int]] = {}
        self._native_drawings: dict[str, tuple[Drawing, NativeDrawing]] = {}

    @property
    def trace(self) -> tuple[dict[str, Any], ...]:
        """Return the native request/response history, also after close."""
        return tuple(self._session.trace) if self._session else ()

    @property
    def stderr(self) -> str:
        """Return the captured native process diagnostics after close."""
        return self._session.stderr if self._session else ""

    @property
    def last_commands(self) -> tuple[Command, ...]:
        """Return the typed commands translated for the last execution."""
        return self._last_commands

    def configure_logging(self, logger: Logger) -> None:
        """Use the owning Forge session's logger."""
        self._logger = logger

    def write_session_evidence(self, directory: Path) -> None:
        """Write exact protocol exchanges and captured runtime diagnostics."""
        if self._session is None:
            return
        output = directory / "solidcraft"
        output.mkdir(exist_ok=True)
        (output / "session.json").write_text(
            json.dumps(self.trace, indent=2) + "\n", encoding="utf-8"
        )
        (output / "stderr.log").write_text(self.stderr, encoding="utf-8")
        (output / "backend.json").write_text(
            json.dumps({"simulated": self._connector.simulated}, indent=2) + "\n",
            encoding="utf-8",
        )

    def open(self) -> None:
        """Start a new native design session if not already active."""
        if not self._active:
            session: SolidCraftSession | EmbeddedConnector
            if isinstance(self._connector, EmbeddedConnector):
                self._connector.configure_logging(self._logger)
                session = self._connector
            else:
                session = SolidCraftSession(self._connector, self._logger)
            self._session = session
            self._last_commands = ()
            session.open()
            self._parameter_edit_failed = False
            self._active = True

    def close(self) -> None:
        """Release the session without saving or changing the design."""
        if self._active and self._session is not None:
            try:
                self._session.close()
            finally:
                self._active = False
                self._clear_drawing_state()

    def execute(self, model: ModelIR) -> Design:
        """Translate and execute geometry; return actual native identities."""
        self._require_session()
        self._clear_drawing_state()
        if isinstance(self._connector, EmbeddedConnector):
            self._execution_sequence += 1
            execution_id = f"embedded-{self._execution_sequence}"
        else:
            from uuid import uuid4

            execution_id = str(uuid4())
        self._last_commands = ()
        self._component_feature_names = None
        self._completed_body_names.clear()
        self._logger.info("SolidCraft execution %s", execution_id)
        try:
            self._shape_translator.validate_sheet_scope(model)
            self._validate_materials(model)
            if model.parameters:
                self._declare_parameters(model)
            if len(model.objects) == 1 and isinstance(model.objects[0], SketchIR):
                return self._remember_execution(
                    model, self._execute_sketch(model.objects[0], execution_id)
                )
            if len(model.objects) == 1 and isinstance(model.objects[0], ProfileIR):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Extrude an independent planar profile or use a named Sketch.",
                    "backend_translation",
                )
            names: dict[int, tuple[int, str]] = {}
            if any(
                isinstance(obj, (ComponentIR, OccurrenceIR, PlacementIR))
                for obj in model.objects
            ):
                self._component_feature_names = set()
                result = self._execute_components(
                    model,
                    execution_id,
                    configuration_names=names
                    if model.configuration is not None
                    else None,
                    switch=(
                        model.configuration.switches[0]
                        if model.configuration is not None
                        and model.configuration.switches
                        else None
                    ),
                )
                if model.configuration is not None:
                    apply_configuration(
                        model.configuration,
                        model.parameters,
                        names,
                        self._configuration_call,
                    )
                self._apply_parameter_edits(model)
                return self._remember_execution(model, result)
            bodies, sketches, features = self._execute_solids(
                model,
                configuration_names=names if model.configuration is not None else None,
            )
            if model.configuration is not None:
                apply_configuration(
                    model.configuration,
                    model.parameters,
                    names,
                    self._configuration_call,
                )
            self._apply_parameter_edits(model)
            return self._remember_execution(
                model,
                Design(
                    execution_id,
                    "solidcraft",
                    bodies,
                    self._connector.simulated,
                    sketches,
                    features,
                ),
            )
        except ForgeError as error:
            error.details["execution_id"] = execution_id
            error.details["backend"] = "solidcraft"
            raise

    def create_drawings(
        self, model: ModelIR, *, name: str | None = None
    ) -> tuple[Drawing, ...]:
        """Create declared sheets only after executing the exact model."""
        self._require_current_execution()
        if model is not self._executed_model:
            raise self._stale_result()
        intents = tuple(
            drawing
            for drawing in model.drawings
            if name is None or drawing.name == name
        )
        if name is not None and not intents:
            raise ForgeError("INVALID_DRAWING", name, "backend_execution")
        result = self._execution_result
        assert result is not None
        handles: list[Drawing] = []
        for intent in intents:
            if intent.name in self._native_drawings:
                handles.append(self._native_drawings[intent.name][0])
                continue
            component, occurrence = self._drawing_instances[id(intent.target)]
            try:
                native = create_native_drawing(
                    intent, component, occurrence, self._drawing_call
                )
            except Exception:
                self._clear_drawing_state()
                raise
            handle = Drawing(result.execution_id, intent.name, intent.artifact_stem)
            self._native_drawings[intent.name] = (handle, native)
            handles.append(handle)
        return tuple(handles)

    def inspect_drawing(self, drawing: Drawing) -> dict[str, object]:
        """Read an explicitly created sheet from its native observed identity."""
        return inspect_native_drawing(self._native_drawing(drawing), self._drawing_call)

    def export(
        self,
        source: ExportSource,
        path: Path | None = None,
        *,
        format: str | None = None,
        view: str = "iso",
        width: int = 800,
        height: int = 600,
        grid: bool = False,
        axes: bool = False,
        quality: str | None = None,
        chord_mm: float | None = None,
    ) -> bytes | None:
        """Export an observed handle without starting another CAD session."""
        suffix = path.suffix.lower().removeprefix(".") if path is not None else None
        kind = format.lower().removeprefix(".") if format is not None else suffix
        if not kind or (path is not None and kind != suffix):
            raise ForgeError(
                "INVALID_EXPORT_FORMAT",
                "Missing or conflicting format.",
                "backend_execution",
            )
        native = None
        if isinstance(source, Drawing):
            if kind not in ("pdf", "png"):
                raise ForgeError("INVALID_EXPORT_FORMAT", kind, "backend_execution")
            native = self._native_drawing(source)
        elif isinstance(source, Design):
            if kind not in ("sc", "step", "stl", "png"):
                raise ForgeError("INVALID_EXPORT_FORMAT", kind, "backend_execution")
            self._require_current_execution()
            if source is not self._execution_result:
                raise self._stale_result()
        else:
            raise ForgeError(
                "INVALID_EXPORT_SOURCE", "Unknown result.", "backend_execution"
            )

        render = isinstance(source, Design) and kind == "png"
        if not render and (view, width, height, grid, axes) != (
            "iso",
            800,
            600,
            False,
            False,
        ):
            raise ForgeError(
                "INVALID_EXPORT_OPTIONS",
                "Render options require design PNG.",
                "backend_execution",
            )
        mesh_options: dict[str, object] = {}
        if quality is not None or chord_mm is not None:
            if (
                kind != "stl"
                or (quality is not None and chord_mm is not None)
                or quality not in (None, "standard", "fine", "finest")
                or (
                    chord_mm is not None
                    and (
                        type(chord_mm) not in (int, float)
                        or not math.isfinite(chord_mm)
                        or not 0.001 <= chord_mm <= 1000
                    )
                )
            ):
                raise ForgeError(
                    "INVALID_EXPORT_OPTIONS",
                    "STL quality and chord_mm are exclusive; chord is 0.001..1000 mm.",
                    "backend_execution",
                )
            if quality is not None:
                mesh_options["quality"] = quality
            if chord_mm is not None:
                mesh_options["chord"] = chord_mm
        if isinstance(self._connector, EmbeddedConnector):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Export belongs to the host application in embedded mode.",
                "backend_execution",
            )
        if render:
            data = self.screenshot(
                view=view, width=width, height=height, grid=grid, axes=axes
            )
            if not data.startswith(bytes.fromhex("89504e470d0a1a0a")):
                raise self._invalid("Invalid native PNG signature.")
            if path is None:
                return data
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            return None

        if path is None:
            if self._workspace is None:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "File-backed memory export requires an authorized shared workspace.",
                    "backend_execution",
                )
            from pathlib import Path
            from tempfile import TemporaryDirectory

            with TemporaryDirectory(
                prefix=".cbpf-export-", dir=self._workspace
            ) as temp:
                target = Path(temp) / f"artifact.{kind}"
                self._export_file(kind, target, native, mesh_options)
                return target.read_bytes()

        path = path.resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        self._export_file(kind, path, native, mesh_options)
        return None

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Query actual geometry without altering the active design."""
        value = self._payload(
            self._require_session().call("measure", {"summary": True})
        )
        bodies = value.get("bodies")
        if not isinstance(bodies, list) or value.get("body_count") != len(bodies):
            raise self._invalid("Invalid measured body list.")
        try:
            return tuple(self._measurement(body) for body in bodies)
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise self._invalid(str(error)) from error

    def save(self, path: Path) -> None:
        """Save the native design only when explicitly requested."""
        self._require_session().call(
            "save", {"path": str(path.resolve()), "overwrite": True}
        )

    def screenshot(
        self, *, view: str, width: int, height: int, grid: bool, axes: bool
    ) -> bytes:
        """Request a PNG using the supplied options; do not write files."""
        picture = self._require_session().call(
            "screenshot",
            {
                "view": view,
                "width": width,
                "height": height,
                "grid": grid,
                "axes": axes,
            },
        )
        try:
            images = [
                item["data"]
                for item in picture.get("content", [])
                if item.get("type") == "image" and item.get("mimeType") == "image/png"
            ]
            if len(images) != 1:
                raise self._invalid("Expected one PNG preview.")
            png = base64.b64decode(images[0], validate=True)
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise self._invalid(str(error)) from error
        if not png.startswith(b"\x89PNG\r\n\x1a\n"):
            raise self._invalid("Invalid PNG response.")
        return png

    def _export_file(
        self,
        kind: str,
        path: Path,
        native: NativeDrawing | None,
        mesh_options: dict[str, object],
    ) -> None:
        if native is not None:
            export_native_drawing(native, str(path), kind, self._drawing_call)
        elif kind == "sc":
            self.save(path)
        else:
            self._drawing_call(
                DrawingCommand(
                    "file.export", {"path": str(path), "format": kind, **mesh_options}
                )
            )
        if not path.is_file() or not path.stat().st_size:
            raise self._invalid("Native export did not create an artifact.")
        if kind in ("pdf", "png"):
            with path.open("rb") as stream:
                header = stream.read(8)
            magic = b"%PDF-" if kind == "pdf" else bytes.fromhex("89504e470d0a1a0a")
            if not header.startswith(magic):
                raise self._invalid("Invalid native export file signature.")

    def _clear_drawing_state(self) -> None:
        self._executed_model = None
        self._execution_result = None
        self._document_generation = -1
        self._drawing_instances.clear()
        self._native_drawings.clear()

    def _remember_execution(self, model: ModelIR, result: Design) -> Design:
        self._executed_model = model
        self._execution_result = result
        self._document_generation = self._require_session().document_generation
        return result

    def _require_current_execution(self) -> None:
        if (
            self._execution_result is None
            or self._require_session().document_generation != self._document_generation
        ):
            raise self._stale_result()

    def _native_drawing(self, handle: Drawing) -> NativeDrawing:
        self._require_current_execution()
        row = self._native_drawings.get(handle.name)
        if row is None or row[0] is not handle:
            raise self._stale_result()
        return row[1]

    def _drawing_call(self, command: DrawingCommand) -> dict[str, Any]:
        return self._payload(self._require_session().call("execute", command.to_dict()))

    @staticmethod
    def _stale_result() -> ForgeError:
        return ForgeError(
            "INVALID_EXECUTION_RESULT",
            "Use the result of the current executed model and active session.",
            "backend_execution",
        )

    def _execute_components(
        self,
        model: ModelIR,
        execution_id: str,
        parent: int = 0,
        direct_bodies: list[str] | None = None,
        configuration_names: dict[int, tuple[int, str]] | None = None,
        owner: ComponentIR | None = None,
        native_instances: dict[int, tuple[int, int]] | None = None,
        switch: SuppressionSwitchIR | None = None,
    ) -> Design:
        """Realize all definitions before any linked copies or captured placements."""
        session = self._require_session()
        root = native_instances is None
        plan = plan_assembly(model.objects) if root else None
        if native_instances is None:
            native_instances = {}
        bodies: list[str] = []
        sketches: list[int | str] = []
        features: list[int | str] = []
        components: list[ComponentResult] = []
        occurrences: list[OccurrenceResult] = []
        placements: list[PlacementResult] = []
        # Validate all solid plans before making any native edit.
        groups: list[
            tuple[ComponentIR | OccurrenceIR | PlacementIR | None, ModelIR | None]
        ] = []
        root_objects: list[ShapeIR | SketchIR | ProfileIR] = []
        for obj in model.objects:
            if isinstance(obj, (ComponentIR, OccurrenceIR, PlacementIR)):
                if root_objects:
                    groups.append((None, ModelIR(tuple(root_objects))))
                    root_objects = []
                groups.append(
                    (
                        obj,
                        ModelIR(obj.objects) if isinstance(obj, ComponentIR) else None,
                    )
                )
            else:
                root_objects.append(obj)
        if root_objects:
            groups.append((None, ModelIR(tuple(root_objects))))
        if parent == 0:
            self._validate_owner_plans(model, switch=switch)
        for component, group in groups:
            if isinstance(component, (OccurrenceIR, PlacementIR)):
                continue
            assert group is not None
            if component is not None:
                create = CreateComponentCommand(
                    component.name,
                    parent,
                    grounded=False if component.assembly else None,
                )
                self._last_commands += (create,)
                observed = self._payload(session.call("execute", create.to_dict()))
                component_id = observed.get("component")
                occurrence_id = observed.get("occurrence")
                name = observed.get("name")
                grounded = observed.get("grounded")
                if (
                    type(component_id) is not int
                    or component_id <= 0
                    or type(occurrence_id) is not int
                    or occurrence_id <= 0
                    or observed.get("parent") != parent
                    or not isinstance(name, str)
                    or not name
                    or type(grounded) is not bool
                    or (component.assembly and grounded is not False)
                    or any(
                        item[0] == component_id or item[1] == occurrence_id
                        for item in native_instances.values()
                    )
                ):
                    raise self._invalid(
                        "Invalid native component or occurrence identity."
                    )
            if component is not None:
                assert isinstance(component_id, int)
                assert isinstance(occurrence_id, int)
                native_instances[id(component)] = (component_id, occurrence_id)
                child_bodies: list[str] = []
                nested = self._execute_components(
                    group,
                    execution_id,
                    component_id,
                    child_bodies,
                    configuration_names,
                    component,
                    native_instances,
                    switch,
                )
                local = nested.created_bodies
                owned = tuple(child_bodies)
                local_sketches = nested.created_sketches
                local_features = nested.created_features
                components.extend(nested.created_components)
            else:
                local, local_sketches, local_features = self._execute_solids(
                    group,
                    configuration_names=configuration_names,
                    owner=owner,
                    native_owner=parent if owner is not None else None,
                    switch=switch,
                )
                self._completed_body_names.update(local)
                owned = local
                if direct_bodies is not None:
                    direct_bodies.extend(local)
            bodies.extend(local)
            sketches.extend(local_sketches)
            features.extend(local_features)
            if component is not None:
                assert isinstance(component_id, int)
                assert isinstance(occurrence_id, int)
                assert isinstance(name, str)
                assert isinstance(grounded, bool)
                components.append(
                    ComponentResult(
                        component_id,
                        occurrence_id,
                        name,
                        owned,
                        grounded,
                        parent,
                        component.occurrence_name,
                    )
                )
                activate = ActivateComponentCommand(parent)
                self._last_commands += (activate,)
                active = self._payload(session.call("execute", activate.to_dict()))
                if type(active.get("active")) is not int or active["active"] != parent:
                    raise self._invalid("Native parent activation failed.")
        if plan is not None:
            occurrences = self._realize_assembly_copies(plan, native_instances)
            if occurrences:
                self._verify_assembly_ownership(components, occurrences)
            for intent in plan.placements:
                occurrence = native_instances[id(intent.target)][1]
                translation = None
                action = intent.action
                if action is not None and resolve_parameters(action.xyz):
                    x, y, z = (native_scalar(value) for value in action.xyz)
                    translation = (x, y, z)
                observed_pose = self._place_occurrence(
                    occurrence, intent.pose, translation
                )
                if action is not None:
                    placements.append(PlacementResult(occurrence, observed_pose))
            if occurrences and plan.placements:
                self._verify_assembly_ownership(components, occurrences)
        if root:
            self._drawing_instances = native_instances
        return Design(
            execution_id,
            "solidcraft",
            tuple(bodies),
            self._connector.simulated,
            tuple(sketches),
            tuple(features),
            tuple(components),
            tuple(occurrences),
            tuple(placements),
        )

    def _realize_assembly_copies(
        self,
        plan: AssemblyPlan,
        native_instances: dict[int, tuple[int, int]],
    ) -> list[OccurrenceResult]:
        """Bind linked copies in dependency order after all definitions exist."""
        session = self._require_session()
        occurrences: list[OccurrenceResult] = []
        for intent in plan.copies:
            target = intent.target
            source_component, source_occurrence = native_instances[id(target.source)]
            parent = (
                0 if intent.owner is None else native_instances[id(intent.owner)][0]
            )
            copy = CopyOccurrenceCommand(source_occurrence)
            self._last_commands += (copy,)
            observed = self._payload(session.call("execute", copy.to_dict()))
            new_id = observed.get("occurrence")
            if (
                type(observed.get("component")) is not int
                or observed["component"] != source_component
                or type(new_id) is not int
                or new_id <= 0
                or any(new_id == item[1] for item in native_instances.values())
            ):
                raise self._invalid("Invalid linked occurrence identity.")
            assert isinstance(new_id, int)
            native_instances[id(target)] = (source_component, new_id)
            occurrences.append(
                OccurrenceResult(
                    source_component,
                    new_id,
                    source_occurrence,
                    parent,
                    target.name,
                )
            )
        return occurrences

    def _validate_owner_plans(
        self,
        model: ModelIR,
        owner: ComponentIR | None = None,
        *,
        switch: SuppressionSwitchIR | None = None,
    ) -> None:
        """Validate every solid/planar group before native edits."""
        roots: list[ShapeIR | SketchIR | ProfileIR] = []
        groups: list[ModelIR] = []
        placed: set[int] = set()
        symbolic: set[int] = set()
        for obj in model.objects:
            if isinstance(obj, OccurrenceIR):
                if obj.inherit_pose and id(obj.source) in symbolic:
                    raise ForgeError(
                        "SYMBOLIC_OCCURRENCE_COPY_DEFERRED",
                        "Copy before applying an editable occurrence placement.",
                        "backend_translation",
                    )
                if obj.inherit_pose and id(obj.source) in placed:
                    placed.add(id(obj))
            elif isinstance(obj, PlacementIR):
                key = id(obj.target)
                editable = bool(resolve_parameters(obj.xyz))
                if key in symbolic or (editable and key in placed):
                    raise ForgeError(
                        "SYMBOLIC_OCCURRENCE_PLACEMENT_DEFERRED",
                        "Editable translation requires a first identity placement.",
                        "backend_translation",
                    )
                if editable:
                    symbolic.add(key)
                placed.add(key)
            if isinstance(obj, (ComponentIR, OccurrenceIR, PlacementIR)):
                if roots:
                    groups.append(ModelIR(tuple(roots)))
                    roots = []
                if isinstance(obj, ComponentIR):
                    self._validate_owner_plans(ModelIR(obj.objects), obj, switch=switch)
            else:
                roots.append(obj)
        if roots:
            groups.append(ModelIR(tuple(roots)))
        self._shape_translator.validate_copy_groups(groups)
        for group in groups:
            self._shape_translator.plan_model(group, owner=owner, switch=switch)

    def _validate_materials(self, model: ModelIR) -> None:
        """Reject conflicting authored material definitions before native edits."""
        annotated = tuple(presentation_owners(model))
        if not annotated:
            return
        definitions: dict[str, MaterialIR] = {}
        for shape in annotated:
            material = shape.material
            if material is None:
                continue
            key = material.name.casefold()
            old = definitions.get(key)
            if old is not None and (
                old.density_g_cm3 != material.density_g_cm3
                or old.color != material.color
            ):
                raise ForgeError(
                    "MATERIAL_CONFLICT", material.name, "backend_translation"
                )
            definitions[key] = material
        if len(model.objects) == 1 and isinstance(model.objects[0], SketchIR):
            plane = model.objects[0].plane
            if isinstance(plane, Face):
                self._shape_translator.plan_model(ModelIR((plane.owner,)))
            else:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Presentation requires an exact observed body.",
                    "backend_translation",
                )
        else:
            self._validate_owner_plans(model)
        for material in definitions.values():
            validate_existing_material(self._presentation_call, material)

    def _presentation_call(self, command: PresentationCommand) -> dict[str, Any]:
        self._last_commands += (command,)
        return self._payload(self._require_session().call("execute", command.to_dict()))

    def _place_occurrence(
        self,
        occurrence: int,
        pose: Pose,
        translation: tuple[float | str, float | str, float | str] | None = None,
    ) -> Matrix4:
        """Capture a rigid pose and validate the native column-major response."""
        matrix = pose.matrix()
        command = PlaceOccurrenceCommand(occurrence, matrix, translation)
        self._last_commands += (command,)
        observed = self._payload(
            self._require_session().call("execute", command.to_dict())
        )
        native = observed.get("transform")
        if (
            type(observed.get("occurrence")) is not int
            or observed["occurrence"] != occurrence
            or observed.get("pending") is not False
            or observed.get("reverted", False) is not False
            or not isinstance(native, list)
            or len(native) != 4
            or any(not isinstance(col, list) or len(col) != 4 for col in native)
        ):
            raise self._invalid("Invalid or uncaptured occurrence placement.")
        if any(
            type(value) not in (int, float) or not math.isfinite(value)
            for column in native
            for value in column
        ):
            raise self._invalid("Invalid occurrence transform values.")
        actual = tuple(tuple(float(native[j][i]) for j in range(4)) for i in range(4))
        if any(
            not math.isclose(actual[i][j], matrix[i][j], abs_tol=1e-8, rel_tol=1e-9)
            for i in range(4)
            for j in range(4)
        ):
            raise self._invalid("Native occurrence placement differs from request.")
        return actual

    def _declare_parameters(self, model: ModelIR) -> None:
        if any(
            isinstance(obj, (ComponentIR, OccurrenceIR, PlacementIR))
            for obj in model.objects
        ):
            self._validate_owner_plans(model)
        elif len(model.objects) == 1 and isinstance(model.objects[0], SketchIR):
            sketch = model.objects[0]
            if isinstance(sketch.plane, Face):
                raise ForgeError(
                    "PARAMETRIC_FACE_SKETCH_DEFERRED",
                    "Standalone parameterized face sketches need a later proof.",
                    "backend_translation",
                )
            datum = (
                plan_extrusion_datum(sketch.plane)
                if isinstance(sketch.plane, Reference)
                and sketch.plane.is_extrusion_datum
                else None
            )
            self._sketch_translator.translate(sketch, datum=datum)
        else:
            self._shape_translator.plan_model(model)
        commands = translate_parameters(model.parameters)
        session = self._require_session()
        for command in commands:
            self._last_commands += (command,)
            observed = self._payload(session.call("execute", command.to_dict()))
            value = observed.get("value")
            if (
                observed.get("name") != command.name
                or observed.get("unit") != command.unit
                or isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isclose(value, command.expected_value, abs_tol=1e-8)
            ):
                raise self._invalid("Native parameter differs from authored intent.")

    def _apply_parameter_edits(self, model: ModelIR) -> None:
        """Apply validated final edits; a failed rebuild invalidates this session."""
        if not model.parameter_edits:
            return
        try:
            session = self._require_session()
            for edit, expected in zip(
                model.parameter_edits, model.parameter_edit_values, strict=True
            ):
                command = translate_parameter_edit(edit, model.parameters)
                self._last_commands += (command,)
                observed = self._payload(session.call("execute", command.to_dict()))
                changed = observed.get("changed")
                if (
                    observed.get("errors") != []
                    or not isinstance(changed, dict)
                    or set(changed) != {name for name, _ in expected}
                    or any(
                        type(changed[name]) not in (int, float)
                        or not math.isclose(
                            changed[name], value, rel_tol=1e-8, abs_tol=1e-8
                        )
                        for name, value in expected
                    )
                ):
                    raise ForgeError(
                        "BACKEND_PARAMETER_EDIT_FAILED",
                        f"Native parameter edit failed: {observed!r}.",
                        "backend_execution",
                    )
        except Exception:
            self._parameter_edit_failed = True
            raise

    def _configuration_call(self, command: ConfigurationCommand) -> dict[str, Any]:
        self._last_commands += (command,)
        return self._payload(self._require_session().call("execute", command.to_dict()))

    def _execute_solids(
        self,
        model: ModelIR,
        *,
        configuration_names: dict[int, tuple[int, str]] | None = None,
        owner: ComponentIR | None = None,
        native_owner: int | None = None,
        switch: SuppressionSwitchIR | None = None,
    ) -> tuple[tuple[str, ...], tuple[int, ...], tuple[int, ...]]:
        """Execute one local solid plan using existing body identity binding."""
        session = self._require_session()
        plan, roots = self._shape_translator.plan_model(
            model, owner=owner, switch=switch
        )
        self._shell_faces.clear()
        if self._component_feature_names is not None:
            self._component_feature_names.clear()
        execution: BodyExecution[str, str] = BodyExecution()
        sketches: list[int] = []
        features: list[int] = []
        suppressed_features: list[int] = []
        required: dict[int, tuple[NamedPick, ...]] = {}
        named_observed: dict[int, dict[NamedPick, ObservedPick]] = {}
        operation_required = {
            source
            for step in plan
            for source in step.operation_sources
            if source is not None
        }
        operation_required.update(
            operand
            for step in plan
            for pair in step.face_pairs
            if pair is not None
            for operand in pair
            if isinstance(operand, int)
        )
        operation_faces: dict[int, frozenset[str]] = {}
        join_required: dict[int, list[JoinEdgePlan]] = {}
        join_observed: dict[JoinEdgePlan, tuple[str, str | None]] = {}
        for step in plan:
            for request in step.join_edges:
                if request is not None:
                    for join in request.joins:
                        requests = join_required.setdefault(join, [])
                        if request not in requests:
                            requests.append(request)
        for step in plan:
            if step.named_source is not None:
                current = required.get(step.named_source, ())
                required[step.named_source] = tuple(
                    dict.fromkeys((*current, *step.named_picks))
                )
        for index, step in enumerate(plan):
            source_bindings: dict[str, str] = {}
            source_sketch: int | None = None
            target = execution.operand(step.target)
            tool = execution.operand(step.tool)
            live = execution.live
            command = step.command.bind(target, tool)
            if isinstance(command, RenameBodyCommand) and native_owner is not None:
                command = replace(
                    command,
                    name=self._available_body_name(command.name, target, live),
                )
            join_requests = join_required.get(index, [])
            if join_requests:
                if (
                    not isinstance(command, CombineCommand)
                    or command.operation != "join"
                    or target is None
                    or tool is None
                ):
                    raise self._invalid("Missing independent join operands.")
                target_faces = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                tool_faces = self._payload(
                    session.call(
                        "execute", {"command": "model.faces", "params": {"body": tool}}
                    )
                )["faces"]
                for request in join_requests:
                    join_observed[request] = observe_join_inputs(
                        target_faces,
                        tool_faces,
                        request.faces[0],
                        request.faces[1],
                        join_observed.get(request),
                        select_tool=index == request.join,
                    )
            if step.attachment is not None:
                if not isinstance(command, AlignCommand) or target is None:
                    raise self._invalid("Expected one native attachment.")
                support = execution.operand(step.attachment.support)
                if support is None or support == target:
                    raise self._invalid("Expected a distinct live attachment support.")
                child_face = self._resolve_face(step.attachment.child_face, target)
                support_face = self._resolve_face(step.attachment.target_face, support)
                if (
                    not child_face.exact
                    or not support_face.exact
                    or child_face.name is None
                    or support_face.name is None
                ):
                    raise ForgeError(
                        "BACKEND_UNSUPPORTED_OPERATION",
                        "Native attachment requires exact named faces.",
                        "backend_execution",
                    )
                command = command.bind_frames(
                    child_face.name, support, support_face.name
                )
            if step.plastic_face is not None:
                if not isinstance(command, PlasticCommand) or target is None:
                    raise self._invalid("Expected one attached native boss.")
                command = self._bind_plastic_floor(step.plastic_face, target, command)
            if step.hole_face is not None:
                if not isinstance(command, HoleCommand) or target is None:
                    raise self._invalid("Expected one attached native hole.")
                hole_support = self._resolve_face(step.hole_face, target)
                sketch_id, point = self._create_hole_point(
                    hole_support, command, f"HolePoint{index + 1}"
                )
                sketches.append(sketch_id)
                command = command.bind_point(sketch_id, point)
            elif isinstance(command, HoleCommand) and command.direction is None:
                if target is None:
                    raise self._invalid("Missing absolute hole receiver.")
                self._validate_hole_entry(target, command)
            if step.sheet is not None:
                if not isinstance(command, SheetFlangeCommand):
                    raise self._invalid("Expected a sheet flange command.")
                rule = step.sheet.rule
                existing = self._payload(
                    session.call("execute", {"command": "sheet.rules", "params": {}})
                )
                if native_owner is not None:
                    rule = allocate_component_sheet_rule(rule, existing, native_owner)
                    command = replace(command, rule=rule.name)
                validate_new_sheet_rule(rule, existing)
                self._last_commands += (rule,)
                response = self._payload(session.call("execute", rule.to_dict()))
                validate_sheet_rule(rule, response)
                chain = step.sheet.sketch.open_chain
                sketch_id, boundaries, _, _ = self._create_sketch(
                    step.sheet.sketch, require_single_profile=chain is None
                )
                sketches.append(sketch_id)
                sheet_curves: tuple[str, ...] = ()
                if chain is not None:
                    if len(boundaries) != 1 or len(boundaries[0]) != len(
                        chain.segments
                    ):
                        raise self._invalid("Invalid observed open chain.")
                    sheet_curves = boundaries[0]
                command = command.bind_sketch(sketch_id, sheet_curves)
            if step.sheet_continuation_sketch is not None:
                sketch = step.sheet_continuation_sketch
                if (
                    not isinstance(command, (SheetFoldCommand, SheetPathFlangeCommand))
                    or target is None
                    or sketch.open_chain is None
                ):
                    raise self._invalid("Expected one observed sheet continuation.")
                sketch_id, boundaries, _, _ = self._create_sketch(sketch)
                if len(boundaries) != 1 or len(boundaries[0]) != len(
                    sketch.open_chain.segments
                ):
                    raise self._invalid("Invalid observed sheet continuation curves.")
                sketches.append(sketch_id)
                if isinstance(command, SheetFoldCommand):
                    if len(boundaries[0]) != 1:
                        raise self._invalid(
                            "Expected one observed straight fold curve."
                        )
                    command = command.bind_sketch(sketch_id, boundaries[0][0])
                else:
                    command = command.bind_sketch(sketch_id, boundaries[0])
            if step.extrusion is not None:
                if not isinstance(command, ExtrudeCommand):
                    raise self._invalid("Expected an extrusion command.")
                sketch = step.extrusion.sketch
                face = None
                if isinstance(sketch.plane, Face):
                    if target is None:
                        raise self._invalid("Missing observed face support body.")
                    face = self._resolve_face(sketch.plane, target)
                datum = step.extrusion.datum
                if datum is not None and datum.support is not None:
                    if target is None:
                        raise self._invalid("Missing observed datum support body.")
                    datum_face = self._resolve_face(datum.support, target)
                    datum.validate_support(datum_face)
                    if datum.attach_face:
                        face = datum_face
                sketch_id, curves, normal_sign, selected = self._create_sketch(
                    sketch,
                    face,
                    step.extrusion.pattern_selection,
                    source_bindings if index in required else None,
                    datum=datum,
                )
                source_sketch = sketch_id
                if command.through_all and normal_sign < 0:
                    command = replace(command, direction="positive")
                sketches.append(sketch_id)
                command = command.bind_sketch(
                    sketch_id,
                    selected or tuple(curves[i] for i in step.extrusion.selected),
                )
            if step.revolution is not None:
                if not isinstance(command, RevolveCommand):
                    raise self._invalid("Expected a revolve command.")
                sketch_id, _, _, _ = self._create_sketch(
                    step.revolution.sketch, require_single_profile=True
                )
                sketches.append(sketch_id)
                command = command.bind_sketch(sketch_id)
            if step.loft is not None:
                if not isinstance(command, LoftCommand):
                    raise self._invalid("Expected a loft command.")
                section_ids = []
                for section in step.loft.sections:
                    sketch_id, _, _, _ = self._create_sketch(
                        section, require_single_profile=True
                    )
                    section_ids.append(sketch_id)
                    sketches.append(sketch_id)
                command = command.bind_sections((section_ids[0], section_ids[1]))
            if isinstance(command, PatternCommand) and command.feature_sources:
                command = command.bind_features(
                    tuple(execution.feature(index) for index in command.feature_sources)
                )
            if step.pattern_path is not None:
                if not isinstance(command, PatternCommand):
                    raise self._invalid("Expected path pattern command.")
                path_id, boundaries, _, _ = self._create_sketch(step.pattern_path)
                if len(boundaries) != 1:
                    raise self._invalid("Expected one native path contour.")
                sketches.append(path_id)
                command = command.bind_path(path_id, boundaries[0])
            if (
                isinstance(command, EdgeModifierCommand)
                and command.selection.kind != "points"
            ):
                edges = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.edges", "params": {"body": target}},
                    )
                )
                faces = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                selected_edges: list[int] = []
                for member, picks, operation, pair, join_edge in zip(
                    command.selection.constituents(),
                    step.named_groups,
                    step.operation_sources,
                    step.face_pairs,
                    step.join_edges or (None,) * len(step.named_groups),
                    strict=True,
                ):
                    if join_edge is not None:
                        joined = validate_join_result(
                            join_observed[join_edge], edges["edges"], faces["faces"]
                        )
                        if joined is None:
                            raise self._invalid("Missing observed join edge.")
                        indices: tuple[int, ...] = (joined,)
                    elif member.kind == "pair" and any(
                        face not in CARDINAL_FACES for face in member.faces
                    ):
                        if target is None or step.edge_owner is None:
                            raise self._invalid("Missing shell edge receiver.")
                        selected_names: list[str] = []
                        for selector in member.faces:
                            face = self._select_face(
                                Face(step.edge_owner, selector), target, faces
                            )
                            if not face.exact or face.name is None:
                                raise self._invalid("Expected an exact shell face.")
                            selected_names.append(face.name)
                        indices = select_provenance_edges(
                            frozenset((selected_names[0],)),
                            frozenset((selected_names[1],)),
                            edges["edges"],
                            faces["faces"],
                        )
                        if len(indices) != 1:
                            raise self._invalid("Expected one exact shell edge.")
                    elif pair is not None:
                        profile_observations = (
                            named_observed[step.named_source]
                            if step.named_source is not None
                            else {}
                        )
                        first, second = (
                            operation_faces[operand]
                            if isinstance(operand, int)
                            else profile_faces(operand, profile_observations)
                            for operand in pair
                        )
                        indices = select_provenance_edges(
                            first, second, edges["edges"], faces["faces"]
                        )
                    elif operation is not None:
                        indices = select_operation_edges(
                            member,
                            operation_faces[operation],
                            edges["edges"],
                            faces["faces"],
                        )
                    elif picks:
                        assert step.named_source is not None
                        indices = bind_named_edges(
                            picks,
                            named_observed[step.named_source],
                            edges["edges"],
                            faces["faces"],
                            step.named_transforms,
                        )
                    else:
                        indices = select_edges(member, edges["edges"], faces["faces"])
                    selected_edges.extend(indices)
                command = command.bind_edges(tuple(dict.fromkeys(selected_edges)))
            shell_before = None
            if isinstance(command, ShellCommand):
                if target is None:
                    raise self._invalid("Missing shell target.")
                response = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                openings = [
                    select_face(reference, target, response)
                    for reference in command.openings
                ]
                names: list[str] = []
                for opening in openings:
                    if not opening.exact or not opening.name:
                        raise self._invalid("Shell requires exact native face names.")
                    names.append(opening.name)
                command = command.bind_faces(tuple(names))
                shell_before = response
            if isinstance(command, EdgeModifierCommand) and command.name is not None:
                command = replace(
                    command, name=self._physical_feature_name(command.name)
                )
            before_faces = None
            if index in operation_required:
                before_faces = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
            perforation_before = None
            if isinstance(command, SheetPerforateCommand):
                if target is None:
                    raise self._invalid("Missing perforation target.")
                perforation_before = self._payload(
                    session.call(
                        "execute",
                        {
                            "command": "sheet.flat_pattern",
                            "params": {"body": target, "summary": True},
                        },
                    )
                )
            suppressed_transition = None
            if step.initially_suppressed:
                if not step.sheet_receiver or not isinstance(command, ExtrudeCommand):
                    raise self._invalid("Expected an optional direct sheet cut.")
                optional_name = self._physical_feature_name(
                    f"CBPF Optional Cut {command.sketch}"
                )
                response, suppressed_transition = record_suppressed_extrusion(
                    command, optional_name, self._configuration_call, self.measure
                )
            else:
                self._last_commands += (command,)
                response = self._payload(session.call("execute", command.to_dict()))
            shell_observation: tuple[int, ShellFaceNames] | None = None
            generated_observation: frozenset[str] | None = None
            named_binding: tuple[int, str] | None = None
            configuration_key: int | None = None
            operation_features: list[int] = []
            if step.shell is not None and shell_before is not None:
                identity = feature_identity(
                    response, "Missing native shell feature identity."
                )
                if target is None:
                    raise self._invalid("Missing native shell feature identity.")
                shell_after = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )
                shell_observation = (
                    id(step.shell),
                    observe_shell_faces(
                        step.shell, target, shell_before, shell_after, identity
                    ),
                )
            if before_faces is not None:
                identity = feature_identity(
                    response, "Missing named native operation identity."
                )
                after_faces = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                generated_observation = generated_faces(
                    before_faces, after_faces, identity
                )
            if (
                step.named_feature is not None
                or step.pattern_source
                or step.feature_target is not None
            ):
                identity = feature_identity(
                    response, "Missing named native feature identity."
                )
                if (
                    isinstance(command, (ConeCommand, CylinderCommand))
                    and command.operation == "cut"
                    and step.pattern_source
                    and step.named_feature is None
                    and step.feature_target is None
                    and not step.feature_suppressed
                    and not step.initially_suppressed
                    and not step.sheet_receiver
                    and owner is None
                    and native_owner is None
                    and configuration_names is None
                ):
                    # Native FeatureResult already identifies the created cut.
                    name = response.get("name")
                else:
                    observed = self._payload(
                        session.call(
                            "execute",
                            {
                                "command": "timeline.inspect",
                                "params": {"feature": identity},
                            },
                        )
                    )
                    name = observed.get("name")
                if not isinstance(name, str) or not name:
                    raise self._invalid("Missing observed feature name.")
                named_binding = (identity, name)
                if configuration_names is not None and step.feature_target is not None:
                    configuration_key = id(step.feature_target)
                    if configuration_key in configuration_names:
                        raise self._invalid("Repeated authored feature realization.")
                if (
                    step.extrusion is None
                    and step.revolution is None
                    and step.loft is None
                ):
                    operation_features.append(identity)
            if (
                step.extrusion is not None
                or step.revolution is not None
                or step.loft is not None
            ):
                operation_features.append(
                    feature_identity(response, "Invalid sketch-based feature identity.")
                )
            dependent = None
            if (
                isinstance(command, RemoveCommand)
                and index > 0
                and isinstance(plan[index - 1].command, MirrorCommand)
                and plan[index - 1].target == step.target
            ):
                # Removal may rebuild only the immediately preceding mirror.
                dependent = execution.operand(index - 1)
            transition = suppressed_transition or validate_transition(
                command,
                response,
                target=target,
                tool=tool,
                live=live,
                completed=self._completed_body_names,
                expected_name=step.expected_name,
                native_owner=native_owner,
                dependent=dependent,
                named_feature=step.named_feature is not None,
                join_required=bool(join_requests),
                sheet_history=step.sheet_receiver,
            )
            identities = transition.identities
            if isinstance(command, SheetPerforateCommand):
                if perforation_before is None or transition.feature is None:
                    raise self._invalid("Missing perforation transition evidence.")
                perforation_after = self._payload(
                    session.call(
                        "execute",
                        {
                            "command": "sheet.flat_pattern",
                            "params": {"body": target, "summary": True},
                        },
                    )
                )
                validate_sheet_perforation(
                    command, transition.feature, perforation_before, perforation_after
                )
            if transition.owner_check is not None:
                assert native_owner is not None
                self._verify_native_body_owner(native_owner, transition.owner_check)
            if join_requests:
                current_faces = self._payload(
                    session.call(
                        "execute",
                        {"command": "model.faces", "params": {"body": target}},
                    )
                )["faces"]
                current_edges: list[dict[str, Any]] = []
                if any(
                    join_observed[request][1] is not None for request in join_requests
                ):
                    current_edges = self._payload(
                        session.call(
                            "execute",
                            {"command": "model.edges", "params": {"body": target}},
                        )
                    )["edges"]
                for request in join_requests:
                    validate_join_result(
                        join_observed[request], current_edges, current_faces
                    )
            if transition.feature is not None:
                operation_features.append(transition.feature)
            execution.record(
                identities,
                consumed=transition.consumed,
                feature=None if named_binding is None else named_binding[1],
            )
            if shell_observation is not None:
                shell_id, shell_names = shell_observation
                self._shell_faces[shell_id] = shell_names
            if generated_observation is not None:
                operation_faces[index] = generated_observation
            if named_binding is not None:
                if step.feature_suppressed:
                    suppressed_features.append(named_binding[0])
                if configuration_key is not None:
                    assert configuration_names is not None
                    configuration_names[configuration_key] = named_binding
            features.extend(operation_features)
            if step.material is not None or step.appearance is not None:
                if len(identities) != 1:
                    raise self._invalid("Presentation requires one observed body.")
                apply_presentation(
                    self._presentation_call,
                    identities[0],
                    step.material,
                    step.appearance,
                )
            if index in required:
                if source_sketch is None or len(identities) != 1:
                    raise self._invalid("Missing named extrusion source identity.")
                name = identities[0]
                sketch_data = self._payload(
                    session.call(
                        "execute",
                        {
                            "command": "sketch.inspect",
                            "params": {"sketch": source_sketch},
                        },
                    )
                )
                edge_data = self._payload(
                    session.call(
                        "execute", {"command": "model.edges", "params": {"body": name}}
                    )
                )
                face_data = self._payload(
                    session.call(
                        "execute", {"command": "model.faces", "params": {"body": name}}
                    )
                )
                named_observed[index] = observe_named_edges(
                    required[index],
                    source_bindings,
                    sketch_data,
                    edge_data["edges"],
                    face_data["faces"],
                )
        bodies = execution.final(tuple(roots))
        if native_owner is not None and any(step.sheet is not None for step in plan):
            for body in bodies:
                self._verify_native_body_owner(native_owner, body)
        for identity in suppressed_features:
            suppressed = self._configuration_call(
                ConfigurationCommand(
                    "timeline.suppress", {"feature": identity, "suppressed": True}
                )
            )
            if (
                suppressed.get("feature") != identity
                or suppressed.get("suppressed") is not True
                or suppressed.get("failing")
            ):
                raise ForgeError(
                    "BACKEND_CONFIGURATION_FAILED",
                    "Initial feature suppression failed or broke a dependency.",
                    "backend_execution",
                    details={"response": suppressed},
                )
        return bodies, tuple(sketches), tuple(features)

    def _execute_sketch(self, sketch: SketchIR, execution_id: str) -> Design:
        bodies: tuple[str, ...] = ()
        features: tuple[int, ...] = ()
        sketches: tuple[int, ...] = ()
        face = None
        if isinstance(sketch.plane, Face):
            bodies, sketches, features = self._execute_solids(
                ModelIR((sketch.plane.owner,))
            )
            if len(bodies) != 1:
                raise self._invalid("Expected one native support body.")
            face = self._resolve_face(sketch.plane, bodies[0])
        identity, _, _, _ = self._create_sketch(sketch, face)
        return Design(
            execution_id,
            "solidcraft",
            bodies,
            self._connector.simulated,
            (*sketches, identity),
            features,
        )

    def _resolve_face(self, reference: Face, body: str) -> NativeFace:
        """Resolve a face on an already observed, live owner-local body."""
        response = self._payload(
            self._require_session().call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        return self._select_face(reference, body, response)

    def _select_face(
        self, reference: Face, body: str, response: dict[str, Any]
    ) -> NativeFace:
        """Reuse the current native topology when binding a face pair."""
        name = (
            None
            if reference.selector in CARDINAL_FACES
            else shell_face_name(reference, self._shell_faces)
        )
        return select_face(reference, body, response, exact_name=name)

    def _bind_plastic_floor(
        self, reference: Face, body: str, command: PlasticCommand
    ) -> PlasticCommand:
        """Bind the requested owner XY point to exact coplanar shell descendants."""
        session = self._require_session()
        topology = self._payload(
            session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        name = shell_face_name(reference, self._shell_faces)
        candidates = shell_descendants(reference, body, topology, name)
        height = candidates[0].point[2]
        if any(
            not math.isclose(face.point[2], height, abs_tol=1e-6, rel_tol=0)
            for face in candidates
        ):
            raise self._invalid("Shell floor descendants are not coplanar.")
        x, y, _ = command.position
        point = (x, y, height)
        picks = self._payload(
            session.call(
                "execute",
                {
                    "command": "view.pick",
                    "params": {
                        "rays": entry_rays(point, topology),
                        "bodies": [body],
                        "clouds": False,
                    },
                },
            )
        )
        selected = validate_entry(body, point, picks, topology)
        if selected not in {face.index for face in candidates}:
            raise ForgeError(
                "INVALID_PLASTIC_SUPPORT",
                "Boss point does not lie on the exact shell inner bottom.",
                "backend_execution",
            )
        return replace(command, position=point)

    def _validate_hole_entry(self, body: str, hole: HoleCommand) -> None:
        """Observe actual entry membership without freezing native expressions."""
        session = self._require_session()
        coordinates: list[float] = []
        for coordinate in hole.position:
            if isinstance(coordinate, str):
                evaluated = self._payload(
                    session.call(
                        "execute",
                        {
                            "command": "expr.evaluate",
                            "params": {"expression": coordinate, "kind": "length"},
                        },
                    )
                )
                value = evaluated.get("value")
                if evaluated.get("ok") is not True or evaluated.get("kind") != "length":
                    raise self._invalid("Cannot evaluate native entry expression.")
            else:
                value = coordinate
            if (
                not isinstance(value, (int, float))
                or isinstance(value, bool)
                or not math.isfinite(value)
            ):
                raise self._invalid("Invalid evaluated entry coordinate.")
            coordinates.append(float(value))
        point = (coordinates[0], coordinates[1], coordinates[2])
        topology = self._payload(
            session.call(
                "execute", {"command": "model.faces", "params": {"body": body}}
            )
        )
        picks = self._payload(
            session.call(
                "execute",
                {
                    "command": "view.pick",
                    "params": {
                        "rays": entry_rays(point, topology),
                        "bodies": [body],
                        "clouds": False,
                    },
                },
            )
        )
        validate_entry(body, point, picks, topology)

    def _available_body_name(
        self, authored: str, target: str | None, live: Set[str]
    ) -> str:
        # Explicit rename has no safe creation fallback. Choose a free physical
        # label; keep the authored name and all subsequent references in the IR.
        used = {
            name.casefold()
            for name in self._completed_body_names.union(live)
            if name != target
        }
        physical = authored
        number = 2
        while physical.casefold() in used:
            suffix = f" ({number})"
            physical = authored[: 128 - len(suffix)].rstrip() + suffix
            number += 1
        return physical

    def _verify_assembly_ownership(
        self,
        components: list[ComponentResult],
        copies: list[OccurrenceResult],
    ) -> None:
        snapshot = self._payload(
            self._require_session().call(
                "execute", {"command": "component.list", "params": {}}
            )
        )
        verify_assembly_ownership(snapshot, components, copies)

    def _verify_native_body_owner(self, owner: int, body: str) -> None:
        # A fallback name is valid only when SolidCraft reports the new body
        # in the actual active definition, not an unrelated occurrence.
        result = self._payload(
            self._require_session().call(
                "execute", {"command": "component.list", "params": {}}
            )
        )
        verify_body_owner(result, owner, body)

    def _physical_feature_name(self, authored: str) -> str:
        """Reserve a native label without changing owner-local authored intent."""
        names = self._component_feature_names
        if names is None:
            return authored
        # The document has a global native timeline namespace. Refresh at
        # each owner group, and on a collision to include intervening defaults.
        if not names or authored.casefold() in names:
            timeline = self._payload(
                self._require_session().call(
                    "execute",
                    {
                        "command": "document.inspect",
                        "params": {
                            "timeline": "summary",
                            "bodies": False,
                            "measure": False,
                            "sketch_counts": False,
                        },
                    },
                )
            ).get("timeline")
            if not isinstance(timeline, list):
                raise self._invalid("Missing native feature namespace.")
            for entry in timeline:
                if not isinstance(entry, dict) or not isinstance(
                    entry.get("name"), str
                ):
                    raise self._invalid("Invalid native feature name.")
                names.add(entry["name"].casefold())
        physical = authored
        number = 2
        while physical.casefold() in names:
            suffix = f" ({number})"
            physical = authored[: 128 - len(suffix)].rstrip() + suffix
            number += 1
        names.add(physical.casefold())
        return physical

    def _create_hole_point(
        self, face: NativeFace, hole: HoleCommand, name: str
    ) -> tuple[int, str]:
        session = self._require_session()
        name = self._physical_feature_name(name)
        create = SketchCreateCommand(
            name,
            {"face": list(face.point), "body": face.body, "index": face.index},
            project_edges=False,
        )
        self._last_commands += (create,)
        created = self._payload(session.call("execute", create.to_dict()))
        identity = created.get("sketch")
        if (
            type(identity) is not int
            or identity < 0
            or created.get("name") != name
            or created.get("attachment") != "exact_face"
        ):
            raise self._invalid("Expected exact native hole support.")
        x, y, _ = hole.position
        point_command = HolePointCommand((x, y))
        self._last_commands += (point_command,)
        response = self._payload(session.call("execute", point_command.to_dict()))
        point = response.get("point")
        if not isinstance(point, str) or not point or not response["sketch"]["solved"]:
            raise self._invalid("Missing solved native hole point.")
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            fixed = SketchFixPointsCommand((point,))
            self._last_commands += (fixed,)
            constrained = self._payload(session.call("execute", fixed.to_dict()))
            if constrained.get("sketch", {}).get("solved") is not True:
                raise self._invalid("Hole point constraint did not solve.")
        finish = SketchFinishCommand()
        self._last_commands += (finish,)
        finished = self._payload(session.call("execute", finish.to_dict()))
        if finished.get("sketch") != identity or finished.get("profiles") != 0:
            raise self._invalid("Expected a finished point-only sketch.")
        return identity, point

    def _create_sketch(
        self,
        sketch: SketchIR,
        face: NativeFace | None = None,
        selection: PatternProfileSelectionIR | None = None,
        named_bindings: dict[str, str] | None = None,
        *,
        datum: CardinalDatumPlan | None = None,
        require_single_profile: bool = False,
    ) -> tuple[int, tuple[tuple[str, ...], ...], float, tuple[tuple[str, ...], ...]]:
        session = self._require_session()
        if (
            datum is None
            and isinstance(sketch.plane, Reference)
            and sketch.plane.is_extrusion_datum
        ):
            datum = plan_extrusion_datum(sketch.plane)
        commands = self._sketch_translator.translate(sketch, face, datum)
        create, finish = commands[0], commands[-1]
        if not isinstance(create, SketchCreateCommand):
            raise self._invalid("Expected a sketch creation command.")
        physical_name = self._physical_feature_name(create.name)
        create = replace(create, name=physical_name)
        self._last_commands += (create,)
        created = self._payload(session.call("execute", create.to_dict()))
        identity = created.get("sketch")
        if (
            type(identity) is not int
            or identity < 0
            or created.get("name") != physical_name
        ):
            raise self._invalid("Invalid sketch identity or name.")
        if face is not None and created.get("attachment") != "exact_face":
            raise self._invalid("Native sketch did not attach to exact face history.")
        curves: set[str] = set()
        boundaries: list[list[str]] = []
        bindings: dict[str, str] = {}
        verify_curves = sketch.open_chain is not None
        patterns: list[tuple[str, ...]] = []
        construction: set[str] = set()
        constrained_curves: set[str] = set()
        text_link: str | None = None
        text_command: SketchTextCommand | None = None
        for command in commands[1:-1]:
            if isinstance(command, SketchPatternCommand):
                pattern_curves = self._execute_sketch_pattern(
                    command, boundaries, patterns, curves, construction, identity
                )
                patterns.append(pattern_curves)
                verify_curves = True
                continue
            if not isinstance(command, SketchEntityCommand):
                raise self._invalid("Expected a sketch entity command.")
            if not command.continues_boundary:
                bindings = {}
                boundaries.append([])
            elif not boundaries:
                raise self._invalid("Missing preceding sketch boundary.")
            else:
                verify_curves = True
            try:
                command = command.bind_curves(bindings)
            except KeyError as error:
                raise self._invalid("Missing observed sketch curve.") from error
            self._last_commands += (command,)
            result = self._payload(session.call("execute", command.to_dict()))
            ids = result.get("curves")
            if isinstance(command, SketchTextCommand):
                text_link, observed = observe_text(result)
                text_command = command
                curves.update(observed)
                verify_curves = True
                continue
            expected = command.curve_count
            if (
                not isinstance(ids, list)
                or len(ids) != expected
                or not all(isinstance(item, str) and item for item in ids)
                or len(set(ids)) != expected
                or (curves | construction).intersection(ids)
            ):
                raise self._invalid("Invalid or reused sketch curve identities.")
            created_entities = result.get("created")
            if command.construction_keys or (
                command.observes_created_curves and isinstance(created_entities, dict)
            ):
                auxiliaries = [result.get(key) for key in command.construction_keys]
                if (
                    not all(isinstance(item, str) and item for item in auxiliaries)
                    or len(set(auxiliaries)) != len(auxiliaries)
                    or (curves | construction | set(ids)).intersection(auxiliaries)
                ):
                    raise self._invalid("Invalid auxiliary sketch curve identities.")
                added_curves = (
                    created_entities.get("curves")
                    if isinstance(created_entities, dict)
                    else None
                )
                if (
                    not isinstance(added_curves, list)
                    or not all(isinstance(item, str) and item for item in added_curves)
                    or len(set(added_curves)) != len(added_curves)
                    or not set(ids).union(auxiliaries).issubset(added_curves)
                    or (curves | construction).intersection(added_curves)
                ):
                    raise self._invalid("Invalid native sketch creation evidence.")
                # Native creators can add auxiliary curves. Accept only actual
                # returned identities and independently inspect construction.
                added_construction = set(added_curves) - set(ids)
                construction.update(added_construction)
                verify_curves = verify_curves or bool(added_construction)
            curves.update(ids)
            fixed = command.fixed_points(ids)
            if fixed:
                constraint = SketchFixPointsCommand(fixed)
                self._last_commands += (constraint,)
                constrained = self._payload(
                    session.call("execute", constraint.to_dict())
                )
                if constrained.get("sketch", {}).get("solved") is not True:
                    raise self._invalid(
                        "Native authored vertex constraint did not solve."
                    )
            try:
                constraints = command.finishing_constraints(result)
            except ValueError as error:
                raise self._invalid(str(error)) from error
            for finishing in constraints:
                self._last_commands += (finishing,)
                constrained = self._payload(
                    session.call("execute", finishing.to_dict())
                )
                if constrained.get("sketch", {}).get("solved") is not True:
                    raise self._invalid(
                        "Native profile dimension constraint did not solve."
                    )
                if isinstance(finishing, SketchSlotAngleCommand):
                    # An angular dimension against the sketch X axis creates
                    # native construction geometry. Observe its identity now,
                    # before patterns consume the authored boundary.
                    inspected = self._payload(
                        session.call(
                            "execute",
                            {
                                "command": "sketch.inspect",
                                "params": {"sketch": identity},
                            },
                        )
                    )
                    observed_normal = {
                        curve["id"]
                        for curve in inspected["curves"]
                        if not curve.get("construction", False)
                    }
                    observed_auxiliary = {
                        curve["id"]
                        for curve in inspected["curves"]
                        if curve.get("construction", False)
                    }
                    if (
                        observed_normal != curves - construction
                        or not construction <= observed_auxiliary
                        or len(observed_auxiliary - construction) != 1
                    ):
                        raise self._invalid(
                            "Unexpected angular dimension construction geometry."
                        )
                    construction.update(observed_auxiliary)
            if constraints:
                constrained_curves.update(ids)
                verify_curves = True
            boundary = boundaries[-1]
            if command.insert_before is not None:
                verify_curves = True
                index = boundary.index(bindings[command.insert_before])
                boundary[index:index] = ids
            else:
                boundary.extend(ids)
            names = command.semantic_names
            if names:
                if len(names) != expected or set(names).intersection(bindings):
                    raise self._invalid("Invalid semantic curve binding.")
                bindings.update(zip(names, ids, strict=True))
                if named_bindings is not None:
                    if set(names).intersection(named_bindings):
                        raise self._invalid("Ambiguous named contour binding.")
                    named_bindings.update(zip(names, ids, strict=True))
                self._logger.info(
                    "Sketch %s contour %s bindings: %s",
                    identity,
                    len(boundaries) - 1,
                    bindings,
                )
        self._last_commands += (finish,)
        finished = self._payload(session.call("execute", finish.to_dict()))
        profiles = finished.get("profiles")
        if (
            finished.get("sketch") != identity
            or type(profiles) is not int
            or profiles < 0
        ):
            raise self._invalid("Invalid finished sketch identity or profiles.")
        if sketch.open_chain is not None and profiles != 0:
            raise self._invalid("Open chain unexpectedly produced a closed profile.")
        if require_single_profile and profiles != 1:
            raise self._invalid("Expected exactly one native closed profile.")
        normal_sign = 1.0
        if face is not None or datum is not None or verify_curves:
            inspected = self._payload(
                session.call(
                    "execute",
                    {"command": "sketch.inspect", "params": {"sketch": identity}},
                )
            )
            if datum is not None:
                datum.validate_frame(inspected.get("plane"))
            if verify_curves:
                fully_constrained = {
                    curve["id"]
                    for curve in inspected["curves"]
                    if curve.get("fully_constrained", False)
                }
                if not constrained_curves <= fully_constrained:
                    raise self._invalid(
                        "Native authored sketch boundary is not fully constrained."
                    )
                observed = {
                    curve["id"]
                    for curve in inspected["curves"]
                    if not curve.get("construction", False)
                }
                if observed != curves - construction or (
                    not profiles and sketch.open_chain is None
                ):
                    raise self._invalid(
                        "Sketch did not preserve observed normal curve identities."
                    )
                if sketch.patterns or construction:
                    actual_construction = {
                        curve["id"]
                        for curve in inspected["curves"]
                        if curve.get("construction", False)
                    }
                    if actual_construction != construction:
                        raise self._invalid(
                            f"Sketch construction identities differ: expected {sorted(construction)}, "
                            f"observed {sorted(actual_construction)}."
                        )
        if face is not None:
            try:
                plane = inspected["plane"]
                origin = tuple(float(v) for v in plane["origin"])
                x = tuple(float(v) for v in plane["x_dir"])
                y = tuple(float(v) for v in plane["y_dir"])
                if not all(
                    len(v) == 3 and all(math.isfinite(a) for a in v)
                    for v in (origin, x, y)
                ):
                    raise ValueError("Invalid native sketch frame.")
                ox, oy, oz = origin
                xx, xy, xz = x
                yx, yy, yz = y
                normal = cross((xx, xy, xz), (yx, yy, yz))
                normal_sign = dot(normal, face.normal)
                if (
                    not math.isclose(abs(normal_sign), 1, abs_tol=1e-7)
                    or not math.isclose(math.hypot(*x), 1, abs_tol=1e-7)
                    or not math.isclose(math.hypot(*y), 1, abs_tol=1e-7)
                    or abs(dot(sub((ox, oy, oz), face.point), face.normal)) > 1e-6
                    or inspected["id"] != identity
                    or len(inspected["curves"]) != len(curves | construction)
                ):
                    raise ValueError(
                        "Native sketch frame or authored curves differ: "
                        f"origin={origin}, x={x}, y={y}, face={face}, "
                        f"expected_curves={sorted(curves | construction)}, "
                        f"observed_curves={inspected['curves']}."
                    )
            except (KeyError, TypeError, ValueError) as error:
                raise self._invalid(str(error)) from error
        selected: tuple[tuple[str, ...], ...] = ()
        if text_command is not None:
            assert text_link is not None
            selected = text_regions(inspected, text_link, text_command, curves)
        if selection is not None:
            pattern_commands = [
                command
                for command in commands
                if isinstance(command, SketchPatternCommand)
            ]
            grid = pattern_commands[selection.pattern].grid
            instances = patterns[selection.pattern]
            if grid is None:
                raise self._invalid("Missing observed rectangular grid binding.")
            indexed = grid.resolve(instances[0], instances, inspected)
            selected = tuple(
                (indexed[index],) for index in selection.selected_indices(sketch)
            )
            normal_profiles = {
                tuple(profile["curves"])
                for profile in inspected["profiles"]
                if not profile.get("holes")
            }
            if not set(selected) <= normal_profiles:
                raise self._invalid(
                    "Grid selection does not identify exact disk regions."
                )
        return (
            identity,
            tuple(tuple(boundary) for boundary in boundaries),
            normal_sign,
            selected,
        )

    def _execute_sketch_pattern(
        self,
        command: SketchPatternCommand,
        boundaries: list[list[str]],
        patterns: list[tuple[str, ...]],
        curves: set[str],
        construction: set[str],
        sketch_id: int,
    ) -> tuple[str, ...]:
        """Bind actual sources and validate native copy identities."""
        try:
            bound = command.bind_source(boundaries, patterns)
        except (IndexError, ValueError) as error:
            raise self._invalid("Missing observed sketch pattern source.") from error
        self._last_commands += (bound,)
        result = self._payload(self._require_session().call("execute", bound.to_dict()))
        ids = result.get("curves")
        expected = len(bound.entities) * bound.copies
        if (
            not isinstance(ids, list)
            or len(ids) != expected
            or not all(isinstance(item, str) and item for item in ids)
            or len(set(ids)) != expected
            or curves.intersection(ids)
            or result.get("sketch", {}).get("solved") is not True
        ):
            raise self._invalid("Invalid native sketch pattern copies or solve.")
        created = result.get("created")
        if isinstance(created, dict):
            created_ids = created.get("curves")
            if (
                not isinstance(created_ids, list)
                or not all(isinstance(item, str) and item for item in created_ids)
                or len(set(created_ids)) != len(created_ids)
                or not set(ids).issubset(created_ids)
                or (curves | construction).intersection(created_ids)
            ):
                raise self._invalid("Invalid native pattern creation evidence.")
            construction.update(set(created_ids) - set(ids))
        curves.update(ids)
        instances = (*bound.entities, *ids)
        if bound.grid is not None and bound.grid.suppress:
            if len(bound.entities) != 1:
                raise self._invalid("Suppression requires one circle seed.")
            inspected = self._payload(
                self._require_session().call(
                    "execute",
                    {"command": "sketch.inspect", "params": {"sketch": sketch_id}},
                )
            )
            indexed = bound.grid.resolve(bound.entities[0], instances, inspected)
            selected = tuple(indexed[index] for index in bound.grid.suppress)
            if bound.entities[0] in selected:
                raise ForgeError(
                    "PATTERN_SEED_SUPPRESSION_UNSUPPORTED",
                    "Suppressing the original seed affects newly created instances.",
                    "backend_execution",
                )
            toggle = SketchConstructionCommand(selected)
            self._last_commands += (toggle,)
            self._payload(self._require_session().call("execute", toggle.to_dict()))
            construction.update(selected)
        # A mirror result contains only its reflected copies; a repeating
        # pattern result contains the original and the generated copies.
        # This distinction permits mirror-of-mirror without duplicating seeds.
        return tuple(ids) if bound.kind == "sketch.mirror" else instances

    _result_bodies = staticmethod(result_bodies)

    def _require_session(self) -> SolidCraftSession | EmbeddedConnector:
        if not self._active or self._session is None:
            raise ForgeError(
                "BACKEND_NOT_OPEN", "Open the backend first.", "backend_execution"
            )
        if self._parameter_edit_failed:
            raise ForgeError(
                "BACKEND_SESSION_FAILED",
                "Parameter edit failed. Close the invalidated native session.",
                "backend_execution",
            )
        return self._session

    @staticmethod
    def _payload(result: dict[str, Any]) -> dict[str, Any]:
        try:
            for item in result.get("content", []):
                if item.get("type") == "text":
                    value = json.loads(item["text"])
                    if isinstance(value, dict):
                        return value
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise SolidCraftBackend._invalid(str(error)) from error
        raise SolidCraftBackend._invalid("Missing JSON tool result.")

    @staticmethod
    def _measurement(body: dict[str, Any]) -> BodyMeasurement:
        name = body["name"]
        closed = body["closed"]
        volume = float(body["volume_mm3"])
        minimum = tuple(float(v) for v in body["bbox"]["min"])
        maximum = tuple(float(v) for v in body["bbox"]["max"])
        if (
            not isinstance(name, str)
            or not isinstance(closed, bool)
            or len(minimum) != 3
            or len(maximum) != 3
            or not math.isfinite(volume)
            or volume < 0
            or not all(math.isfinite(v) for v in (*minimum, *maximum))
        ):
            raise SolidCraftBackend._invalid("Invalid geometry measurement.")
        return BodyMeasurement(
            name,
            closed,
            volume,
            (minimum[0], minimum[1], minimum[2]),
            (maximum[0], maximum[1], maximum[2]),
        )

    @staticmethod
    def _invalid(message: str) -> ForgeError:
        return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
