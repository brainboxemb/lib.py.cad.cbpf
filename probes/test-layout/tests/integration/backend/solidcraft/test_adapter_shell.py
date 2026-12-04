"""Direct adapter boundary: inward shell geometry and exact open ends."""

import pytest

from forge.ir import BoxIR, ModelIR, ShapeIR, ShellIR
from forge.shared.geometry import Faces


def test_adapter_rectangular_shell(native_backend):
    """Verify wall material through the isolated adapter.

    Given: An 80 x 50 x 30 mm box and a 2 mm inward shell open at both Z ends.
    When: SolidCraftBackend executes the typed ShellIR.
    Then: One closed solid retains outer bounds and the annular wall volume.
    """
    source = ShapeIR(BoxIR(80, 50, 30), name="Tube")
    shell = ShellIR(source, 2, (Faces.TOP, Faces.BOTTOM))
    native_backend.execute(ModelIR((ShapeIR(shell),)))
    (body,) = native_backend.measure()

    assert body.closed
    assert body.minimum == pytest.approx((-40, -25, -15))
    assert body.maximum == pytest.approx((40, 25, 15))
    assert body.volume_mm3 == pytest.approx((80 * 50 - 76 * 46) * 30)
    assert sum(
        item.to_dict()["command"] == "solid.shell"
        for item in native_backend.last_commands
    ) == 1
