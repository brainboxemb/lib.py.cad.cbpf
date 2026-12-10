"""Geometry after editing translation and rotation parameters in SolidCraft."""

import json

import pytest

from cbpf import Box, Parameter
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["move", "at", "rotate", "compound_rotate"])
def test_edit_parameter_transform(kind, native_case, native_query):
    """Given: A box with an editable translation or rotation parameter.
    When: Change that parameter through the SolidCraft command interface.
    Then: Body identity and volume remain; the bounds match the new placement.
    """
    output, command = native_case(f"parameter_{kind}")
    if kind == "move":
        shape = Box(20, 10, 4).move(x=Parameter("offset_mm", 0))
        name, value = "offset_mm", 30
        minimum, maximum = (20, -5, -2), (40, 5, 2)
    elif kind == "at":
        shape = Box(20, 10, 4).move(x=10).at(x=Parameter("offset_mm", 30))
        name, value = "offset_mm", 50
        minimum, maximum = (40, -5, -2), (60, 5, 2)
    elif kind == "rotate":
        shape = Box(20, 10, 4).move(x=30).rotate(z=Parameter("angle_deg", 10))
        name, value = "angle_deg", 90
        minimum, maximum = (25, -10, -2), (35, 10, 2)
    else:
        shape = Box(20, 10, 4).rotate(x=90, z=Parameter("angle_deg", 10))
        name, value = "angle_deg", 90
        minimum, maximum = (-2, -10, -5), (2, 10, 5)
    model = ModelIR((shape.to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            (before,) = forge.measure()
            assert before.closed
            assert before.volume_mm3 == pytest.approx(800)
            changed = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            (after,) = forge.measure()
            assert after.name == before.name
            assert after.closed
            assert after.volume_mm3 == pytest.approx(800)
            assert after.minimum == pytest.approx(minimum, abs=1e-6)
            assert after.maximum == pytest.approx(maximum, abs=1e-6)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
