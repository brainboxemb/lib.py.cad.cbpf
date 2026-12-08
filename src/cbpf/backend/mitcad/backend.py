"""Bounded Mitcad adapter executing the same neutral authored model."""

import json
import math
from pathlib import Path
from typing import Any
from uuid import uuid4

from cbpf.backend import Backend, BodyMeasurement, ExecutionResult
from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.core.transport import Connector
from cbpf.backend.mitcad.connector import MitcadConnector
from cbpf.backend.mitcad.plan import Plan, half_corner, native_scalar
from cbpf.backend.mitcad.session import MitcadSession
from cbpf.backend.mitcad.topology import invalid, select_face, vertical_edges, xyz
from cbpf.ir.model import ModelIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.shape import EdgeModifierIR, HoleIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger, get_logger


class MitcadBackend(Backend):
    """Native single-owner Box, vertical fillet and centered through-all Hole."""

    def __init__(
        self,
        command: tuple[str, ...] = ("mitcad-cli",),
        *,
        workspace: Path | None = None,
        connector: Connector | None = None,
    ) -> None:
        """Configure the native executable, workspace and optional transport."""
        self._workspace = (workspace or Path.cwd()).resolve()
        self._connector = connector or MitcadConnector(command, self._workspace)
        self._logger = get_logger(__name__)
        self._session: MitcadSession | None = None
        self._document: str | None = None

    @property
    def trace(self) -> tuple[dict[str, Any], ...]:
        """Return observed native exchanges, including after close."""
        return tuple(self._session.trace) if self._session else ()

    def configure_logging(self, logger: Logger) -> None:
        """Use the Forge execution logger."""
        self._logger = logger

    def write_session_evidence(self, directory: Path) -> None:
        """Persist protocol trace and runtime diagnostics."""
        if self._session is None:
            return
        output = directory / "mitcad"
        output.mkdir(exist_ok=True)
        (output / "session.json").write_text(json.dumps(self.trace, indent=2))
        (output / "stderr.log").write_text(self._session.stderr)
        (output / "backend.json").write_text(
            json.dumps({"simulated": self._connector.simulated})
        )

    def open(self) -> None:
        """Start native transport and create one empty document."""
        if self._document is not None:
            return
        self._workspace.mkdir(parents=True, exist_ok=True)
        session = MitcadSession(self._connector, self._logger)
        self._session = session
        session.open()
        try:
            self._document = _identity(session.tool("document_create", {}), "document")
        except Exception as error:
            try:
                session.close()
            except Exception as cleanup:
                error.add_note(str(cleanup))
            raise

    def close(self) -> None:
        """Discard the active document unless explicitly saved; close transport."""
        if self._document is None:
            return
        session = self._require_session()
        try:
            session.tool(
                "document_close", {"document": self._document, "discard": True}
            )
        finally:
            self._document = None
            session.close()

    def execute(self, model: ModelIR) -> ExecutionResult:
        """Execute a preflighted shape chain using observed native identities."""
        if model.exploded_views:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Exploded views require SolidCraft.",
                "backend_translation",
            )
        if model.parameter_edits:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Post-construction parameter edits require SolidCraft.",
                "backend_translation",
            )
        if model.configuration is not None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Configurations require SolidCraft.",
                "backend_translation",
            )
        plan = Plan.from_model(model)
        if self._bodies() or self._timeline():
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Mitcad first slice requires an empty native document.",
                "backend_translation",
            )
        for parameter in plan.parameters:
            self._command(
                {
                    "cmd": "add_parameter",
                    "name": parameter.name,
                    "unit": parameter.unit,
                    "value": parameter.expression.evaluate(),
                }
            )
        state: BodyExecution[str, str] = BodyExecution()
        features: list[str] = []
        for index, shape in enumerate(plan.shapes):
            geometry = shape.geometry
            target = state.operand(index - 1) if index else None
            definition: dict[str, Any]
            if isinstance(geometry, BoxIR):
                definition = {
                    "type": "box",
                    "plane": "xy",
                    "corner": [
                        half_corner(geometry.length),
                        half_corner(geometry.width),
                    ],
                    "length": native_scalar(geometry.length),
                    "width": native_scalar(geometry.width),
                    "height": native_scalar(geometry.height),
                    "symmetric": False,
                    "operation": "new_body",
                    "participants": [],
                }
            elif isinstance(geometry, EdgeModifierIR) and target is not None:
                definition = {
                    "type": "fillet",
                    "body": target,
                    "edges": vertical_edges(self._topology("edges", target)),
                    "radius": native_scalar(geometry.size),
                }
            elif isinstance(geometry, HoleIR) and target is not None:
                assert geometry.face is not None and geometry.diameter is not None
                face, origin = select_face(
                    geometry.face, target, self._topology("faces", target)
                )
                definition = {
                    "type": "hole",
                    "placement": {
                        "type": "face",
                        "body": target,
                        "face": face,
                        "points": [list(origin)],
                    },
                    "diameter": native_scalar(geometry.diameter),
                    "kind": {"type": "simple"},
                    "extent": {"type": "through_all"},
                }
            else:
                raise invalid("Unexpected preflighted operation.")
            native: dict[str, Any] = {"cmd": "add_feature", "def": definition}
            if index == 0 and shape.name is not None:
                native["name"] = shape.name
            self._command(native)
            timeline = self._timeline()
            if len(timeline) != index + 1:
                raise invalid("Expected exactly one new native feature.")
            observed = timeline[-1]
            feature = _identity(observed, "uid")
            if (
                observed.get("type") != definition["type"]
                or observed.get("status") != "ok"
            ):
                raise invalid("Unexpected native feature kind or status.")
            if [row.get("uid") for row in timeline[:-1]] != features:
                raise invalid("Native feature history changed unexpectedly.")
            rows = self._bodies()
            if len(rows) != 1 or rows[0].get("kind") != "solid":
                raise invalid("Expected one native solid.")
            body = _identity(rows[0], "uid")
            if target is not None and body != target:
                raise invalid("Native modifier did not preserve the receiver.")
            state.record_feature(index, feature)
            state.record((body,), consumed=(target,) if target is not None else ())
            features.append(feature)
        return ExecutionResult(
            str(uuid4()),
            "mitcad",
            state.final((len(plan.shapes) - 1,)),
            self._connector.simulated,
            created_features=tuple(features),
        )

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Measure actual native body labels, geometry and bounds."""
        measurements = []
        for row in self._bodies():
            bbox = row.get("bbox")
            volume = row.get("volume")
            if (
                not isinstance(bbox, dict)
                or not isinstance(volume, (int, float))
                or isinstance(volume, bool)
                or not math.isfinite(volume)
                or volume < 0
            ):
                raise invalid("Invalid native body measurement.")
            measurements.append(
                BodyMeasurement(
                    _identity(row, "name"),
                    row.get("kind") == "solid",
                    float(volume),
                    xyz(bbox.get("min")),
                    xyz(bbox.get("max")),
                )
            )
        return tuple(measurements)

    def save(self, path: Path) -> None:
        """Save inside the configured native workspace."""
        self._tool("document_save", {"path": self._path(path), "overwrite": True})

    def reopen(self, path: Path) -> None:
        """Open a saved native document without reevaluating Python intent."""
        session = self._require_session()
        relative = self._path(path)
        self._tool("document_close", {"discard": True})
        self._document = None
        try:
            self._document = _identity(
                session.tool("document_open", {"path": relative}), "document"
            )
        except Exception:
            session.close()
            raise

    def screenshot(
        self, *, view: str, width: int, height: int, grid: bool, axes: bool
    ) -> bytes:
        """Reject unqualified native render options explicitly."""
        raise ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            "Mitcad screenshot is not qualified in this slice.",
            "backend_execution",
        )

    def _command(self, command: dict[str, Any]) -> None:
        result = self._tool("model_command", {"command": [command], "timeline": "none"})
        if result.get("applied") is not True or result.get("failed_features"):
            raise ForgeError(
                "BACKEND_COMMAND_FAILED",
                "Mitcad native feature or parameter command failed.",
                "backend_execution",
                details={"native_response": result, "command": command},
            )

    def _query(self, query: dict[str, Any]) -> Any:
        result = self._tool("model_query", {"query": query})
        if "result" not in result:
            raise invalid("Missing native query result.")
        return result["result"]

    def _bodies(self) -> list[dict[str, Any]]:
        return _rows(self._query({"query": "bodies", "properties": True}))

    def _timeline(self) -> list[dict[str, Any]]:
        result = self._query({"query": "timeline"})
        if not isinstance(result, dict):
            raise invalid("Invalid native timeline.")
        return _rows(result.get("features"))

    def _topology(self, kind: str, body: str) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        total = None
        for _ in range(100):
            page = self._query(
                {
                    "query": kind,
                    "body": body,
                    "geometry": True,
                    "offset": len(rows),
                    "limit": 100,
                }
            )
            if (
                not isinstance(page, dict)
                or page.get("offset") != len(rows)
                or type(page.get("total")) is not int
            ):
                raise invalid("Invalid native topology page.")
            if total is not None and total != page["total"]:
                raise invalid("Native topology changed during selection.")
            total = page["total"]
            batch = _rows(page.get(kind))
            rows.extend(batch)
            if len(rows) == total:
                return rows
            if not batch or len(rows) > total:
                raise invalid("Incomplete native topology page.")
        raise invalid("Native topology exceeded bounded pagination.")

    def _tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        return self._require_session().tool(
            name, {"document": self._document, **arguments}
        )

    def _require_session(self) -> MitcadSession:
        if self._session is None or self._document is None:
            raise ForgeError(
                "BACKEND_NOT_OPEN", "Mitcad document is not open.", "backend_execution"
            )
        return self._session

    def _path(self, path: Path) -> str:
        try:
            return path.resolve().relative_to(self._workspace).as_posix()
        except ValueError as error:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Mitcad path must stay inside its workspace.",
                "backend_execution",
            ) from error


def _identity(row: dict[str, Any], key: str) -> str:
    value = row.get(key)
    if not isinstance(value, str) or not value:
        raise invalid(f"Missing native {key} identity.")
    return value


def _rows(value: object) -> list[dict[str, Any]]:
    if not isinstance(value, list) or not all(isinstance(row, dict) for row in value):
        raise invalid("Expected native observation records.")
    return value
