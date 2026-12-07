"""Backend protocol/response handling with scripted transport, no CAD or Engine."""

import json
import os
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import (
    SolidCraftBackend,
    SolidCraftConnector,
    StubConnector,
)
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError

STEP = Path(__file__).resolve().parents[3]
NOTE = {"jsonrpc": "2.0", "method": "notifications/resources/list_changed"}


def test_notifications_are_not_responses():
    """Keep resource and progress notifications separate from the awaited reply.

    Given: A box command's scripted response preceded by two notifications.
    When: The backend executes neutral BoxIR over the transport.
    Then: It returns FixtureBody and retains the exact notifications and response.
    """
    exchanges = _fixture()
    progress = {
        "jsonrpc": "2.0",
        "method": "notifications/progress",
        "params": {"progressToken": 1, "progress": 1},
    }
    exchanges[-1]["notifications"] = [NOTE, progress]
    backend = SolidCraftBackend(connector=StubConnector(exchanges))

    backend.open()
    try:
        result = backend.execute(ModelIR((ShapeIR(BoxIR(60, 40, 10)),)))
    finally:
        backend.close()

    assert result.created_bodies == ("FixtureBody",)
    notifications = [
        entry["notification"] for entry in backend.trace if "notification" in entry
    ]
    assert notifications == [NOTE, progress]
    assert backend.trace[-1]["response"] == exchanges[-1]["response"]


@pytest.mark.parametrize(
    "message",
    [
        {**NOTE, "id": 99},
        {**NOTE, "result": {}},
        {**NOTE, "error": {}},
        {**NOTE, "params": 3},
        {**NOTE, "jsonrpc": "1.0"},
        {"jsonrpc": "2.0", "method": "server/request", "id": 2},
        {"jsonrpc": "2.0", "id": 99, "result": {}},
    ],
    ids=[
        "notification-id",
        "notification-result",
        "notification-error",
        "invalid-params",
        "wrong-version",
        "server-request",
        "wrong-reply-id",
    ],
)
def test_invalid_or_mismatched_message_still_fails(message):
    """Reject malformed or unrelated messages instead of accepting them as replies.

    Given: One invalid notification or response in place of the box reply.
    When: The backend awaits its response.
    Then: BACKEND_INVALID_RESPONSE identifies the exact offending message.
    """
    exchanges = _fixture()
    exchanges[-1]["response"] = message
    backend = SolidCraftBackend(connector=StubConnector(exchanges))

    backend.open()
    try:
        with pytest.raises(ForgeError) as caught:
            backend.execute(ModelIR((ShapeIR(BoxIR(60, 40, 10)),)))
    finally:
        backend.close()

    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert caught.value.details["native_response"] == message


def test_notification_flood_is_bounded():
    """Stop receiving after the bounded notification limit.

    Given: 1025 resource notifications before the box response.
    When: The backend attempts to obtain its pending response.
    Then: It rejects the flood; transport close reports the unread reply.
    """
    exchanges = _fixture()
    exchanges[-1]["notifications"] = [NOTE] * 1025
    backend = SolidCraftBackend(connector=StubConnector(exchanges))

    backend.open()
    with pytest.raises(ForgeError, match="Too many notifications"):
        backend.execute(ModelIR((ShapeIR(BoxIR(60, 40, 10)),)))

    with pytest.raises(ForgeError, match="unread response"):
        backend.close()


def _fixture():
    return json.loads((STEP / "examples/connector-fixture.json").read_text())


def test_solidcraft_connector_explicit_host_file_roots(tmp_path, monkeypatch):
    """Given: A default connector and an explicit trusted host path list.
    When: Construct the native process command for each setting.
    Then: Grant exactly the workspace and explicitly configured additional roots.
    """
    key = "CBPF_SOLIDCRAFT_ALLOWED_PATHS"
    monkeypatch.delenv(key, raising=False)
    connector = SolidCraftConnector(("solidcraft-cli",), tmp_path)
    expected = ("solidcraft-cli", "mcp", "--headless", "--allow-path", str(tmp_path))
    assert connector._command == expected

    roots = (str(tmp_path / "fonts"), str(tmp_path / "second"))
    monkeypatch.setenv(key, os.pathsep.join(roots))
    assert SolidCraftConnector(("solidcraft-cli",), tmp_path)._command == expected
    connector = SolidCraftConnector(
        ("solidcraft-cli",), tmp_path, allowed_paths=roots
    )
    assert connector._command == (
        *expected,
        "--allow-path",
        roots[0],
        "--allow-path",
        roots[1],
    )
