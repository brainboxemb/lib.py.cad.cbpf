"""Top-level Forge application."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from types import TracebackType
from typing import TYPE_CHECKING

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir.model import ModelIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.logging import Logger, get_logger

if TYPE_CHECKING:
    from pathlib import Path

    from cbpf.backend import (
        Backend,
        BodyMeasurement,
        Design,
        Drawing,
        ExportSource,
    )
    from cbpf.run_log import RunLog


class Forge:
    """Load model intent and control an optional configured CAD backend."""

    def __init__(self) -> None:
        """Create a backend-free Forge instance."""
        self._backend: Backend | None = None
        self._active = False
        self._failed = False
        self._log_base: Path | None = None
        self._log_level = 20
        self._run_log: RunLog | None = None
        self._session_directory: Path | None = None
        self._export_dir: Path | None = None
        self._import_paths: tuple[Path, ...] = ()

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
        import logging
        from pathlib import Path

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

    def set_import_paths(self, paths: Sequence[Path | str]) -> None:
        """Configure ordered directories and glob patterns for model imports.

        Resolve relative paths against the current directory at configuration
        time. Each pattern must match at least one directory. Sort matches
        within a pattern, preserve pattern order, and remove duplicates.
        An empty sequence clears the configuration.
        """
        from glob import glob
        from pathlib import Path

        if isinstance(paths, (str, bytes)) or not isinstance(paths, Sequence):
            raise ForgeError(
                "INVALID_IMPORT_PATH", "Expected a sequence of paths.", "model_load"
            )
        resolved: list[Path] = []
        for pattern in paths:
            if not isinstance(pattern, (str, Path)) or not str(pattern):
                raise ForgeError(
                    "INVALID_IMPORT_PATH", "Expected a directory pattern.", "model_load"
                )
            try:
                path = Path(pattern).expanduser()
                matches = (
                    [str(path)]
                    if path.is_dir()
                    else sorted(glob(str(path), recursive=True))
                )
                directories = [
                    Path(match).resolve() for match in matches if Path(match).is_dir()
                ]
            except (OSError, RuntimeError, ValueError) as error:
                raise ForgeError(
                    "INVALID_IMPORT_PATH", str(error), "model_load"
                ) from error
            if not directories:
                raise ForgeError(
                    "INVALID_IMPORT_PATH",
                    f"No directories match {pattern!s}.",
                    "model_load",
                )
            for directory in directories:
                if directory not in resolved:
                    resolved.append(directory)
        self._import_paths = tuple(resolved)

    def get_import_paths(self) -> tuple[Path, ...]:
        """Return the resolved search directories in Python lookup order."""
        return self._import_paths

    def load_model(
        self, source: str | bytes, *, filename: str | None = None
    ) -> ModelIR:
        """Compile trusted source bytes, using configured imports if present."""
        name = "<model>" if filename is None else filename
        if not isinstance(source, (str, bytes)):
            raise ForgeError(
                "MODEL_INVALID_SOURCE",
                "Expected Python source text or bytes; use load_file_model for paths.",
                "model_load",
            )
        self._start_log()
        try:
            with self._operation(f"Load model {name}"), self._model_imports():
                return compile_model_source(source, name, logger=self._logger)
        except Exception as error:
            if not self._active:
                self._finish_after_error(error)
            raise

    def load_file_model(self, path: Path | str) -> ModelIR:
        """Read a Python model file and delegate to the source-first API."""
        from pathlib import Path

        path = Path(path)
        self._start_log()
        try:
            source = self._read_model_file(path)
        except ForgeError as error:
            try:
                with self._operation(f"Load model {path}"):
                    raise error
            finally:
                if not self._active:
                    self._finish_after_error(error)
        return self.load_model(source, filename=str(path))

    def execute(self, model: ModelIR) -> Design:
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

    def create_drawings(self, model: ModelIR) -> tuple[Drawing, ...]:
        """Create all declared drawings after successful geometry execution."""
        with self._operation("Create drawings"):
            return self._require_backend().create_drawings(model)

    def create_drawing(self, model: ModelIR, *, name: str) -> Drawing:
        """Create one explicitly named drawing of the executed model."""
        with self._operation(f"Create drawing {name}"):
            (drawing,) = self._require_backend().create_drawings(model, name=name)
            return drawing

    def inspect_drawing(self, drawing: Drawing) -> dict[str, object]:
        """Inspect one drawing without exporting it."""
        with self._operation(f"Inspect drawing {drawing.name}"):
            return self._require_backend().inspect_drawing(drawing)

    def set_export_dir(self, directory: Path | str) -> None:
        """Set the root for relative file exports; do not write anything yet."""
        from pathlib import Path

        self._export_dir = Path(directory).resolve()

    def export(
        self,
        source: ExportSource,
        path: Path | str | None = None,
        *,
        format: str | None = None,
        view: str = "iso",
        width: int = 800,
        height: int = 600,
        grid: bool = False,
        axes: bool = False,
        quality: str | None = None,
        chord_mm: float | None = None,
    ) -> Path | bytes:
        """Export synchronously to an absolute file path or in-memory bytes.

        A filename selects the format by its extension. Without a filename,
        format is required. Render options apply to design PNG only.
        Mesh quality or chord_mm applies to STL only, and they are exclusive.
        """
        destination = None
        if path is not None:
            from pathlib import Path

            destination = ((self._export_dir or Path.cwd()) / Path(path)).resolve()
        with self._operation(f"Export {destination or format}"):
            data = self._require_backend().export(
                source,
                destination,
                format=format,
                view=view,
                width=width,
                height=height,
                grid=grid,
                axes=axes,
                quality=quality,
                chord_mm=chord_mm,
            )
            if destination is not None:
                return destination
            if not isinstance(data, bytes):
                raise ForgeError(
                    "BACKEND_INVALID_RESPONSE",
                    "Expected export bytes.",
                    "backend_execution",
                )
            return data

    def measure(self) -> tuple[BodyMeasurement, ...]:
        """Measure geometry in the active design."""
        with self._operation("Measure geometry"):
            return self._require_backend().measure()

    def save(self, path: Path | str) -> None:
        """Compatibility API: save the active native design to a chosen path."""
        from pathlib import Path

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
        """Compatibility API: capture a PNG to a chosen path."""
        from pathlib import Path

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

    @contextmanager
    def _model_imports(self) -> Iterator[None]:
        """Temporarily use the configured flat-file namespace of a trusted model."""
        if not self._import_paths:
            yield
            return

        import sys
        from importlib import invalidate_caches

        names = {
            entry.stem
            for directory in self._import_paths
            for entry in directory.glob("*.py")
            if entry.is_file()
            and entry.stem.isidentifier()
            and entry.stem != "__init__"
        }
        reserved = {"cbpf", *sys.builtin_module_names}
        reserved.update(getattr(sys, "stdlib_module_names", ()))
        if conflict := names.intersection(reserved):
            raise ForgeError(
                "INVALID_IMPORT_PATH",
                f"Reserved Python module name: {', '.join(sorted(conflict))}.",
                "model_load",
            )
        previous_path = sys.path[:]
        previous_bytecode = sys.dont_write_bytecode
        previous_modules = {
            name: module
            for name, module in tuple(sys.modules.items())
            if name.partition(".")[0] in names
        }
        try:
            for name in previous_modules:
                sys.modules.pop(name, None)
            sys.path[:0] = [str(directory) for directory in self._import_paths]
            sys.dont_write_bytecode = True
            invalidate_caches()
            yield
        finally:
            for name in tuple(sys.modules):
                if name.partition(".")[0] in names:
                    sys.modules.pop(name, None)
            sys.modules.update(previous_modules)
            sys.path[:] = previous_path
            sys.dont_write_bytecode = previous_bytecode

    def _read_model_file(self, path: Path) -> bytes:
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
            data = path.read_bytes()
        except OSError as error:
            diagnostic = ForgeError(
                "MODEL_FILE_READ_ERROR",
                f"{type(error).__name__}: {error}",
                "model_load",
                details={"exception_type": type(error).__name__},
            )
            diagnostic.locate(path)
            raise diagnostic from error
        return data

    @property
    def _logger(self) -> Logger:
        return self._run_log.logger if self._run_log else get_logger(__name__)

    def _start_log(self) -> None:
        if self._log_base is None or self._run_log is not None:
            return
        from cbpf.run_log import RunLog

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
                    import logging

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


__all__ = ["Forge"]
