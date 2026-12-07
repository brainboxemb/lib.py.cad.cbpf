"""SolidCraft process startup over shared line transport."""

from __future__ import annotations

from typing import TYPE_CHECKING

from cbpf.backend.core.transport import Connector, ProcessConnector

if TYPE_CHECKING:
    from pathlib import Path

__all__ = ["Connector", "SolidCraftConnector"]


class SolidCraftConnector(ProcessConnector):
    """Own SolidCraft-specific startup arguments."""

    def __init__(
        self,
        command: tuple[str, ...],
        workspace: Path,
        timeout: float = 60.0,
        *,
        allowed_paths: tuple[str, ...] = (),
    ) -> None:
        """Configure native startup using explicit trusted host directory grants.

        Additional roots grant general native file access, not just font access.
        The connector does not read host environment or discover directories.
        """
        flags = tuple(
            value for path in allowed_paths for value in ("--allow-path", path)
        )
        super().__init__(
            (*command, "mcp", "--headless", "--allow-path", str(workspace), *flags),
            timeout=timeout,
            label="SolidCraft",
        )
