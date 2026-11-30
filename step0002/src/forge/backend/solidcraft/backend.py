"""Translate neutral model intent and consume real SolidCraft results."""

import base64
import json
import math
from pathlib import Path
from typing import Any
from uuid import uuid4

from forge.backend import Backend, BodyMeasurement, ExecutionResult
from forge.backend.solidcraft.session import SolidCraftSession
from forge.diagnostics import ForgeError
from forge.ir.box import BoxIR
from forge.ir.model import ModelIR


class SolidCraftBackend(Backend):
    """Execute the supported single-box model in one native session."""

    def __init__(self, command: tuple[str, ...] = ("solidcraft-cli",)) -> None:
        """Select the native CLI or an explicit container command prefix."""
        self._command = command

    def execute(self, model: ModelIR, output: Path) -> ExecutionResult:
        """Create, measure and save a box, returning observed geometry."""
        if len(model.objects) != 1 or not isinstance(model.objects[0], BoxIR):
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "Step0002 supports exactly one BoxIR in SolidCraft.",
                "backend_execution",
            )
        box = model.objects[0]
        output = output.resolve()
        output.mkdir(parents=True, exist_ok=True)
        execution_id = str(uuid4())
        design = output / "model.sc"
        preview = output / "preview.png"
        session = SolidCraftSession(self._command, output)
        status = "failed"
        try:
            with session:
                created = self._payload(
                    session.call(
                        "execute",
                        {
                            "command": "solid.box",
                            "params": {
                                "length": box.length,
                                "width": box.width,
                                "height": box.height,
                                "corner": [-box.length / 2, -box.width / 2, 0],
                                "operation": "new",
                                "body_name": "Box",
                            },
                        },
                    )
                )
                names = created.get("created_bodies")
                if not isinstance(names, list) or len(names) != 1:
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
                        "concept": "primitives.box",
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
