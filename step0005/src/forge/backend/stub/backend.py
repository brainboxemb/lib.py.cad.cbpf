"""Deterministic in-process backend without a CAD kernel."""

from copy import deepcopy
from dataclasses import asdict
from pathlib import Path

from forge.backend import Backend, BodyMeasurement, ExecutionResult
from forge.diagnostics import ForgeError
from forge.ir.model import ModelIR
from forge.ir.shape import ShapeIR


class StubBackend(Backend):
    """Simulate supported execution and retain a session-local operation trace."""

    def __init__(self) -> None:
        """Create an inactive backend without runtime dependencies."""
        self._active = False
        self._sequence = 0
        self._trace: list[dict[str, object]] = []

    @property
    def trace(self) -> tuple[dict[str, object], ...]:
        """Return independent records, including after session close."""
        return tuple(deepcopy(self._trace))

    def open(self) -> None:
        """Begin a fresh simulated session once."""
        if not self._active:
            self._sequence = 0
            self._trace = [{"operation": "open"}]
            self._active = True

    def close(self) -> None:
        """Release the session without discarding the trace."""
        if self._active:
            self._trace.append({"operation": "close"})
            self._active = False

    def execute(self, model: ModelIR) -> ExecutionResult:
        """Record a typed model and return a simulated, session-local identity."""
        self._require_active("execute")
        if len(model.objects) != 1 or not isinstance(model.objects[0], ShapeIR):
            raise self._unsupported("execute", "Expected exactly one ShapeIR.")
        self._sequence += 1
        result = ExecutionResult(
            f"stub-execution-{self._sequence}",
            "stub",
            (f"stub-body-{self._sequence}",),
        )
        self._trace.append(
            {
                "operation": "execute",
                "model": model.to_dict(),
                "result": asdict(result),
                "simulated": True,
            }
        )
        return result

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Reject measurement rather than inventing geometry."""
        self._require_active("measure")
        raise self._unsupported("measure", "Stub has no measured geometry.")

    def save(self, path: Path) -> None:
        """Reject native design output."""
        self._require_active("save")
        raise self._unsupported("save", "Stub cannot save a native design.")

    def screenshot(
        self, *, view: str, width: int, height: int, grid: bool, axes: bool
    ) -> bytes:
        """Reject image output."""
        self._require_active("screenshot")
        raise self._unsupported("screenshot", "Stub cannot produce a CAD image.")

    def _require_active(self, operation: str) -> None:
        if not self._active:
            error = ForgeError(
                "BACKEND_NOT_OPEN", "Open the backend first.", "backend_execution"
            )
            self._trace.append({"operation": operation, "error": error.to_dict()})
            raise error

    def _unsupported(self, operation: str, message: str) -> ForgeError:
        error = ForgeError(
            "BACKEND_UNSUPPORTED_OPERATION",
            message,
            "backend_execution",
            details={"backend": "stub", "operation": operation},
        )
        self._trace.append({"operation": operation, "error": error.to_dict()})
        return error
