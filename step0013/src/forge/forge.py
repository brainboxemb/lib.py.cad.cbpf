"""Top-level Forge application."""

import re
import runpy
import traceback
from pathlib import Path
from types import TracebackType

from forge.backend import Backend, BodyMeasurement, ExecutionResult
from forge.shared.diagnostics import ForgeError
from forge.frontend.authoring import collect_roots
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.primitives2d.shape import Shape2D
from forge.frontend.sketch import Sketch
from forge.ir.model import ModelIR


class Forge:
    """Load model intent and control an optional configured CAD backend."""

    def __init__(self) -> None:
        """Create a backend-free Forge instance."""
        self._backend: Backend | None = None
        self._active = False

    def __enter__(self) -> "Forge":
        """Open the configured backend for the lifetime of the context."""
        self.open()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Release the backend without masking an original execution error."""
        try:
            self.close()
        except ForgeError as cleanup_error:
            if exc is None:
                raise
            exc.add_note(str(cleanup_error))

    def configure_backend(self, backend: Backend) -> None:
        """Select a backend without opening its runtime.

        Args:
            backend: Backend implementation to use for subsequent operations.

        Raises:
            ForgeError: A backend session is already active.
        """
        if self._active:
            raise ForgeError(
                "BACKEND_ALREADY_OPEN",
                "Close the active backend before changing configuration.",
                "backend_configuration",
            )
        self._backend = backend

    def open(self) -> None:
        """Start the configured backend once; no backend is also valid."""
        if not self._active and self._backend is not None:
            self._backend.open()
            self._active = True

    def close(self) -> None:
        """Close the active backend, if any."""
        if self._active and self._backend is not None:
            try:
                self._backend.close()
            finally:
                self._active = False

    def load_model(self, path: Path) -> ModelIR:
        """Execute a trusted Python file and collect independent geometry roots.

        Args:
            path: Path to the Python model script.

        Returns:
            The backend-independent model representation.

        Raises:
            ForgeError: The script cannot be loaded or has no valid model.
        """
        try:
            path.stat()
        except OSError as error:
            code = (
                "MODEL_FILE_NOT_FOUND"
                if isinstance(error, FileNotFoundError)
                else "MODEL_FILE_READ_ERROR"
            )
            diagnostic = ForgeError(code, f"Cannot access {path}.", "model_load")
            diagnostic.locate(path)
            raise diagnostic from error

        try:
            with collect_roots() as roots:
                namespace = runpy.run_path(str(path))
            if "model" not in namespace and roots:
                return ModelIR(
                    tuple(
                        obj.to_ir()
                        for obj in roots.values()
                        if isinstance(obj, (Shape, Shape2D, Sketch))
                    )
                )
            if "model" not in namespace:
                raise ForgeError(
                    "MODEL_MISSING",
                    "Create a Shape, Shape2D or Sketch object in the model script.",
                    "model_load",
                )
            model = namespace["model"]
            if not isinstance(model, (Shape, Shape2D, Sketch)):
                raise ForgeError(
                    "MODEL_INVALID_TYPE",
                    "The variable model must contain a Shape, Shape2D or Sketch object.",
                    "model_load",
                    details={"actual_type": type(model).__name__},
                )
            return ModelIR((model.to_ir(),))
        except ForgeError as error:
            error.locate(path, self._source_line(path, error))
            raise
        except Exception as error:
            diagnostic = self._diagnostic(path, error)
            raise diagnostic from error

    def execute(self, model: ModelIR) -> ExecutionResult:
        """Execute model intent without implicit output or measurement."""
        return self._require_backend().execute(model)

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Measure geometry in the active design."""
        return self._require_backend().measure()

    def save(self, path: Path | str) -> None:
        """Save the active native design to an explicitly chosen path."""
        self._require_backend().save(Path(path))

    def screenshot(
        self,
        path: Path | str,
        *,
        view: str = "iso",
        width: int = 800,
        height: int = 600,
        grid: bool = False,
        axes: bool = False,
    ) -> None:
        """Capture an image with caller-selected settings and destination."""
        png = self._require_backend().screenshot(
            view=view, width=width, height=height, grid=grid, axes=axes
        )
        try:
            Path(path).write_bytes(png)
        except OSError as error:
            raise ForgeError("OUTPUT_WRITE_ERROR", str(error), "screenshot") from error

    def _require_backend(self) -> Backend:
        if self._backend is None:
            raise ForgeError(
                "BACKEND_NOT_CONFIGURED", "Select a backend first.", "backend_execution"
            )
        if not self._active:
            raise ForgeError(
                "BACKEND_NOT_OPEN",
                "Open Forge or use its context manager.",
                "backend_execution",
            )
        return self._backend

    def _diagnostic(self, path: Path, error: Exception) -> ForgeError:
        line = self._source_line(path, error)
        column = None
        code = "MODEL_EXECUTION_ERROR"
        message = f"{type(error).__name__}: {error}"
        details: dict[str, object] = {"exception_type": type(error).__name__}
        if isinstance(error, SyntaxError):
            code = "MODEL_SYNTAX_ERROR"
            if error.filename and Path(error.filename).resolve() == path.resolve():
                line = error.lineno
                column = error.offset
        elif isinstance(error, ImportError) and error.name == "forge":
            match = re.match(r"cannot import name '([^']+)' from 'forge'", str(error))
            if match and line is not None:
                symbol = match.group(1)
                code = "API_SYMBOL_UNAVAILABLE"
                message = f"{symbol} is not available in the current Forge API."
                details["symbol"] = symbol
        elif isinstance(error, OSError) and line is None:
            code = "MODEL_FILE_READ_ERROR"
        diagnostic = ForgeError(code, message, "model_load", details=details)
        diagnostic.locate(path, line, column)
        return diagnostic

    @staticmethod
    def _source_line(path: Path, error: Exception) -> int | None:
        for frame in reversed(traceback.extract_tb(error.__traceback__)):
            if Path(frame.filename).resolve() == path.resolve():
                return frame.lineno
        return None


__all__ = ["Forge"]
