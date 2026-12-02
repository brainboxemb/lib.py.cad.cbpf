"""Wire-level tests for interleaved JSON-RPC notifications."""

import json
from pathlib import Path

import pytest

from forge import Box, ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]
NOTE = {"jsonrpc": "2.0", "method": "notifications/resources/list_changed"}


def test_notifications_are_not_responses():
    exchanges = _fixture()
    progress = {
        "jsonrpc": "2.0",
        "method": "notifications/progress",
        "params": {"progressToken": 1, "progress": 1},
    }
    exchanges[-1]["notifications"] = [NOTE, progress]
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((Box(60, 40, 10).to_ir(),)))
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
)
def test_invalid_or_mismatched_message_still_fails(message):
    exchanges = _fixture()
    exchanges[-1]["response"] = message
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((Box(60, 40, 10).to_ir(),)))
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert caught.value.details["native_response"] == message


def test_notification_flood_is_bounded():
    exchanges = _fixture()
    exchanges[-1]["notifications"] = [NOTE] * 1025
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(exchanges)))
    with forge, pytest.raises(ForgeError, match="Too many notifications"):
        forge.execute(ModelIR((Box(60, 40, 10).to_ir(),)))


def _fixture():
    return json.loads((STEP / "examples/connector-fixture.json").read_text())
