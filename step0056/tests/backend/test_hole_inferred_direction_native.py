"""Native omitted-direction drilling: actual receiver, not nominal bounds."""

import math

import pytest
from test_parameters_native import _runtime

from forge import Box, ForgeError, Hole
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("rotation", "entry"),
    [(0, (0, 0, 5)), (0, (0, 0, -5)), (90, (5, 0, 0)), (90, (-5, 0, 0))],
)
def test_inward_native_normal(rotation, entry):
    output, command = _runtime(f"inferred_hole_{rotation}_{entry}")
    body = Box(60, 40, 10, name="Plate")
    if rotation:
        body = body.rotate(y=rotation)
    model = body + Hole(d=6, through_all=True).at(*entry)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(24000 - math.pi * 9 * 10)
        params = backend.last_commands[-1].to_dict()["params"]
        assert "direction" not in params
        assert "depth" not in params
        assert params["targets"] == ["Plate"]


@pytest.mark.parametrize("entry", [(0, 0, 20), (30, 0, 5), (30, 20, 5)])
def test_undefined_or_ambiguous_native_normal_fails_closed(entry):
    output, command = _runtime(f"inferred_hole_invalid_{entry}")
    body = Box(60, 40, 10, name="Plate")
    model = body + Hole(d=6, through_all=True).at(*entry)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.phase == "backend_execution"
