"""SolidCraft process startup over shared line transport."""

from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cbpf.backend.core.transport import Connector, ProcessConnector

if TYPE_CHECKING:
    from pathlib import Path

__all__ = ["Connector", "SolidCraftConnector"]


class SolidCraftConnector(ProcessConnector):
    """Own SolidCraft-specific startup arguments."""

    def __init__(
        self, command: tuple[str, ...], workspace: Path, timeout: float = 60.0
    ) -> None:
        """Configure native startup or negotiated protocol on shared infrastructure."""
        # Only the trusted host may opt into additional native file roots.
        # SolidCraft grants general file access within these roots, not just fonts.
        allowed = tuple(
            path
            for path in os.environ.get("CBPF_SOLIDCRAFT_ALLOWED_PATHS", "").split(
                os.pathsep
            )
            if path
        )
        flags = tuple(value for path in allowed for value in ("--allow-path", path))
        super().__init__(
            (*command, "mcp", "--headless", "--allow-path", str(workspace), *flags),
            timeout=timeout,
            label="SolidCraft",
        )
