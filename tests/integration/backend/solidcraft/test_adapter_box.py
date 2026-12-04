"""Direct adapter boundary: neutral box intent to measured geometry."""

import pytest

from forge.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.verifies("VER-BOX-NATIVE-GEOMETRY", id="TEST-BOX-NATIVE-GEOMETRY")
def test_adapter_box_geometry(native_backend):
    """Realize the centered box without frontend or engine.

    Given: Neutral IR for a centered 60 x 40 x 10 mm box.
    When: The open SolidCraft adapter executes that IR.
    Then: One closed body has volume 24000 mm³ and exact centered bounds.
    """
    model = ModelIR((ShapeIR(BoxIR(60, 40, 10)),))
    result = native_backend.execute(model)
    (body,) = native_backend.measure()

    assert not result.simulated
    assert result.created_bodies == (body.name,)
    assert body.closed
    assert body.volume_mm3 == pytest.approx(60 * 40 * 10)
    assert body.minimum == pytest.approx((-30, -20, -5))
    assert body.maximum == pytest.approx((30, 20, 5))
