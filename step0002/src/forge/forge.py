"""Top-level Forge application."""

import re
import runpy
import traceback
from pathlib import Path

from forge.backend import Backend, ExecutionResult
from forge.diagnostics import ForgeError
from forge.frontend.model import Model
from forge.ir.model import ModelIR


class Forge:
    """Load CAD model files independently of concrete geometry or backend."""

    def load_model(self, path: Path) -> ModelIR:
        """Execute a trusted Python file defining a Model named model.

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
            namespace = runpy.run_path(str(path))
            if "model" not in namespace:
                raise ForgeError(
                    "MODEL_MISSING",
                    "Define a variable named model containing a Model object.",
                    "model_load",
                )
            model = namespace["model"]
            if not isinstance(model, Model):
                raise ForgeError(
                    "MODEL_INVALID_TYPE",
                    "The variable model must contain a Model object.",
                    "model_load",
                    details={"actual_type": type(model).__name__},
                )
            return model.to_ir()
        except ForgeError as error:
            error.locate(path, self._source_line(path, error))
            raise
        except Exception as error:
            diagnostic = self._diagnostic(path, error)
            raise diagnostic from error

    def execute(
        self, model: ModelIR, backend: Backend, output: Path
    ) -> ExecutionResult:
        """Execute model intent with an explicitly selected backend."""
        return backend.execute(model, output)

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
