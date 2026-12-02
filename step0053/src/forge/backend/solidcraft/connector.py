"""Line-oriented transport for the SolidCraft protocol."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import IO, TYPE_CHECKING

from forge.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    import subprocess
    from pathlib import Path
    from queue import Queue


class Connector(ABC):
    """Transport only; no model, command or protocol interpretation."""

    simulated = False
    stderr = ""

    @abstractmethod
    def open(self) -> None:
        """Open the transport."""

    @abstractmethod
    def send(self, line: str) -> None:
        """Send one serialized message."""

    @abstractmethod
    def receive(self) -> str:
        """Receive one serialized message or raise a transport error."""

    @abstractmethod
    def close(self) -> None:
        """Release transport resources."""


class SolidCraftConnector(Connector):
    """Own the native subprocess, stdio and bounded response wait."""

    def __init__(
        self, command: tuple[str, ...], workspace: Path, timeout: float = 60.0
    ) -> None:
        """Configure native process startup and response timeout."""
        from queue import Queue

        self._command = command
        self._workspace = workspace
        self._timeout = timeout
        self._process: subprocess.Popen[str] | None = None
        self._responses: Queue[str | None] = Queue()
        self._stderr: IO[str] | None = None

    def open(self) -> None:
        """Start the native process."""
        import subprocess
        import tempfile
        from queue import Queue
        from threading import Thread

        self._responses = Queue()
        self.stderr = ""
        try:
            self._stderr = tempfile.TemporaryFile(mode="w+t", encoding="utf-8")
            self._process = subprocess.Popen(
                [
                    *self._command,
                    "mcp",
                    "--headless",
                    "--allow-path",
                    str(self._workspace),
                ],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=self._stderr,
                text=True,
                encoding="utf-8",
            )
        except OSError as error:
            self.close()
            raise ForgeError(
                "BACKEND_UNAVAILABLE", str(error), "backend_execution"
            ) from error
        Thread(
            target=self._read, args=(self._process, self._responses), daemon=True
        ).start()

    def send(self, line: str) -> None:
        """Send one line to the active native process."""
        process = self._process
        assert process is not None and process.stdin is not None
        try:
            process.stdin.write(line + "\n")
            process.stdin.flush()
        except OSError as error:
            raise ForgeError(
                "BACKEND_UNAVAILABLE", str(error), "backend_execution"
            ) from error

    def receive(self) -> str:
        """Read a response within the configured timeout."""
        from queue import Empty

        try:
            line = self._responses.get(timeout=self._timeout)
        except Empty as error:
            raise ForgeError(
                "BACKEND_TIMEOUT", "No SolidCraft response.", "backend_execution"
            ) from error
        if line is None:
            raise ForgeError(
                "BACKEND_UNAVAILABLE",
                "SolidCraft closed the session before replying.",
                "backend_execution",
            )
        return line

    def close(self) -> None:
        """Close stdin and stop the process within a bounded interval."""
        import subprocess

        process = self._process
        if process is not None:
            try:
                if process.stdin:
                    process.stdin.close()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
            finally:
                if process.stdout:
                    process.stdout.close()
                self._process = None
        if self._stderr is not None:
            self._stderr.seek(0)
            self.stderr = self._stderr.read()
            self._stderr.close()
            self._stderr = None

    @staticmethod
    def _read(process: subprocess.Popen[str], responses: Queue[str | None]) -> None:
        assert process.stdout is not None
        try:
            for line in process.stdout:
                responses.put(line)
        finally:
            responses.put(None)
