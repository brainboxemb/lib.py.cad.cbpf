"""Native SolidCraft backend lifecycle and execution coordination."""

from __future__ import annotations

import base64
import json
import math
from typing import TYPE_CHECKING, Any

from cbpf.backend import Backend, BodyMeasurement, Design, Drawing, ExportSource
from cbpf.backend.solidcraft.commands import Command
from cbpf.backend.solidcraft.configuration import apply_configuration
from cbpf.backend.solidcraft.connector import Connector, SolidCraftConnector
from cbpf.backend.solidcraft.drawing import (
    DrawingCommand,
    NativeDrawing,
    create_native_drawing,
    export_native_drawing,
    inspect_native_drawing,
)
from cbpf.backend.solidcraft.embedded_connector import EmbeddedConnector
from cbpf.backend.solidcraft.executors.assembly import AssemblyExecutor
from cbpf.backend.solidcraft.executors.context import (
    ExecutionContext,
    invalid_response,
    native_payload,
)
from cbpf.backend.solidcraft.executors.parameters import ParameterExecutor
from cbpf.backend.solidcraft.executors.sketch import SketchExecutor
from cbpf.backend.solidcraft.executors.solid import SolidExecutor
from cbpf.backend.solidcraft.presentation import (
    apply_exploded_views,
    presentation_owners,
    validate_existing_material,
)
from cbpf.backend.solidcraft.results import result_bodies
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.translators import ShapeTranslator, SketchTranslator
from cbpf.backend.solidcraft.translators.datum import plan_extrusion_datum
from cbpf.ir.component import (
    ComponentIR,
    JointIR,
    OccurrenceIR,
    OccurrencePatternIR,
    PlacementIR,
)
from cbpf.ir.model import ModelIR
from cbpf.ir.presentation import MaterialIR
from cbpf.ir.shape import Face, Reference
from cbpf.ir.sketch import Shape2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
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
        self._logger = get_logger(__name__)
        self._execution_sequence = 0
        self._context: ExecutionContext | None = None
        self._solid_executor: SolidExecutor | None = None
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
        return self._context.commands if self._context is not None else ()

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
            self._context = ExecutionContext(session, self._logger)
            self._solid_executor = None
            session.open()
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
        session = self._require_session()
        self._clear_drawing_state()
        if isinstance(self._connector, EmbeddedConnector):
            self._execution_sequence += 1
            execution_id = f"embedded-{self._execution_sequence}"
        else:
            from uuid import uuid4

            execution_id = str(uuid4())
        context = ExecutionContext(session, self._logger)
        self._context = context
        sketches = SketchExecutor(context, self._sketch_translator)
        solids = SolidExecutor(context, self._shape_translator, sketches)
        self._solid_executor = solids
        assembly = AssemblyExecutor(
            context, self._shape_translator, solids, self._connector.simulated
        )
        parameters = ParameterExecutor(context)
        self._logger.info("SolidCraft execution %s", execution_id)
        try:
            if (
                len(model.objects) == 1
                and isinstance(model.objects[0], SketchIR)
                and model.objects[0].projections
            ):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Projection requires an earlier independent extrusion root.",
                    "backend_translation",
                )
            self._shape_translator.validate_sheet_scope(model)
            self._validate_materials(model, assembly, context)
            if model.parameters:
                self._validate_parameter_plan(model, assembly)
                parameters.declare(model)
            if len(model.objects) == 1 and isinstance(model.objects[0], SketchIR):
                return self._remember_execution(
                    model,
                    self._execute_sketch(
                        model.objects[0], execution_id, solids, sketches
                    ),
                )
            if len(model.objects) == 1 and isinstance(model.objects[0], Shape2DIR):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Extrude an independent planar profile or use a named Sketch.",
                    "backend_translation",
                )
            names: dict[int, tuple[int, str]] = {}
            if any(
                isinstance(
                    obj,
                    (
                        ComponentIR,
                        OccurrenceIR,
                        OccurrencePatternIR,
                        PlacementIR,
                        JointIR,
                    ),
                )
                for obj in model.objects
            ):
                result = assembly.execute(
                    model,
                    execution_id,
                    configuration_names=names
                    if model.configuration is not None
                    else None,
                    switches=(
                        model.configuration.switches
                        if model.configuration is not None
                        else ()
                    ),
                )
                self._drawing_instances = assembly.instances
                if model.configuration is not None:
                    apply_configuration(
                        model.configuration,
                        model.parameters,
                        names,
                        context.execute,
                    )
                parameters.apply_edits(model)
                apply_exploded_views(
                    context.execute,
                    model.exploded_views,
                    model.active_exploded_view,
                    assembly.instances,
                )
                return self._remember_execution(model, result)
            bodies, sketch_ids, features = solids.execute(
                model,
                configuration_names=names if model.configuration is not None else None,
            )
            if model.configuration is not None:
                apply_configuration(
                    model.configuration,
                    model.parameters,
                    names,
                    context.execute,
                )
            parameters.apply_edits(model)
            return self._remember_execution(
                model,
                Design(
                    execution_id,
                    "solidcraft",
                    bodies,
                    self._connector.simulated,
                    sketch_ids,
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
            if path is not None or not self._connector.supports_memory_export:
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Embedded export requires a host memory export service "
                    "and no physical destination.",
                    "backend_execution",
                )
            connector = self._connector
            if native is not None:
                return export_native_drawing(
                    native,
                    None,
                    kind,
                    self._drawing_call,
                    write=lambda command: connector.export_memory(
                        "execute", command.to_dict(), kind
                    ),
                )
            if render:
                return connector.export_memory(
                    "screenshot",
                    {
                        "view": view,
                        "width": width,
                        "height": height,
                        "grid": grid,
                        "axes": axes,
                    },
                    kind,
                )
            if kind == "sc":
                return connector.export_memory("save", {"overwrite": True}, kind)
            command = DrawingCommand("file.export", {"format": kind, **mesh_options})
            return connector.export_memory("execute", command.to_dict(), kind)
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
        self._require_session()
        assert self._context is not None
        return self._context.measure()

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

    def _validate_materials(
        self, model: ModelIR, assembly: AssemblyExecutor, context: ExecutionContext
    ) -> None:
        """Reject conflicts between material assignments before CAD edits."""
        annotated = tuple(presentation_owners(model))
        if not annotated:
            return
        if len(model.objects) == 1 and isinstance(model.objects[0], SketchIR):
            plane = model.objects[0].plane
            if not isinstance(plane, Face):
                raise ForgeError(
                    "BACKEND_UNSUPPORTED_OPERATION",
                    "Presentation requires an exact observed body.",
                    "backend_translation",
                )
            commands, _ = self._shape_translator.plan_model(ModelIR((plane.owner,)))
            materials = tuple(
                step.material for step in commands if step.material is not None
            )
        else:
            materials = assembly.validate_plans(model)
        declarations = (
            shape.material
            for shape in annotated
            if isinstance(shape, ComponentIR) and shape.material is not None
        )
        definitions: dict[str, MaterialIR] = {}
        for material in (*declarations, *materials):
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
        for material in definitions.values():
            validate_existing_material(context.execute, material)

    def _validate_parameter_plan(
        self, model: ModelIR, assembly: AssemblyExecutor
    ) -> None:
        if any(
            isinstance(
                obj,
                (ComponentIR, OccurrenceIR, OccurrencePatternIR, PlacementIR, JointIR),
            )
            for obj in model.objects
        ):
            assembly.validate_plans(model)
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

    def _execute_sketch(
        self,
        sketch: SketchIR,
        execution_id: str,
        solids: SolidExecutor,
        executor: SketchExecutor,
    ) -> Design:
        bodies: tuple[str, ...] = ()
        features: tuple[int, ...] = ()
        sketches: tuple[int, ...] = ()
        face = None
        if isinstance(sketch.plane, Face):
            bodies, sketches, features = solids.execute(ModelIR((sketch.plane.owner,)))
            if len(bodies) != 1:
                raise self._invalid("Expected one native support body.")
            face = solids.topology.resolve_face(sketch.plane, bodies[0])
        identity, _, _, _ = executor.create(sketch, face)
        return Design(
            execution_id,
            "solidcraft",
            bodies,
            self._connector.simulated,
            (*sketches, identity),
            features,
        )

    _result_bodies = staticmethod(result_bodies)
    _payload = staticmethod(native_payload)
    _invalid = staticmethod(invalid_response)

    def _require_session(self) -> SolidCraftSession | EmbeddedConnector:
        if not self._active or self._session is None:
            raise ForgeError(
                "BACKEND_NOT_OPEN", "Open the backend first.", "backend_execution"
            )
        if self._context is not None and self._context.parameter_edit_failed:
            raise ForgeError(
                "BACKEND_SESSION_FAILED",
                "Parameter edit failed. Close the invalidated native session.",
                "backend_execution",
            )
        return self._session
