"""Qualify actual receiver-local native hole geometry."""

import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Depth, Hole, Parameter, Vector
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("depth", [Depth.THROUGH_ALL, 4])
def test_native_hole(depth):
    output, command = _runtime("native_hole_" + str(depth))
    body = Box(60, 40, 8, name="Plate") + Box(30, 30, 14).move(z=11)
    drilled = body - Hole(
        d=Parameter("hole_d_mm", 6), depth=depth, direction=Vector(0, 0, -1)
    ).at(0, 0, 18)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    length = 22 if depth is Depth.THROUGH_ALL else 4
    total = 60 * 40 * 8 + 30 * 30 * 14
    with forge:
        forge.execute(ModelIR((drilled.to_ir(),)))
        (before,) = forge.measure()
        assert before.name == "Plate"
        assert before.closed
        assert before.volume_mm3 == pytest.approx(total - math.pi * 9 * length)
        assert backend.last_commands[-1].to_dict()["command"] == "solid.hole"
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "hole_d_mm", "expression": 8}
        )
        assert changed["errors"] == []
        (after,) = fresh.measure()
        assert after.volume_mm3 == pytest.approx(total - math.pi * 16 * length)
