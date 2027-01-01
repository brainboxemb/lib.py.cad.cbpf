"""Native session evidence and owner-local execution context."""

from __future__ import annotations

import json
import math
from dataclasses import replace
from typing import Any

from cbpf.backend import BodyMeasurement
from cbpf.backend.solidcraft.commands import Command
from cbpf.backend.solidcraft.embedded_connector import EmbeddedConnector
from cbpf.backend.solidcraft.session import SolidCraftSession
from cbpf.backend.solidcraft.translators.construction_plane import plane_commands
from cbpf.ir.construction_plane import ConstructionPlaneIR, PlaneFrameKey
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
        self.removed_body_names: set[str] = set()
        self.parameter_edit_failed = False
        self.plane_owner: int | None = None
        self._planes: dict[tuple[int | None, PlaneFrameKey], int] = {}

    def observes_completed_rebuilds(self) -> bool:
        """Use the reporting correction for affected SolidCraft runtime versions.

        The observed regressions start at 0.74. Preserve the earlier wire
        contract for known older servers; an embedded or unknown version
        must supply the same independent observations before reconciliation.
        """
        if not isinstance(self.session, SolidCraftSession):
            return True
        version = self.session.server_version
        if version is None:
            return True
        fields = version.split(".")
        return not (
            len(fields) == 3
            and all(field.isascii() and field.isdecimal() for field in fields)
            and tuple(int(field) for field in fields) < (0, 74, 0)
        )

    def execute(self, command: Command) -> dict[str, Any]:
        """Record one typed mutation before its native request."""
        self.record(command)
        return native_payload(self.session.call("execute", command.to_dict()))

    def record(self, command: Command) -> None:
        """Retain an attempted typed command in original execution order."""
        self.commands += (command,)

    def plane_reference(self, plane: ConstructionPlaneIR) -> int:
        """Bind one shared native plane within the active definition."""
        key = (self.plane_owner, plane.frame_key())
        if key in self._planes:
            return self._planes[key]
        identity: int | None = None
        if self.component_feature_names is None:
            self.component_feature_names = set()
        name = f"ConstructionPlane{len(self._planes) + 1}"
        for command in plane_commands(plane, name):
            if identity is not None:
                command = replace(command, base=identity)
            command = replace(command, name=self.physical_feature_name(command.name))
            result = self.execute(command)
            feature = result.get("feature")
            if type(feature) is not int or feature < 0:
                raise invalid_response("Invalid construction plane identity.")
            identity = feature
        if identity is None:
            raise invalid_response("Expected a constructed plane.")
        self._planes[key] = identity
        return identity

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Query actual geometry without altering the active design."""
        value = native_payload(self.session.call("measure", {"summary": True}))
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


def invalid_response(message: str) -> ForgeError:
    """Create the stable invalid-response diagnostic."""
    return ForgeError("BACKEND_INVALID_RESPONSE", message, "backend_execution")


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
