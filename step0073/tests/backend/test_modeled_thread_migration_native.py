"""Open and preserve a published 0.53 modeled-thread design."""

import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "modeled_thread_053.sc"


def test_open_and_resave_previous_modeled_thread():
    output, command = _runtime("modeled_thread_migration")
    original = output / "original_053.sc"
    original.write_bytes(FIXTURE.read_bytes())
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        _query(backend, "doc.open", {"path": str(original)})
        before = forge.measure()
        (body,) = before
        assert body.closed
        assert body.name == "Plate"
        assert body.minimum == pytest.approx((-10, -10, -5))
        assert body.maximum == pytest.approx((10, 10, 5))
        assert 4000 - math.pi * 3**2 * 6 < body.volume_mm3
        assert body.volume_mm3 < 4000 - math.pi * 2.5**2 * 6
        forge.save(output / "migrated_0541.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "migrated_0541.sc")})
        (after,) = fresh.measure()
        assert after.closed
        assert after.name == body.name
        assert after.minimum == pytest.approx(body.minimum)
        assert after.maximum == pytest.approx(body.maximum)
        assert after.volume_mm3 == pytest.approx(body.volume_mm3, rel=1e-8)
    assert original.read_bytes() == FIXTURE.read_bytes()
