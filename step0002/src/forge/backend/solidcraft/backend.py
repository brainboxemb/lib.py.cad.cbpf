"""Execute native SolidCraft commands and consume observed results."""

import base64
import json
import math
from pathlib import Path
from typing import Any
from uuid import uuid4

from forge.backend import Backend, BodyMeasurement, ExecutionResult
from forge.backend.solidcraft.session import SolidCraftSession
from forge.backend.solidcraft.translation import SolidCraftTranslator
from forge.diagnostics import ForgeError
from forge.ir.model import ModelIR


class SolidCraftBackend(Backend):
    """Coordinate translated model execution in one native session."""

    def __init__(self, command: tuple[str, ...] = ("solidcraft-cli",)) -> None:
        """Select the native CLI or an explicit container command prefix."""
        self._command = command
        self._translator = SolidCraftTranslator()

    def execute(self, model: ModelIR, output: Path) -> ExecutionResult:
        """Translate, execute, measure and save, returning observed geometry."""
        commands = self._translator.translate(model)
        output = output.resolve()
        output.mkdir(parents=True, exist_ok=True)
        execution_id = str(uuid4())
        design = output / "model.sc"
        preview = output / "preview.png"
        session = SolidCraftSession(self._command, output)
        status = "failed"
        try:
            with session:
                names: list[Any] = []
                for command in commands:
                    created = self._payload(session.call("execute", command.to_dict()))
                    created_names = created.get("created_bodies")
                    if not isinstance(created_names, list):
                        raise self._invalid("Missing created body identities.")
                    names.extend(created_names)
                if len(names) != 1:
                    raise self._invalid("Expected one created body.")
                measured = self._payload(session.call("measure", {"summary": True}))
                body = self._measurement(measured, names[0])
                session.call("save", {"path": str(design), "overwrite": True})
                picture = session.call(
                    "screenshot",
                    {
                        "view": "iso",
                        "width": 720,
                        "height": 540,
                        "grid": False,
                        "axes": False,
                    },
                )
                images = [
                    item["data"]
                    for item in picture.get("content", [])
                    if item.get("type") == "image"
                    and item.get("mimeType") == "image/png"
                ]
                if len(images) != 1:
                    raise self._invalid("Expected one PNG preview.")
                preview.write_bytes(base64.b64decode(images[0], validate=True))
                if not design.is_file() or not preview.stat().st_size:
                    raise self._invalid("Native design or preview was not written.")
            status = "passed"
            return ExecutionResult(execution_id, "solidcraft", (body,), design, preview)
        except ForgeError as error:
            error.details["execution_id"] = execution_id
            raise
        except (ValueError, KeyError, TypeError, OSError) as error:
            diagnostic = self._invalid(str(error))
            diagnostic.details["execution_id"] = execution_id
            raise diagnostic from error
        finally:
            (output / "execution.json").write_text(
                json.dumps(
                    {
                        "execution_id": execution_id,
                        "backend": "solidcraft",
                        "status": status,
                        "translated_commands": [
                            command.to_dict() for command in commands
                        ],
                        "command_types": [type(command).__name__ for command in commands],
                        "ir_object_index": 0,
                        "trace": session.trace,
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )

    @staticmethod
    def _payload(result: dict[str, Any]) -> dict[str, Any]:
        for item in result.get("content", []):
            if item.get("type") == "text":
                value = json.loads(item["text"])
                if isinstance(value, dict):
                    return value
        raise SolidCraftBackend._invalid("Missing JSON tool result.")

    @staticmethod
    def _measurement(value: dict[str, Any], name: Any) -> BodyMeasurement:
        bodies = value.get("bodies")
        if (
            value.get("body_count") != 1
            or not isinstance(bodies, list)
            or len(bodies) != 1
        ):
            raise SolidCraftBackend._invalid("Expected one measured body.")
        body = bodies[0]
        if body.get("name") != name or body.get("closed") is not True:
            raise SolidCraftBackend._invalid(
                "Created body is not the measured closed body."
            )
        volume = float(body["volume_mm3"])
        minimum = tuple(float(v) for v in body["bbox"]["min"])
        maximum = tuple(float(v) for v in body["bbox"]["max"])
        if (
            not isinstance(name, str)
            or len(minimum) != 3
            or len(maximum) != 3
            or not math.isfinite(volume)
            or volume <= 0
            or not all(math.isfinite(v) for v in (*minimum, *maximum))
        ):
            raise SolidCraftBackend._invalid("Invalid geometry measurement.")
        return BodyMeasurement(
            name,
            True,
            volume,
            (minimum[0], minimum[1], minimum[2]),
            (maximum[0], maximum[1], maximum[2]),
        )

    @staticmethod
    def _invalid(message: str) -> ForgeError:
        return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
