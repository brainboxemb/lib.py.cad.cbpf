"""Native SolidCraft MCP protocol configuration."""

from forge.backend.core.mcp_session import McpSession
from forge.backend.core.transport import Connector
from forge.shared.logging import Logger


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
