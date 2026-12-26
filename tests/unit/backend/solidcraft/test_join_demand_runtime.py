"""Demand-only join-edge observation over a strict scripted transport."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.ir import BooleanIR, BoxIR, ModelIR, Shape3DIR


@pytest.mark.verifies("VER-JOINEDGE-DEMAND-RUNTIME", id="TEST-JOINEDGE-DEMAND-RUNTIME")
def test_ordinary_combine_does_not_query_join_provenance():
    """Given: A named base and a separately realized composite tool.
    When: Execute an ordinary neutral join over a strict native script.
    Then: Consume only the tool and issue no topology observation requests.
    """
    base = Shape3DIR(BoxIR(10, 10, 10), name="Base")
    lip = Shape3DIR(BoxIR(4, 4, 4), position=(5, 0, 0), name="Lip")
    extension = Shape3DIR(BoxIR(4, 4, 4), position=(8, 0, 0))
    tool = Shape3DIR(BooleanIR(lip, extension), name="Lip")
    model = ModelIR((Shape3DIR(BooleanIR(base, tool), name="Base"),))

    # Explicit wire expectations, independent of the translator's output.
    commands = [
        {
            "command": "solid.box",
            "params": {
                "length": 10,
                "width": 10,
                "height": 10,
                "corner": [-5, -5, -5],
                "operation": "new",
                "body_name": "Base",
            },
        },
        {
            "command": "solid.box",
            "params": {
                "length": 4,
                "width": 4,
                "height": 4,
                "corner": [3, -2, -2],
                "operation": "new",
                "body_name": "Lip",
            },
        },
        {
            "command": "solid.box",
            "params": {
                "length": 4,
                "width": 4,
                "height": 4,
                "corner": [6, -2, -2],
                "operation": "join",
                "targets": ["Lip"],
            },
        },
        {
            "command": "solid.combine",
            "params": {
                "operation": "join",
                "target": "Base",
                "tools": ["Lip"],
                "keep_tools": False,
            },
        },
    ]
    replies = [
        _bodies(["Base"], [], [], ["Base"]),
        _bodies(["Lip"], [], [], ["Base", "Lip"]),
        _bodies([], ["Lip"], [], ["Base", "Lip"]),
        _bodies([], ["Base"], ["Lip"], ["Base"]),
    ]
    path = Path(__file__).resolve().parents[4] / "examples/connector-fixture.json"
    exchanges = json.loads(path.read_text(encoding="utf-8"))[:2]
    for index, (command, reply) in enumerate(zip(commands, replies, strict=True), 2):
        exchanges.append(
            {
                "request": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "method": "tools/call",
                    "params": {"name": "execute", "arguments": command},
                },
                "response": {
                    "jsonrpc": "2.0",
                    "id": index,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(reply)}]
                    },
                },
            }
        )
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    backend.open()
    try:
        result = backend.execute(model)
    finally:
        backend.close()

    assert result.simulated
    assert result.created_bodies == ("Base",)
    assert [command.to_dict() for command in backend.last_commands] == commands


def _bodies(created, changed, removed, live):
    return {
        "created_bodies": created,
        "changed_bodies": changed,
        "removed_bodies": removed,
        "bodies": live,
    }
