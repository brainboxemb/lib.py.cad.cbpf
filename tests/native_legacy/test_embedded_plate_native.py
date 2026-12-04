"""Exercise direct callback normalization against actual CLI-backed native CAD.

This is not a WIT/GUI host acceptance test. The host owns the native session,
document save and reopen; the embedded connector receives real native JSON.
"""

import json
from pathlib import Path

from test_consumer_plate_native import _verify
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import EmbeddedConnector, SolidCraftBackend
from forge.backend.solidcraft.connector import SolidCraftConnector
from forge.backend.solidcraft.session import SolidCraftSession
from forge.forge import Forge


def test_native_plate_through_embedded_callback():
    output, command = _runtime("embedded_consumer_plate")
    source = Path(__file__).resolve().parents[2] / "examples/consumer_plate/model.py"
    design = output / "model.sc"
    host = SolidCraftSession(SolidCraftConnector(command, output))
    host.open()
    try:
        forge, backend = _guest(host)
        model = forge.load_file_model(source)
        with forge:
            result = forge.execute(model)
            assert result.execution_id == "embedded-1"
            _verify(forge, backend, 10, 70, 30)
            assert any(
                "error" in record.get("native_response", {})
                and record["native_response"]["error"] is None
                and record["native_response"].get("type") == "hole"
                for record in backend.trace
            )
            host.call("save", {"path": str(design.resolve()), "overwrite": True})
        (output / "embedded-session.json").write_text(
            json.dumps(backend.trace, indent=2)
        )
    finally:
        host.close()

    reopened = SolidCraftSession(SolidCraftConnector(command, output))
    reopened.open()
    try:
        reopened.call(
            "execute",
            {"command": "doc.open", "params": {"path": str(design.resolve())}},
        )
        fresh, backend = _guest(reopened)
        with fresh:
            _verify(fresh, backend, 10, 70, 30)
            for name, value, expected in (
                ("thickness_mm", 12, (12, 70, 30)),
                ("hole_spacing_x_mm", 60, (12, 60, 30)),
                ("hole_spacing_y_mm", 40, (12, 60, 40)),
            ):
                changed = _query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                _verify(fresh, backend, *expected)
        (output / "embedded-reopen.json").write_text(
            json.dumps(backend.trace, indent=2)
        )
    finally:
        reopened.close()


def _guest(host):
    def run(operation, arguments):
        result = host.call(
            "execute", {"command": operation, "params": json.loads(arguments)}
        )
        return result["content"][0]["text"]

    backend = SolidCraftBackend(connector=EmbeddedConnector(run))
    forge = Forge()
    forge.configure_backend(backend)
    return forge, backend
