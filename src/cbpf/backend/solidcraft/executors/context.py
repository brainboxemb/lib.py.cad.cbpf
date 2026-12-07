"""Native session evidence and owner-local execution context."""

from __future__ import annotations

import json
import math
from typing import Any

from cbpf.backend import BodyMeasurement
from cbpf.backend.solidcraft.commands import Command
from cbpf.backend.solidcraft.embedded_connector import EmbeddedConnector
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger


class ExecutionContext:
    """Own native mutation evidence and naming state for one execution."""

    def __init__(
        self, session: SolidCraftSession | EmbeddedConnector, logger: Logger
    ) -> None:
        """Bind an active native session and start a fresh execution ledger."""
        self.session = session
        self.logger = logger
        self.commands: tuple[Command, ...] = ()
        self.component_feature_names: set[str] | None = None
        self.completed_body_names: set[str] = set()
        self.parameter_edit_failed = False

    def execute(self, command: Command) -> dict[str, Any]:
        """Record one typed mutation before its native request."""
        self.record(command)
        return native_payload(self.session.call("execute", command.to_dict()))

    def record(self, command: Command) -> None:
        """Retain an attempted typed command in original execution order."""
        self.commands += (command,)

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Query actual geometry without altering the active design."""
        value = native_payload(
            self.session.call("measure", {"summary": True})
        )
        bodies = value.get("bodies")
        if not isinstance(bodies, list) or value.get("body_count") != len(bodies):
            raise invalid_response("Invalid measured body list.")
        try:
            return tuple(_measurement(body) for body in bodies)
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise invalid_response(str(error)) from error

    def physical_feature_name(self, authored: str) -> str:
        """Reserve a native label without changing owner-local authored intent."""
        names = self.component_feature_names
        if names is None:
            return authored
        # The document has a global native timeline namespace. Refresh at
        # each owner group, and on a collision to include intervening defaults.
        if not names or authored.casefold() in names:
            timeline = native_payload(
                self.session.call(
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
                raise invalid_response("Missing native feature namespace.")
            for entry in timeline:
                if not isinstance(entry, dict) or not isinstance(
                    entry.get("name"), str
                ):
                    raise invalid_response("Invalid native feature name.")
                names.add(entry["name"].casefold())
        physical = authored
        number = 2
        while physical.casefold() in names:
            suffix = f" ({number})"
            physical = authored[: 128 - len(suffix)].rstrip() + suffix
            number += 1
        names.add(physical.casefold())
        return physical


def native_payload(result: dict[str, Any]) -> dict[str, Any]:
    """Decode the native JSON object or reject an invalid reply."""
    try:
        for item in result.get("content", []):
            if item.get("type") == "text":
                value = json.loads(item["text"])
                if isinstance(value, dict):
                    return value
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        raise invalid_response(str(error)) from error
    raise invalid_response("Missing JSON tool result.")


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
        raise invalid_response("Invalid geometry measurement.")
    return BodyMeasurement(
        name,
        closed,
        volume,
        (minimum[0], minimum[1], minimum[2]),
        (maximum[0], maximum[1], maximum[2]),
    )


def invalid_response(message: str) -> ForgeError:
    """Create the stable invalid-response diagnostic."""
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")
