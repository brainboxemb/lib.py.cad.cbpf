"""Mitcad tool payloads and native document lifecycle."""

import json
from typing import Any

from forge.backend.core.mcp_session import McpSession
from forge.backend.core.transport import Connector
from forge.shared.diagnostics import ForgeError
from forge.shared.logging import Logger


class MitcadSession(McpSession):
    """Use Mitcad's structured tool content, not SolidCraft command payloads."""

    def __init__(self, connector: Connector, logger: Logger | None = None) -> None:
        """Configure native startup or negotiated protocol on shared infrastructure."""
        super().__init__(
            connector,
            logger,
            protocol="2025-11-25",
            backend="mitcad",
            label="Mitcad",
        )

    def tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Validate native structuredContent and optional textual equivalent."""
        result = self.call(name, arguments)
        data = result.get("structuredContent")
        if not isinstance(data, dict):
            raise _invalid("Missing Mitcad structuredContent.", result)
        content = result.get("content", [])
        if not isinstance(content, list):
            raise _invalid("Invalid Mitcad tool content.", result)
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                try:
                    decoded = json.loads(item["text"])
                except (KeyError, TypeError, ValueError):
                    continue
                if decoded != data:
                    raise _invalid(
                        "Mitcad textual and structured results differ.", result
                    )
        return data


def _invalid(message: str, response: object) -> ForgeError:
    return ForgeError(
        "BACKEND_INVALID_RESPONSE",
        message,
        "backend_execution",
        details={"native_response": response},
    )
