"""Small optional logger contract, without requiring standalone OS modules."""

import sys
from typing import Protocol


class Logger(Protocol):
    """Logging surface used by the engine and backend."""

    def info(self, message: object, *args: object) -> None:
        """Receive an informational message."""

    def warning(self, message: object, *args: object) -> None:
        """Receive a warning."""

    def error(self, message: object, *args: object) -> None:
        """Receive a diagnostic."""


def get_logger(name: str) -> Logger:
    """Use installed logging when present, otherwise stay memory-only."""
    module = sys.modules.get("logging")
    if module is not None:
        return module.getLogger(name)
    return _SilentLogger()


class _SilentLogger:
    """No-op logger; exceptions are still delivered to the caller."""

    def info(self, message: object, *args: object) -> None:
        """Discard an informational message."""

    def warning(self, message: object, *args: object) -> None:
        """Discard a warning."""

    def error(self, message: object, *args: object) -> None:
        """Discard a log message."""
