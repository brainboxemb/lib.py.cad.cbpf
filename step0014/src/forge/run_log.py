"""Own one opt-in Forge logging session and its diagnostic files."""

import json
import logging
from datetime import datetime
from pathlib import Path

from forge.shared.diagnostics import ForgeError


class RunLog:
    """Own a unique directory, standard log handler and diagnostic records."""

    def __init__(self, base: Path, level: int) -> None:
        """Reserve a directory and initialize the user-facing evidence."""
        self.directory = self._reserve(base)
        self.logger = logging.Logger("forge.session", level)
        self.logger.parent = logging.getLogger("forge")
        self._diagnostics: list[dict[str, object]] = []
        self._handler = _FileHandler(
            self.directory / "forge.log", mode="x", encoding="utf-8"
        )
        self._handler.setFormatter(
            logging.Formatter("%(asctime)s %(levelname)-7s %(message)s")
        )
        self.logger.addHandler(self._handler)
        try:
            self._write_diagnostics()
            self.logger.info("Session started: %s", self.directory)
        except Exception:
            self.close()
            raise

    def record(self, error: ForgeError) -> None:
        """Persist a diagnostic independently of text log filtering."""
        self._diagnostics.append({**error.to_dict(), "severity": "ERROR"})
        self._write_diagnostics()
        self.logger.error("%s [%s] %s", error.phase, error.code, error)

    def close(self) -> None:
        """Release only this session's own file handler."""
        try:
            self.logger.info("Session closed")
        finally:
            self.logger.removeHandler(self._handler)
            self._handler.close()

    def _write_diagnostics(self) -> None:
        path = self.directory / "diagnostics.json"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(
            json.dumps(self._diagnostics, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)

    @staticmethod
    def _reserve(base: Path) -> Path:
        base.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        index = 0
        while True:
            name = stamp if index == 0 else f"{stamp}-{index:02d}"
            directory = base / name
            try:
                directory.mkdir()
            except FileExistsError:
                index += 1
            else:
                return directory


class _FileHandler(logging.FileHandler):
    def handleError(self, record: logging.LogRecord) -> None:
        raise ForgeError(
            "LOG_WRITE_FAILED", "Cannot write Forge log.", "logging"
        )
