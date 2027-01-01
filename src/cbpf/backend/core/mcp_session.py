"""Shared strict MCP envelope and notification handling."""

import json
from typing import Any

from cbpf.backend.core.transport import Connector
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger, get_logger

_MAX_NOTIFICATIONS = 1024


class McpSession:
    """Own protocol negotiation, validation and request/response history."""

    def __init__(
        self,
        connector: Connector,
        logger: Logger | None = None,
        *,
        protocol: str,
        backend: str,
        label: str,
    ) -> None:
        """Use the selected line transport."""
        self._connector = connector
        self._protocol = protocol
        self._backend = backend
        self._label = label
        self._logger = logger or get_logger(__name__)
        self._id = 0
        self.server_version: str | None = None
        self.trace: list[dict[str, Any]] = []

    @property
    def stderr(self) -> str:
        """Return diagnostics from the transport."""
        return self._connector.stderr

    def open(self) -> None:
        """Open the transport and negotiate the protocol."""
        self._connector.open()
        try:
            result = self._request(
                "initialize",
                {
                    "protocolVersion": self._protocol,
                    "capabilities": {},
                    "clientInfo": {"name": "forge-dev", "version": "0.1.0"},
                },
            )
            if result.get("protocolVersion") != self._protocol:
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    f"Unexpected {self._label} protocol version.",
                    "backend_execution",
                )
            server = result.get("serverInfo")
            version = server.get("version") if isinstance(server, dict) else None
            self.server_version = version if isinstance(version, str) else None
            self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except Exception as error:
            try:
                self.close()
            except ForgeError as cleanup_error:
                error.add_note(str(cleanup_error))
            raise

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Call a native tool and reject tool-level failures."""
        operation = arguments.get("command", name)
        self._logger.info("%s command: %s", self._label, operation)
        try:
            result = self._request("tools/call", {"name": name, "arguments": arguments})
            if result.get("isError"):
                raise ForgeError(
                    "BACKEND_COMMAND_FAILED",
                    f"{self._label} rejected {name}: {result.get('content')}",
                    "backend_execution",
                    details={"native_response": result},
                )
        except ForgeError as error:
            error.details.update(
                {
                    "backend": self._backend,
                    "tool": name,
                    "operation": operation,
                    "arguments": arguments,
                    "request_id": self._id,
                }
            )
            raise
        self._logger.info("%s command completed: %s", self._label, operation)
        return result

    def close(self) -> None:
        """Release the selected connector."""
        self._connector.close()

    def _send(self, message: dict[str, Any]) -> None:
        self.trace.append({"request": message})
        self._connector.send(json.dumps(message))

    def _request(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        self._id += 1
        self._send(
            {"jsonrpc": "2.0", "id": self._id, "method": method, "params": params}
        )
        response = self._receive_response(method)
        if "error" in response:
            raise ForgeError(
                "BACKEND_COMMAND_FAILED",
                f"{method}: {response['error']}",
                "backend_execution",
                details={"native_response": response},
            )
        result = response.get("result")
        if not isinstance(result, dict):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE", "Missing result.", "backend_execution"
            )
        return result

    def _receive_response(self, method: str) -> dict[str, Any]:
        # A server notification is not a response to the pending request.
        # Keep it in the actual wire trace and continue to the matching ID.
        for _ in range(_MAX_NOTIFICATIONS + 1):
            raw = self._connector.receive()
            try:
                response = json.loads(raw)
            except ValueError as error:
                self.trace.append({"malformed_response": raw})
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE", str(error), "backend_execution"
                ) from error
            if _is_notification(response):
                self.trace.append({"notification": response})
                continue
            self.trace.append({"response": response})
            if (
                not isinstance(response, dict)
                or response.get("jsonrpc") != "2.0"
                or type(response.get("id")) is not int
                or response["id"] != self._id
                or "method" in response
                or ("result" in response) == ("error" in response)
            ):
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    f"Unexpected response to {method}.",
                    "backend_execution",
                    details={"native_response": response},
                )
            return response
        raise ForgeError(
            "BACKEND_INVALID_RESPONSE",
            f"Too many notifications before response to {method}.",
            "backend_execution",
        )


def _is_notification(message: object) -> bool:
    return (
        isinstance(message, dict)
        and message.get("jsonrpc") == "2.0"
        and isinstance(message.get("method"), str)
        and message["method"].startswith("notifications/")
        and "id" not in message
        and "result" not in message
        and "error" not in message
        and ("params" not in message or isinstance(message["params"], (dict, list)))
    )
