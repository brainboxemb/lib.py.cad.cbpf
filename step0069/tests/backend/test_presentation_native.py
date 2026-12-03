"""Public API qualification of physical and visual final-body intent."""

import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Cylinder
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("appearance_first", [False, True])
def test_public_final_body_presentation(appearance_first):
    output, command = _runtime(f"public_presentation_{appearance_first}")
    body = Box(20, 10, 10, name="Part") - Cylinder(d=4, h=20)
    if appearance_first:
        body = body.with_appearance("#B80D0A")
    body = body.with_material("PETG prototype", density_g_cm3=1.27, color="#30343B")
    if not appearance_first:
        body = body.with_appearance("#B80D0A")
    other = Box(10, 10, 10, name="Other").move(x=40)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((body.to_ir(), other.to_ir())))
        response = _query(backend, "assembly.mass_properties", {"every_placement": True})
        bodies = {
            item["name"]: item
            for occurrence in response["occurrences"]
            for item in occurrence["bodies"]
        }
        part = bodies["Part"]
        expected = 2000 - math.pi * 4 * 10
        assert part["volume_mm3"] == pytest.approx(expected)
        assert part["mass_kg"] == pytest.approx(expected * 1.27 / 1e6)
        assert part["material"] == "PETG prototype"
        assert bodies["Other"]["material"] != part["material"]
        look = _query(backend, "appearance.list", {"body": "Part"})
        assert look["body"]["appearance"]["color"].upper() == "#B80D0A"
        forge.save(output / "model.sc")
