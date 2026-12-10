"""Scripted direct host contract; real WIT qualification is separate."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from cbpf import ForgeError
from cbpf.backend.solidcraft import EmbeddedConnector, SolidCraftBackend
from cbpf.backend.solidcraft.drawing import NativeDrawing, export_native_drawing
from cbpf.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_embedded_box_uses_shared_backend_and_observed_identity():
    exchange = json.loads((STEP / "examples/connector-fixture.json").read_text())[-1]
    expected = exchange["request"]["params"]["arguments"]
    reply = exchange["response"]["result"]["content"][0]["text"]
    calls = []

    def host(command, params):
        calls.append({"command": command, "params": json.loads(params)})
        return reply

    connector = EmbeddedConnector(host)
    backend = SolidCraftBackend(connector=connector)
    forge = Forge()
    forge.configure_backend(backend)
    model = forge.load_model("from cbpf import Box\nmodel = Box(60,40,10)")
    with forge:
        result = forge.execute(model)
        assert result.created_bodies == ("FixtureBody",)
        assert backend.last_commands[0].to_dict() == expected
        assert calls == [expected]
    assert backend.trace == (
        {"native_request": expected},
        {"native_response": json.loads(reply)},
    )
    assert not result.simulated  # The adapter does not invent a simulation flag.
    assert result.execution_id == "embedded-1"


@pytest.mark.parametrize(
    "reply,code",
    [
        ("not JSON", "BACKEND_INVALID_RESPONSE"),
        ("[]", "BACKEND_INVALID_RESPONSE"),
        ('{"error":"rejected"}', "BACKEND_COMMAND_FAILED"),
        ('{"error":{"code":17,"message":"rejected"}}', "BACKEND_COMMAND_FAILED"),
        (
            '{"created_bodies":[],"changed_bodies":[],"removed_bodies":[],"bodies":[]}',
            "BACKEND_INVALID_RESPONSE",
        ),
    ],
)
def test_embedded_failures_preserve_diagnostics(reply, code):
    backend = SolidCraftBackend(connector=EmbeddedConnector(lambda *_: reply))
    forge = Forge()
    forge.configure_backend(backend)
    ir = forge.load_model("from cbpf import Box\nmodel = Box(60,40,10)")
    with forge:
        with pytest.raises(ForgeError) as caught:
            forge.execute(ir)
        assert caught.value.code == code
        assert caught.value.details["backend"] == "solidcraft"
        with pytest.raises(ForgeError) as second:
            forge.execute(ir)
        assert second.value.code == "BACKEND_SESSION_FAILED"


def test_permission_denial_and_guest_scope():
    calls = []

    def host(command, params):
        calls.append(command)
        raise PermissionError("host permission denied")

    connector = EmbeddedConnector(host)
    with pytest.raises(ForgeError) as caught:
        connector.call("execute", {"command": "solid.box", "params": {}})
    assert caught.value.code == "BACKEND_NOT_OPEN"
    connector.open()
    with pytest.raises(ForgeError) as caught:
        connector.call("execute", {"command": "solid.box", "params": {}})
    assert caught.value.code == "BACKEND_PERMISSION_DENIED"
    assert caught.value.details["operation"] == "solid.box"
    for operation in ("save", "screenshot"):
        with pytest.raises(ForgeError) as caught:
            connector.call(operation, {})
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    connector.close()
    assert calls == ["solid.box"]


def test_embedded_backend_import_and_execute_without_os_adapters():
    """Given: A host with no CBPF-accessible OS or native process adapters.
    When: Import and execute a model using an injected direct connector.
    Then: The embedded result remains valid without host OS policy access.
    """
    script = """
import builtins
import json
original = builtins.__import__
def restricted(name, globals=None, locals=None, fromlist=(), level=0):
    root = name.split('.')[0]
    caller = (globals or {}).get('__name__', '')
    if root in ('logging', 'pathlib', 'subprocess', 'tempfile',
                'queue', 'threading', 'uuid') or (
        root == 'os' and (caller == 'cbpf' or caller.startswith('cbpf.'))
    ):
        raise AssertionError('Standalone import: ' + name)
    return original(name, globals, locals, fromlist, level)
builtins.__import__ = restricted
from cbpf import ForgeError
from cbpf.forge import Forge
from cbpf.backend.solidcraft import EmbeddedConnector, SolidCraftBackend
def host(command, args):
    assert command == 'solid.box'
    return json.dumps({'created_bodies':['HostBody'], 'changed_bodies':[],
                       'removed_bodies':[], 'bodies':['HostBody']})
f = Forge()
f.configure_backend(SolidCraftBackend(connector=EmbeddedConnector(host)))
ir = f.load_model('from cbpf import Box\\nmodel = Box(60,40,10)')
with f:
    design = f.execute(ir)
    assert design.created_bodies == ('HostBody',)
    for format in ('sc', 'step', 'stl', 'png'):
        try:
            f.export(design, format=format)
        except ForgeError as error:
            assert error.code == 'BACKEND_UNSUPPORTED_OPERATION'
        else:
            raise AssertionError('Host-owned export was not rejected')
def artifact(tool, args, kind):
    assert kind == 'step'
    assert tool == 'execute'
    assert args == {'command':'file.export', 'params':{'format':'step'}}
    return b'ISO-10303-21;'
f = Forge()
f.configure_backend(SolidCraftBackend(
    connector=EmbeddedConnector(host, memory_export=artifact)))
ir = f.load_model('from cbpf import Box\\nmodel = Box(60,40,10)')
with f:
    design = f.execute(ir)
    assert f.export(design, format='step') == b'ISO-10303-21;'
"""
    subprocess.run([sys.executable, "-c", script], check=True)


def test_timeline_inspection_preserves_nullable_feature_diagnostics():
    native = {
        "id": 4,
        "type": "hole",
        "name": "Hole1",
        "error": None,
        "warning": None,
        "rolled_back": False,
        "suppressed": False,
    }
    raw = json.dumps(native)
    connector = EmbeddedConnector(lambda *_: raw)
    connector.open()
    try:
        result = connector.call(
            "execute", {"command": "timeline.inspect", "params": {"feature": 4}}
        )
        assert result == {"content": [{"type": "text", "text": raw}]}
        assert connector.trace[-1] == {"native_response": native}
    finally:
        connector.close()


@pytest.mark.parametrize(
    "kind, options, tool, args, data",
    [
        ("sc", {}, "save", {"overwrite": True}, b"native bytes"),
        (
            "step",
            {},
            "execute",
            {"command": "file.export", "params": {"format": "step"}},
            b"ISO-10303-21;",
        ),
        (
            "stl",
            {"quality": "fine"},
            "execute",
            {"command": "file.export", "params": {"format": "stl", "quality": "fine"}},
            b"mesh bytes",
        ),
        (
            "png",
            {"view": "top", "width": 320, "height": 200},
            "screenshot",
            {"view": "top", "width": 320, "height": 200, "grid": False, "axes": False},
            b"\x89PNG\r\n\x1a\nimage",
        ),
    ],
)
def test_embedded_design_export_returns_exact_host_bytes(
    kind, options, tool, args, data
):
    """Given an active embedded design, export through the host without a path."""
    calls = []

    def host(command, params):
        assert command == "solid.box"
        return json.dumps(
            {
                "created_bodies": ["Box"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["Box"],
            }
        )

    def artifact(name, arguments, format):
        calls.append((name, arguments, format))
        return data

    forge = Forge()
    forge.configure_backend(
        SolidCraftBackend(connector=EmbeddedConnector(host, memory_export=artifact))
    )
    model = forge.load_model("from cbpf import Box\nmodel = Box(60,40,10)")
    with forge:
        result = forge.execute(model)
        assert forge.export(result, format=kind, **options) == data
        with pytest.raises(ForgeError) as caught:
            forge.export(result, path=f"output.{kind}")
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
    assert calls == [(tool, args, kind)]


@pytest.mark.parametrize(
    "kind, data",
    [("step", b""), ("step", "not bytes"), ("png", b"bad"), ("pdf", b"bad")],
)
def test_embedded_artifact_service_rejects_invalid_bytes(kind, data):
    connector = EmbeddedConnector(lambda *_: "{}", memory_export=lambda *_: data)
    connector.open()
    with pytest.raises(ForgeError) as caught:
        connector.export_memory("execute", {}, kind)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"


def test_embedded_artifact_service_requires_active_grant_and_preserves_denial():
    def denied(*args):
        raise PermissionError("host denied")

    connector = EmbeddedConnector(lambda *_: "{}", memory_export=denied)
    with pytest.raises(ForgeError) as caught:
        connector.export_memory("execute", {}, "step")
    assert caught.value.code == "BACKEND_NOT_OPEN"
    connector.open()
    with pytest.raises(ForgeError) as caught:
        connector.export_memory("execute", {}, "step")
    assert caught.value.code == "BACKEND_PERMISSION_DENIED"
    connector.close()


@pytest.mark.parametrize("kind", ["png", "pdf"])
def test_embedded_drawing_export_preserves_observed_sheet_and_closes(kind):
    calls = []

    def call(command):
        calls.append(command.to_dict())
        return {"id": "drawing-id", "sheets": [{"id": "sheet-id"}]}

    def write(command):
        calls.append(command.to_dict())
        return b"host bytes"

    data = export_native_drawing(
        NativeDrawing("drawing-id", "sheet-id"), None, kind, call, write=write
    )
    params = {"sheet": "sheet-id", "format": kind}
    if kind == "png":
        params["dpi"] = 144
    assert data == b"host bytes"
    assert calls == [
        {"command": "drawing.open", "params": {"drawing": "drawing-id"}},
        {"command": "drawing.export", "params": params},
        {"command": "drawing.close", "params": {}},
    ]

    calls.clear()

    def fail(command):
        calls.append(command.to_dict())
        raise PermissionError("host denied")

    with pytest.raises(PermissionError):
        export_native_drawing(
            NativeDrawing("drawing-id", "sheet-id"), None, kind, call, write=fail
        )
    assert calls[-1] == {"command": "drawing.close", "params": {}}
