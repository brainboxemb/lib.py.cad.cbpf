"""Observe native resource notifications without substituting a transport."""

import json

import pytest
from test_parameters_native import _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_notifications_preserve_reply_and_body_identity():
    output, command = _runtime("native_session_notifications")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    try:
        with forge:
            (body,) = forge.execute(ModelIR((Box(60, 40, 10).to_ir(),))).created_bodies
            (measured,) = forge.measure()
            assert measured.name == body and measured.closed
            assert measured.volume_mm3 == pytest.approx(24000)
            forge.save(output / "model.sc")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    notifications = [
        entry["notification"] for entry in backend.trace if "notification" in entry
    ]
    assert any(
        note["method"] == "notifications/resources/list_changed"
        for note in notifications
    )
