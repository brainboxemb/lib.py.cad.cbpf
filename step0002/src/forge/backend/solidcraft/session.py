"""Native SolidCraft stdio JSON-RPC session."""

import json
import subprocess
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
from types import TracebackType
from typing import Any

from forge.diagnostics import ForgeError


class SolidCraftSession:
    """Own one native process and its request/response history."""

    def __init__(
        self, command: tuple[str, ...], output: Path, timeout: float = 60.0
    ) -> None:
        """Configure the executable and evidence directory."""
        self._command = command
        self._output = output
        self._timeout = timeout
        self._process: subprocess.Popen[str] | None = None
        self._responses: Queue[str | None] = Queue()
        self._id = 0
        self.trace: list[dict[str, Any]] = []

    def __enter__(self) -> "SolidCraftSession":
        """Start the process and negotiate the documented protocol."""
        try:
            with (self._output / "solidcraft.stderr.log").open(
                "w", encoding="utf-8"
            ) as stderr:
                self._process = subprocess.Popen(
                    [
                        *self._command,
                        "mcp",
                        "--headless",
                        "--allow-path",
                        str(self._output),
                    ],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=stderr,
                    text=True,
                    encoding="utf-8",
                )
        except OSError as error:
            raise ForgeError(
                "BACKEND_UNAVAILABLE", str(error), "backend_execution"
            ) from error
        Thread(target=self._read, daemon=True).start()
        try:
            result = self._request(
                "initialize",
                {
                    "protocolVersion": "2025-06-18",
                    "capabilities": {},
                    "clientInfo": {"name": "forge-dev", "version": "0.1.0"},
                },
            )
            if result.get("protocolVersion") != "2025-06-18":
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    "Unexpected SolidCraft protocol version.",
                    "backend_execution",
                )
            self._send(
                {"jsonrpc": "2.0", "method": "notifications/initialized"}
            )
        except Exception:
            self.close()
            raise
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Close the native process even when execution fails."""
        self.close()

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Call a native tool and reject tool-level failures."""
        result = self._request(
            "tools/call", {"name": name, "arguments": arguments}
        )
        if result.get("isError"):
            raise ForgeError(
                "BACKEND_COMMAND_FAILED",
                f"SolidCraft rejected {name}: {result.get('content')}",
                "backend_execution",
                details={"tool": name},
            )
        return result

    def close(self) -> None:
        """Close stdin and stop the process within a bounded interval."""
        process = self._process
        if process is None:
            return
        if process.stdin:
            process.stdin.close()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)
        if process.stdout:
            process.stdout.close()
        self._process = None

    def _read(self) -> None:
        process = self._process
        assert process is not None and process.stdout is not None
        try:
            for line in process.stdout:
                self._responses.put(line)
        finally:
            self._responses.put(None)

    def _send(self, message: dict[str, Any]) -> None:
        process = self._process
        assert process is not None and process.stdin is not None
        self.trace.append({"request": message})
        try:
            process.stdin.write(json.dumps(message) + "\n")
            process.stdin.flush()
        except OSError as error:
            raise ForgeError(
                "BACKEND_UNAVAILABLE", str(error), "backend_execution"
            ) from error

    def _request(
        self, method: str, params: dict[str, Any]
    ) -> dict[str, Any]:
        self._id += 1
        self._send(
            {"jsonrpc": "2.0", "id": self._id, "method": method, "params": params}
        )
        try:
            line = self._responses.get(timeout=self._timeout)
            if line is None:
                raise ForgeError(
                    "BACKEND_UNAVAILABLE",
                    "SolidCraft closed the session before replying.",
                    "backend_execution",
                )
            response = json.loads(line)
        except Empty as error:
            raise ForgeError(
                "BACKEND_TIMEOUT",
                f"No SolidCraft response to {method}.",
                "backend_execution",
            ) from error
        except ValueError as error:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE", str(error), "backend_execution"
            ) from error
        self.trace.append({"response": response})
        if not isinstance(response, dict) or response.get("id") != self._id:
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE",
                f"Unexpected response to {method}.",
                "backend_execution",
            )
        if "error" in response:
            raise ForgeError(
                "BACKEND_COMMAND_FAILED",
                f"{method}: {response['error']}",
                "backend_execution",
            )
        result = response.get("result")
        if not isinstance(result, dict):
            raise ForgeError(
                "BACKEND_INVALID_RESPONSE", "Missing result.", "backend_execution"
            )
        return result
