"""Structured diagnostics for Python, CLI and future MCP consumers."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path


class ForgeError(Exception):
    """A failure with a stable code and optional model source location."""

    def __init__(
        self,
        code: str,
        message: str,
        phase: str,
        *,
        details: dict[str, object] | None = None,
    ) -> None:
        """Initialize an actionable diagnostic.

        Args:
            code: Stable machine-readable error code.
            message: Human-readable explanation.
            phase: Phase where the failure occurred.
            details: Additional structured context.
        """
        super().__init__(message)
        self.code = code
        self.phase = phase
        self.details = dict(details or {})
        self.location: dict[str, object] | None = None

    def locate(
        self, path: Path | str, line: int | None = None, column: int | None = None
    ) -> None:
        """Attach a known source location without overwriting existing context."""
        if self.location is not None:
            return
        self.location = {"path": str(path)}
        if line is not None:
            self.location["line"] = line
        if column is not None:
            self.location["column"] = column

    def to_dict(self) -> dict[str, object]:
        """Return the diagnostic for structured consumers."""
        result: dict[str, object] = {
            "code": self.code,
            "message": str(self),
            "phase": self.phase,
            "details": self.details,
        }
        if self.location is not None:
            result["location"] = self.location
        return result

    def render(self) -> str:
        """Return a concise human-readable diagnostic."""
        where = ""
        if self.location:
            where = str(self.location["path"])
            if "line" in self.location:
                where += f":{self.location['line']}"
            where += ": "
        return f"{where}ERROR [{self.code}] {self}"


def invalid_dimension(name: str, reason: str) -> ForgeError:
    """Construct a dimension diagnostic owned by geometry validation."""
    return ForgeError(
        "INVALID_DIMENSION",
        f"{name} must be {reason}.",
        "model_definition",
        details={"dimension": name},
    )
