"""Top-level Forge application."""

import logging
import re
import traceback
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from types import TracebackType

from forge.backend import Backend, BodyMeasurement, ExecutionResult
from forge.frontend.authoring import collect_roots
from forge.frontend.component import Component, Occurrence
from forge.frontend.primitives2d.shape import Shape2D
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.sketch import Sketch
from forge.ir.component import PlacementIR
from forge.ir.model import ModelIR
from forge.model_loader import load_source
from forge.run_log import RunLog
from forge.shared.diagnostics import ForgeError

logging.getLogger("forge").addHandler(logging.NullHandler())


class Forge:
    """Load model intent and control an optional configured CAD backend."""

    def __init__(self) -> None:
        """Create a backend-free Forge instance."""
        self._backend: Backend | None = None
        self._active = False
        self._failed = False
        self._log_base: Path | None = None
        self._log_level = logging.INFO
        self._run_log: RunLog | None = None
        self._session_directory: Path | None = None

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
        except Exception as cleanup_error:
            if exc is None:
                raise
            exc.add_note(str(cleanup_error))

    @property
    def session_directory(self) -> Path | None:
        """Return the current or most recently closed logging directory."""
        return self._session_directory

    def configure_logging(self, directory: Path | str, *, level: str = "INFO") -> None:
        """Enable logging to a new timestamped session under a base directory."""
        if self._active:
            raise ForgeError(
                "BACKEND_ALREADY_OPEN", "Close Forge before reconfiguring.", "logging"
            )
        levels = {
            "DEBUG": logging.DEBUG,
            "INFO": logging.INFO,
            "WARNING": logging.WARNING,
            "ERROR": logging.ERROR,
        }
        if level not in levels:
            raise ForgeError("INVALID_LOG_LEVEL", str(level), "logging")
        self._finish_log()
        self._log_base = Path(directory)
        self._log_level = levels[level]
        self._start_log()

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
        if self._run_log is not None:
            backend.configure_logging(self._run_log.logger)

    def open(self) -> None:
        """Start the configured backend once; no backend is also valid."""
        if self._active:
            return
        self._start_log()
        if self._backend is not None:
            try:
                with self._operation("Open backend"):
                    self._backend.open()
                    self._active = True
                    self._failed = False
            except Exception as error:
                self._finish_after_error(error)
                raise

    def close(self) -> None:
        """Close the active backend, if any."""
        try:
            if self._active and self._backend is not None:
                with self._operation("Close backend"):
                    try:
                        self._backend.close()
                    finally:
                        self._active = False
        except Exception as error:
            self._finish_after_error(error)
            raise
        else:
            self._finish_log()

    def load_model(self, path: Path) -> ModelIR:
        """Execute a trusted Python file and collect independent geometry roots.

        Args:
            path: Path to the Python model script.

        Returns:
            The backend-independent model representation.

        Raises:
            ForgeError: The script cannot be loaded or has no valid model.
        """
        self._start_log()
        try:
            with self._operation(f"Load model {path}"):
                return self._load_model(path)
        except Exception as error:
            if not self._active:
                self._finish_after_error(error)
            raise

    def execute(self, model: ModelIR) -> ExecutionResult:
        """Execute model intent without implicit output or measurement."""
        with self._operation("Execute model"):
            backend = self._require_backend()
            try:
                result = backend.execute(model)
            except Exception:
                self._failed = True
                raise
            self._logger.info("Execution completed: %s", result.execution_id)
            return result

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Measure geometry in the active design."""
        with self._operation("Measure geometry"):
            return self._require_backend().measure()

    def save(self, path: Path | str) -> None:
        """Save the active native design to an explicitly chosen path."""
        with self._operation(f"Save {path}"):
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
        with self._operation(f"Screenshot {path}"):
            png = self._require_backend().screenshot(
                view=view, width=width, height=height, grid=grid, axes=axes
            )
            try:
                Path(path).write_bytes(png)
            except OSError as error:
                raise ForgeError(
                    "OUTPUT_WRITE_ERROR", str(error), "screenshot"
                ) from error

    def _load_model(self, path: Path) -> ModelIR:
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
                loaded = load_source(path)
                namespace = loaded.namespace
            if "model" not in namespace and roots:
                result = ModelIR(
                    tuple(
                        obj if isinstance(obj, PlacementIR) else obj.to_ir()
                        for obj in roots.values()
                        if isinstance(
                            obj,
                            (
                                Shape,
                                Shape2D,
                                Sketch,
                                Component,
                                Occurrence,
                                PlacementIR,
                            ),
                        )
                    )
                )
                loaded.report_parameters(result, self._logger)
                return result
            if "model" not in namespace:
                raise ForgeError(
                    "MODEL_MISSING",
                    "Create a Shape, Shape2D or Sketch object in the model script.",
                    "model_load",
                )
            model = namespace["model"]
            if isinstance(model, Occurrence):
                raise ForgeError(
                    "INVALID_OCCURRENCE_SOURCE",
                    "Select the component or use implicit roots for linked copies.",
                    "model_load",
                )
            if not isinstance(model, (Shape, Shape2D, Sketch, Component)):
                raise ForgeError(
                    "MODEL_INVALID_TYPE",
                    "The variable model must contain a Shape, Shape2D or Sketch object.",
                    "model_load",
                    details={"actual_type": type(model).__name__},
                )
            if isinstance(model, Component) and roots.get(id(model)) is not model:
                raise ForgeError(
                    "INVALID_COMPONENT_CONTEXT",
                    "Select a component in the design root, not an escaped child.",
                    "model_load",
                )
            intent = model.to_ir()
            actions = tuple(
                obj
                for obj in roots.values()
                if isinstance(obj, PlacementIR) and obj.target is intent
            )
            result = ModelIR((intent, *actions))
            loaded.report_parameters(result, self._logger)
            return result
        except ForgeError as error:
            error.locate(path, self._source_line(path, error))
            raise
        except Exception as error:
            diagnostic = self._diagnostic(path, error)
            raise diagnostic from error

    @property
    def _logger(self) -> logging.Logger:
        return self._run_log.logger if self._run_log else logging.getLogger(__name__)

    def _start_log(self) -> None:
        if self._log_base is None or self._run_log is not None:
            return
        try:
            self._run_log = RunLog(self._log_base, self._log_level)
            self._session_directory = self._run_log.directory
            if self._backend is not None:
                self._backend.configure_logging(self._run_log.logger)
        except OSError as error:
            raise ForgeError("LOG_WRITE_FAILED", str(error), "logging") from error

    def _finish_log(self) -> None:
        run = self._run_log
        if run is not None:
            self._run_log = None
            try:
                run.close()
            finally:
                if self._backend is not None:
                    self._backend.configure_logging(logging.getLogger(__name__))

    def _finish_after_error(self, error: Exception) -> None:
        try:
            self._finish_log()
        except Exception as cleanup:
            error.add_note(str(cleanup))

    @contextmanager
    def _operation(self, operation: str) -> Iterator[None]:
        self._logger.info("%s", operation)
        try:
            yield
        except Exception as error:
            diagnostic = (
                error
                if isinstance(error, ForgeError)
                else ForgeError("UNEXPECTED_ERROR", str(error), "execution")
            )
            try:
                if self._run_log is not None:
                    self._run_log.record(diagnostic)
                    self._persist_backend()
                else:
                    self._logger.error("%s", diagnostic.render())
            except Exception as logging_error:
                error.add_note(f"Logging failed: {logging_error}")
            raise
        else:
            self._persist_backend()
            self._logger.info("Completed: %s", operation)

    def _persist_backend(self) -> None:
        if self._run_log is None or self._backend is None:
            return
        try:
            self._backend.write_session_evidence(self._run_log.directory)
        except OSError as error:
            raise ForgeError("LOG_WRITE_FAILED", str(error), "logging") from error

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
        if self._failed:
            raise ForgeError(
                "BACKEND_SESSION_FAILED",
                "Close and reopen the failed session.",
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
