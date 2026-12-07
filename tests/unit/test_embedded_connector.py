"""Scripted direct host contract; real WIT qualification is separate."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from cbpf import ForgeError
from cbpf.backend.solidcraft import EmbeddedConnector, SolidCraftBackend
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
