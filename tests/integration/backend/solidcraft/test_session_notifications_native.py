"""Native adapter protocol: asynchronous notification and response identity."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR


def test_native_notifications_preserve_reply_and_body_identity(
    native_case, native_session
):
    """Observe genuine runtime notifications without an authoring or engine layer.

    Given: Neutral IR for a 60 x 40 x 10 mm box.
    When: The adapter executes, measures and saves the real native body.
    Then: The returned identity and closed volume agree and the wire trace
          contains a resources/list_changed notification.
    """
    output, command = native_case("native_session_notifications")
    with native_session(output, command) as backend:
        (name,) = backend.execute(
            ModelIR((Shape3DIR(BoxIR(60, 40, 10)),))
        ).created_bodies
        (body,) = backend.measure()
        assert body.name == name and body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        backend.save(output / "model.sc")

    notifications = [
        entry["notification"] for entry in backend.trace if "notification" in entry
    ]
    assert any(
        note["method"] == "notifications/resources/list_changed"
        for note in notifications
    )
