"""Native applied pattern bindings consume observed feature result identities."""

import json
from pathlib import Path

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.primitives3d import ConeIR, CylinderIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("kind", ["cylinder", "cone", "cylinder-join"])
@pytest.mark.parametrize("fault", [None, "id", "missing-name", "empty-name", "type"])
def test_direct_cut_pattern_uses_native_feature_response(kind, fault):
    """Given: A neutral applied cut or join with a native feature reply.
    When: Bind a subsequent pattern through a strict scripted transport.
    Then: Use the actual returned name, without inspect or a guessed name;
          reject malformed evidence before sending the pattern.
    """
    operation = "join" if kind == "cylinder-join" else "cut"
    kind = kind.split("-")[0]
    base = Shape3DIR(BoxIR(60, 40, 8), name="Plate")
    primitive = CylinderIR(5, 20) if kind == "cylinder" else ConeIR(5, 20, 2)
    tool = Shape3DIR(primitive, position=(-10, 0, 0))
    applied = Shape3DIR(BooleanIR(base, tool, operation))
    if operation == "join":
        intent = BodyPatternIR(
            applied,
            "rectangular",
            (2, 1),
            (12, 12),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            operation_refs=(0,),
        )
    else:
        intent = BodyPatternIR(
            applied, "linear", (2,), (12,), (1, 0, 0), operation_refs=(0,)
        )
    root = Shape3DIR(intent)

    box = {
        "command": "solid.box",
        "params": {
            "length": 60,
            "width": 40,
            "height": 8,
            "corner": [-30, -20, -4],
            "operation": "new",
            "body_name": "Plate",
        },
    }
    seed = {
        "command": f"solid.{kind}",
        "params": {
            "diameter": 5,
            "height": 20,
            "base": [-10, 0, -10],
            "axis": "Z",
            "operation": operation,
            "targets": ["Plate"],
        },
    }
    if kind == "cone":
        seed["params"]["top_diameter"] = 2
    pattern = {
        "command": "solid.pattern.rectangular",
        "params": {
            "alignment": "right",
            "reversed": False,
            "count1": 2,
            "spacing1": 12,
            "dir1": [1, 0, 0],
            "features": ["Actual Native Cut 42"],
        },
    }
    if operation == "join":
        pattern["params"].update(
            count2=1,
            spacing2=12,
            dir2=[0, 1, 0],
            alignment2="right",
            reversed2=False,
        )
    created = {
        "bodies": ["Plate"],
        "created_bodies": ["Plate"],
        "changed_bodies": [],
        "removed_bodies": [],
        "feature": 6,
        "name": "Box",
    }
    changed = {
        "bodies": ["Plate"],
        "created_bodies": [],
        "changed_bodies": ["Plate"],
        "removed_bodies": [],
        "feature": 42,
        "name": "Actual Native Cut 42",
    }
    if fault == "id":
        changed["feature"] = True
    elif fault == "missing-name":
        del changed["name"]
    elif fault == "empty-name":
        changed["name"] = ""
    elif fault == "type":
        changed["name"] = 42

    calls = [(box, created), (seed, changed)]
    if fault is None:
        calls.append((pattern, {**changed, "feature": 43, "name": "Pattern"}))
    fixture = Path(__file__).resolve().parents[4] / "examples/connector-fixture.json"
    exchanges = json.loads(fixture.read_text(encoding="utf-8"))[:2]
    for index, (command, reply) in enumerate(calls, 2):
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
        if fault is None:
            result = backend.execute(ModelIR((root,)))
            assert result.created_bodies == ("Plate",)
            assert result.simulated
            assert [item.to_dict() for item in backend.last_commands] == [
                box,
                seed,
                pattern,
            ]
        else:
            message = (
                "Missing named native feature identity"
                if fault == "id"
                else "Missing observed feature name"
            )
            with pytest.raises(ForgeError, match=message) as caught:
                backend.execute(ModelIR((root,)))
            assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    finally:
        backend.close()
