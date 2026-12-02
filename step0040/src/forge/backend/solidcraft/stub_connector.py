"""Scripted transport substitution; never a geometry implementation."""

import json
from copy import deepcopy
from typing import Any

from forge.backend.solidcraft.connector import Connector
from forge.shared.diagnostics import ForgeError


class StubConnector(Connector):
    """Replay independently authored request/response exchanges exactly."""

    simulated = True

    def __init__(self, exchanges: list[dict[str, Any]]) -> None:
        """Copy the expected wire messages without inspecting CAD intent."""
        if not isinstance(exchanges, list) or not all(
            isinstance(item, dict) and isinstance(item.get("request"), dict)
            for item in exchanges
        ):
            raise ForgeError(
                "CONNECTOR_FIXTURE_INVALID",
                "Expected a list of request/response exchanges.",
                "backend_configuration",
            )
        self._exchanges = deepcopy(exchanges)
        self._index = 0
        self._active = False
        self._pending: list[str] = []

    def open(self) -> None:
        """Start a fresh scripted session."""
        self._index = 0
        self._pending = []
        self._active = True

    def send(self, line: str) -> None:
        """Check the serialized request against the next fixture."""
        if not self._active or self._pending:
            raise self._mismatch("Connector inactive or response unread.")
        if self._index >= len(self._exchanges):
            raise self._mismatch("Unexpected request after fixture end.")
        exchange = self._exchanges[self._index]
        if json.loads(line) != exchange["request"]:
            raise self._mismatch(f"Request differs at exchange {self._index + 1}.")
        self._index += 1
        messages = list(exchange.get("notifications", []))
        response = exchange.get("response")
        if response is not None:
            messages.append(response)
        self._pending = [
            item if isinstance(item, str) else json.dumps(item) for item in messages
        ]

    def receive(self) -> str:
        """Return the next scripted response line."""
        if self._pending is None:
            raise self._mismatch("No scripted response available.")
        response = self._pending
        self._pending = None
        return response

    def close(self) -> None:
        """Release the session and reject incomplete fixture consumption."""
        if not self._active:
            return
        self._active = False
        if self._index != len(self._exchanges) or self._pending is not None:
            raise self._mismatch("Unused fixture exchanges or unread response.")

    @staticmethod
    def _mismatch(message: str) -> ForgeError:
        return ForgeError("CONNECTOR_FIXTURE_MISMATCH", message, "backend_execution")
