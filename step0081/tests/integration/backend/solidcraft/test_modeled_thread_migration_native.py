"""Native adapter persistence: reopen a retained 0.53 modeled thread."""

import math
from pathlib import Path

import pytest

FIXTURE = Path(__file__).resolve().parents[3] / "fixtures" / "modeled_thread_053.sc"


def test_open_and_resave_previous_modeled_thread(
    native_case, native_session, native_query
):
    """Preserve historical thread geometry through the current native format.

    Given: A retained 0.53 plate with a modeled thread and known bounds.
    When: The adapter opens, saves in the current format and reopens it.
    Then: The closed Plate keeps identity, exact bounds and thread volume
          between the two independent cylinder limits, with no fixture change.
    """
    output, command = native_case("modeled_thread_migration")
    original = output / "original_053.sc"
    original.write_bytes(FIXTURE.read_bytes())
    with native_session(output, command) as backend:
        native_query(backend, "doc.open", {"path": str(original)})
        (body,) = backend.measure()
        assert body.closed
        assert body.name == "Plate"
        assert body.minimum == pytest.approx((-10, -10, -5))
        assert body.maximum == pytest.approx((10, 10, 5))
        assert 4000 - math.pi * 3**2 * 6 < body.volume_mm3
        assert body.volume_mm3 < 4000 - math.pi * 2.5**2 * 6
        backend.save(output / "migrated_0541.sc")

    with native_session(output, command, "reopen-session.json") as backend:
        native_query(
            backend, "doc.open", {"path": str(output / "migrated_0541.sc")}
        )
        (after,) = backend.measure()
        assert after.closed
        assert after.name == body.name
        assert after.minimum == pytest.approx(body.minimum)
        assert after.maximum == pytest.approx(body.maximum)
        assert after.volume_mm3 == pytest.approx(body.volume_mm3, rel=1e-8)
    assert original.read_bytes() == FIXTURE.read_bytes()
