"""SolidCraft process startup over shared line transport."""

from pathlib import Path

from forge.backend.transport import Connector, ProcessConnector

__all__ = ["Connector", "SolidCraftConnector"]


class SolidCraftConnector(ProcessConnector):
    """Own SolidCraft-specific startup arguments."""

    def __init__(
        self, command: tuple[str, ...], workspace: Path, timeout: float = 60.0
    ) -> None:
        super().__init__(
            (*command, "mcp", "--headless", "--allow-path", str(workspace)),
            timeout=timeout,
            label="SolidCraft",
        )
