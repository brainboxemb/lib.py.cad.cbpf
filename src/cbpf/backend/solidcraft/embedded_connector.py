"""Direct command transport for the host-owned native design."""

import json
from collections.abc import Callable
from typing import Any

from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger, get_logger


class EmbeddedConnector:
    """Use a host command callback without MCP negotiation or a subprocess.

    The callback receives the actual native command name and JSON arguments.
    It returns the actual JSON object from the host, or raises an exception.
    Opening and closing only delimit a guest execution; the host owns the
    document, permission boundary and transaction/rollback lifecycle.
    """

    simulated = False
    stderr = ""

    def __init__(
        self,
        run: Callable[[str, str], str],
        *,
        logger: Logger | None = None,
        memory_export: Callable[[str, dict[str, Any], str], bytes] | None = None,
    ) -> None:
        """Inject the native command runner and optional host artifact service.

        The export callback receives a native tool, its arguments without a
        physical output path, and the requested format. The host chooses the
        private destination, authorizes the operation and returns actual bytes.
        """
        self._run = run
        self._memory_export = memory_export
        self._logger = logger or get_logger(__name__)
        self._active = False
        self.document_generation = 0
        self.trace: list[dict[str, Any]] = []

    def configure_logging(self, logger: Logger) -> None:
        """Use the owning backend's optional logger."""
        self._logger = logger

    def open(self) -> None:
        """Start recording a guest session without modifying the design."""
        if not self._active:
            self.trace = []
            self._active = True

    def close(self) -> None:
        """Release the guest session without closing the host document."""
        self._active = False

    @property
    def supports_memory_export(self) -> bool:
        """Whether the host supplied an explicit artifact service."""
        return self._memory_export is not None

    def export_memory(self, tool: str, arguments: dict[str, Any], format: str) -> bytes:
        """Request artifact bytes from the active host session, not a local file."""
        if not self._active:
            raise ForgeError(
                "BACKEND_NOT_OPEN",
                "Open the embedded connector first.",
                "backend_execution",
            )
        if self._memory_export is None:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                "The host did not supply a memory export service.",
                "backend_execution",
            )
        details: dict[str, object] = {
            "backend": "solidcraft",
            "operation": tool,
            "format": format,
        }
        try:
            data = self._memory_export(tool, arguments, format)
        except Exception as error:
            code = (
                "BACKEND_PERMISSION_DENIED"
                if isinstance(error, PermissionError)
                else "BACKEND_COMMAND_FAILED"
            )
            raise ForgeError(
                code, str(error), "backend_execution", details=details
            ) from error
        if not isinstance(data, bytes) or not data:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected nonempty artifact bytes.",
                "backend_execution",
                details=details,
            )
        if (format == "png" and not data.startswith(b"\x89PNG\r\n\x1a\n")) or (
            format == "pdf" and not data.startswith(b"%PDF-")
        ):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Invalid native export file signature.",
                "backend_execution",
                details=details,
            )
        return data

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Adapt a native result to the backend's existing tool-result contract."""
        if not self._active:
            raise ForgeError(
                "BACKEND_NOT_OPEN",
                "Open the embedded connector first.",
                "backend_execution",
            )
        if name == "execute":
            operation = arguments["command"]
            params = arguments["params"]
        elif name == "measure":
            operation = "inspect.measure"
            params = {}
        else:
            raise ForgeError(
                "BACKEND_UNSUPPORTED_OPERATION",
                f"{name} belongs to the host application in embedded mode.",
                "backend_execution",
            )
        if operation in ("file.new", "file.open", "doc.new", "doc.open", "new", "open"):
            self.document_generation += 1
        request = {"command": operation, "params": params}
        self.trace.append({"native_request": request})
        details = {
            "backend": "solidcraft",
            "operation": operation,
            "arguments": params,
        }
        self._logger.info("SolidCraft command: %s", operation)
        try:
            raw = self._run(operation, json.dumps(params))
        except Exception as error:
            code = (
                "BACKEND_PERMISSION_DENIED"
                if isinstance(error, PermissionError)
                else "BACKEND_COMMAND_FAILED"
            )
            self.trace.append({"native_error": str(error)})
            raise ForgeError(
                code, str(error), "backend_execution", details=details
            ) from error
        try:
            result = json.loads(raw)
        except (TypeError, ValueError) as error:
            self.trace.append({"malformed_response": raw})
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                str(error),
                "backend_execution",
                details=details,
            ) from error
        self.trace.append({"native_response": result})
        if not isinstance(result, dict):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                "Expected a native JSON object.",
                "backend_execution",
                details=details,
            )
        # A successful feature inspection can contain nullable diagnostics.
        # Preserve its payload; only a non-null error retains failure semantics.
        if result.get("error") is not None:
            raise ForgeError(
                "BACKEND_COMMAND_FAILED",
                str(result["error"]),
                "backend_execution",
                details={**details, "native_response": result},
            )
        self._logger.info("SolidCraft command completed: %s", operation)
        # Shared backend expects MCP's text-result shape. This is only local
        # normalization, not an invented RPC exchange or geometry result.
        return {"content": [{"type": "text", "text": raw}]}
