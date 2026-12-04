"""Verify bounded Mitcad preflight and strict shared protocol behavior."""

import json

import pytest

from forge import Anchor, Box, ForgeError, Hole, Parameter, Sphere
from forge.backend.mitcad import MitcadBackend
from forge.backend.mitcad.plan import Plan, half_corner
from forge.backend.mitcad.session import MitcadSession
from forge.backend.mitcad.topology import select_face
from forge.backend.stub_connector import StubConnector
from forge.forge import Forge
from forge.ir.model import ModelIR
from forge.ir.shape import Face
from forge.shared.geometry import Faces


def test_preflight_retains_exact_source_chain_and_scalar():
    box = Box(60, 40, Parameter("height_mm", 10), anchor=Anchor.BOTTOM)
    rounded = box.fillet(2)
    drilled = rounded + Hole(d=Parameter("bore_mm", 6)).on(rounded.top)
    plan = Plan.from_model(ModelIR((drilled.to_ir(),)))
    assert plan.shapes == (box.to_ir(), rounded.to_ir(), drilled.to_ir())
    assert plan.shapes[1] is rounded.to_ir()
    assert {parameter.name for parameter in plan.parameters} == {
        "height_mm",
        "bore_mm",
    }
    assert half_corner(box.to_ir().geometry.length) == -30
    assert half_corner(plan.parameters[0]) == f"-({plan.parameters[0].name}) / 2"


@pytest.mark.parametrize(
    "model",
    [
        Box(10, 10, 10),
        Box(10, 10, 10, anchor=Anchor.BOTTOM).move(x=1),
        Sphere(10),
        Box(10, 10, 10, anchor=Anchor.BOTTOM).chamfer(1),
        Box(10, 10, 10, anchor=Anchor.BOTTOM).fillet(Parameter("r_mm", 1)),
    ],
)
def test_unsupported_preflight_does_not_mutate_native_document(model):
    connector = StubConnector(_open() + [_close(3)])
    backend = MitcadBackend(connector=connector)
    forge = Forge()
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert not any(
        item.get("request", {}).get("params", {}).get("name") == "model_command"
        for item in backend.trace
    )


def test_actual_face_aliases_use_shared_ambiguity_policy():
    box = Box(60, 40, 10, anchor=Anchor.BOTTOM)
    reference = Face(box.to_ir(), Faces.TOP)
    top = {
        "names": ["F7:top", "F2:top"],
        "surface": "plane",
        "origin": [0, 0, 10],
        "normal": [0, 0, 1],
    }
    name, point = select_face(reference, "F2.b0", [top])
    assert name in top["names"] and point == (0, 0, 10)
    with pytest.raises(ForgeError) as caught:
        select_face(reference, "F2.b0", [top, {**top, "names": ["F8:top"]}])
    assert caught.value.code == "AMBIGUOUS_FACE"
    with pytest.raises(ForgeError) as caught:
        select_face(reference, "F2.b0", [])
    assert caught.value.code == "FACE_NOT_FOUND"


@pytest.mark.parametrize(
    "payload,code",
    [
        ({"isError": True}, "BACKEND_COMMAND_FAILED"),
        ({"content": []}, "BACKEND_INVALID_RESPONSE"),
        (
            {
                "structuredContent": {"document": "D1"},
                "content": [{"type": "text", "text": '{"document":"D2"}'}],
            },
            "BACKEND_INVALID_RESPONSE",
        ),
    ],
)
def test_mitcad_tool_payload_validation(payload, code):
    exchanges = _open()
    exchanges[-1]["response"]["result"] = payload
    session = MitcadSession(StubConnector(exchanges))
    session.open()
    try:
        with pytest.raises(ForgeError) as caught:
            session.tool("document_create", {})
        assert caught.value.code == code
    finally:
        session.close()


def _open():
    return [
        {
            "request": {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-11-25",
                    "capabilities": {},
                    "clientInfo": {"name": "forge-dev", "version": "0.1.0"},
                },
            },
            "response": {
                "jsonrpc": "2.0",
                "id": 1,
                "result": {"protocolVersion": "2025-11-25"},
            },
        },
        {"request": {"jsonrpc": "2.0", "method": "notifications/initialized"}},
        _exchange(2, "document_create", {}, {"document": "D1"}),
    ]


def _close(request_id):
    return _exchange(
        request_id,
        "document_close",
        {"document": "D1", "discard": True},
        {"closed": True},
    )


def _exchange(request_id, name, arguments, payload):
    return {
        "request": {
            "jsonrpc": "2.0",
            "id": request_id,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        },
        "response": {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "structuredContent": payload,
                "content": [{"type": "text", "text": json.dumps(payload)}],
            },
        },
    }
