"""Native SolidCraft MCP protocol configuration."""

from typing import Any

from cbpf.backend.core.mcp_session import McpSession
from cbpf.backend.core.transport import Connector
from cbpf.shared.logging import Logger


class SolidCraftSession(McpSession):
    """Negotiate the qualified SolidCraft protocol over a line connector."""

    def __init__(self, connector: Connector, logger: Logger | None = None) -> None:
        """Configure native startup or negotiated protocol on shared infrastructure."""
        super().__init__(
            connector,
            logger,
            protocol="2025-06-18",
            backend="solidcraft",
            label="SolidCraft",
        )
        self.document_generation = 0

    def call(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Invalidate result handles on document replacement without extra queries."""
        operation = arguments.get("command", name)
        if operation in ("file.new", "file.open", "doc.new", "doc.open", "new", "open"):
            self.document_generation += 1
        return super().call(name, arguments)
