"""Mitcad-specific process launch over shared line transport."""

from pathlib import Path

from forge.backend.core.transport import ProcessConnector


class MitcadConnector(ProcessConnector):
    """Start the native MCP server in its own document workspace."""

    def __init__(
        self, command: tuple[str, ...], workspace: Path, timeout: float = 60.0
    ) -> None:
        """Configure native startup or negotiated protocol on shared infrastructure."""
        super().__init__(
            (*command, "mcp", "--workspace", str(workspace)),
            timeout=timeout,
            label="Mitcad",
        )
