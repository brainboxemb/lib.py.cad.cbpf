"""SolidCraft process startup over shared line transport."""

from __future__ import annotations

from typing import TYPE_CHECKING

from forge.backend.core.transport import Connector, ProcessConnector

if TYPE_CHECKING:
    from pathlib import Path

__all__ = ["Connector", "SolidCraftConnector"]


class SolidCraftConnector(ProcessConnector):
    """Own SolidCraft-specific startup arguments."""

    def __init__(
        self, command: tuple[str, ...], workspace: Path, timeout: float = 60.0
    ) -> None:
        """Configure native startup or negotiated protocol on shared infrastructure."""
        super().__init__(
            (*command, "mcp", "--headless", "--allow-path", str(workspace)),
            timeout=timeout,
            label="SolidCraft",
        )
