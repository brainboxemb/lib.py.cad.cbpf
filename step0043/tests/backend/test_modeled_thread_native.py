"""Separate heavier native qualification of physical tapped thread geometry."""

import math

import pytest
from test_parameters_native import _runtime

from forge import Box, ThreadedHole, Vector
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_modeled_thread_removes_additional_material():
    output, command = _runtime("hole_modeled_thread")
    plate = Box(20, 20, 10, name="Plate")
    model = plate - ThreadedHole(
        thread="M6",
        depth=6,
        thread_depth=4,
        modeled=True,
        hand="left",
        ease_out="short",
        direction=Vector(0, 0, -1),
    ).at(0, 0, 5)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed
        assert body.name == "Plate"
        assert 4000 - math.pi * 3**2 * 6 < body.volume_mm3
        assert body.volume_mm3 < 4000 - math.pi * 2.5**2 * 6
        forge.save(output / "model.sc")
