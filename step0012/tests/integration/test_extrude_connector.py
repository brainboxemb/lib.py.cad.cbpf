"""Exercise real extrusion lowering and JSON-RPC with a scripted connector."""

import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Circle2D, ForgeError, Rectangle2D
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]
RECTANGLE = ("c7", "c9", "c11", "c13")
CIRCLE = ("c21",)


@pytest.mark.parametrize(
    ("case", "name", "plane", "distance", "direction", "distance2", "selection"),
    [
        ("extrude_positive", "Profile1", "XY", 40, "positive", None, ()),
        ("extrude_negative", "Profile1", "XY", 40, "negative", None, ()),
        ("extrude_symmetric", "Profile1", "XY", 40, "symmetric", None, ()),
        ("extrude_interval", "Profile1", "XY", 30, "positive", 10, ()),
        ("extrude_xz", "Side", "XZ", 40, "positive", None, ()),
        ("extrude_tube", "Tube", "XY", 40, "positive", None, ()),
        ("extrude_cut", "Profile1", "XY", 40, "positive", None, (RECTANGLE,)),
        (
            "extrude_union", "Profile1", "XY", 40, "positive", None,
            (RECTANGLE, CIRCLE),
        ),
        ("extrude_intersection", "Profile1", "XY", 40, "positive", None, (CIRCLE,)),
    ],
)
def test_extrusion_connector(case, name, plane, distance, direction, distance2, selection):
    """Compare independently specified commands and observed result identities."""
    fixture = _fixture(case, name, plane, distance, direction, distance2, selection)
    folder = STEP / "examples" / case
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.simulated
    assert result.created_bodies == ("ObservedBody",)
    assert result.created_sketches == (71,)
    assert result.created_features == (93,)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / ("stub_" + case)
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        ),
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    ("exchange", "payload", "message"),
    [
        (2, {"name": "Profile1"}, "Invalid sketch identity"),
        (3, {"curves": ["c7", "c7", "c11", "c13"]}, "curve identities"),
        (4, {"sketch": 72, "profiles": 1}, "finished sketch"),
        (
            5,
            {
                "created_bodies": ["ObservedBody"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["ObservedBody"],
            },
            "feature identity",
        ),
    ],
)
def test_missing_or_ambiguous_native_identity(exchange, payload, message):
    """Reject invalid observations instead of guessing native identities."""
    fixture = _fixture("extrude_positive", "Profile1", "XY", 40, "positive", None, ())
    fixture[exchange]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    ir = forge.load_model(STEP / "examples/extrude_positive/model.py")
    with pytest.raises(ForgeError, match=message), forge:
        forge.execute(ir)


@pytest.mark.parametrize("offset", [20, 25, 30, 50])
def test_unqualified_planar_regions_fail_before_native_commands(offset):
    """Overlap, tangency and disconnected material must not be approximated."""
    initialization = _fixture(
        "extrude_positive", "Profile1", "XY", 40, "positive", None, ()
    )[:2]
    backend = SolidCraftBackend(connector=StubConnector(initialization))
    forge = Forge()
    forge.configure_backend(backend)
    profile = Rectangle2D(60, 40) - Circle2D(d=20).move(x=offset)
    with pytest.raises(ForgeError, match="strictly nested"), forge:
        forge.execute(ModelIR((profile.extrude(40).to_ir(),)))
    assert not backend.last_commands


def _fixture(case, name, plane, distance, direction, distance2, selection):
    # Authored protocol expectations: no calls into production translation.
    fixture = json.loads(
        (STEP / "examples/sketch_plate/connector-fixture.json").read_text()
    )[:2]
    _exchange(fixture, "sketch.create", {"name": name, "plane": plane}, {
        "sketch": 71, "name": name,
    })
    if case == "extrude_tube":
        for diameter, identity in ((10, "c21"), (8, "c31")):
            _exchange(fixture, "sketch.circle.center", {
                "center": [0, 0], "diameter": diameter,
            }, {"curves": [identity]})
    else:
        _exchange(fixture, "sketch.rectangle.center", {
            "center": [0, 0], "corner": [30, 20],
        }, {"curves": list(RECTANGLE)})
        if selection:
            _exchange(fixture, "sketch.circle.center", {
                "center": [0, 0], "diameter": 20,
            }, {"curves": list(CIRCLE)})
    _exchange(fixture, "sketch.finish", {}, {
        "sketch": 71, "profiles": 2 if selection or case == "extrude_tube" else 1,
    })
    params = {
        "sketch": 71, "distance": distance, "direction": direction, "operation": "new",
    }
    if distance2 is not None:
        params["distance2"] = distance2
    if selection:
        params["profiles"] = [{"curves": list(curves)} for curves in selection]
    _exchange(fixture, "solid.extrude", params, {
        "feature": 93,
        "created_bodies": ["ObservedBody"],
        "changed_bodies": [],
        "removed_bodies": [],
        "bodies": ["ObservedBody"],
    })
    return fixture


def _exchange(fixture, command, params, payload):
    identity = len(fixture)
    fixture.append({
        "request": {
            "jsonrpc": "2.0", "id": identity, "method": "tools/call",
            "params": {"name": "execute", "arguments": {
                "command": command, "params": params,
            }},
        },
        "response": {
            "jsonrpc": "2.0", "id": identity,
            "result": {"content": [{"type": "text", "text": json.dumps(payload)}]},
        },
    })
