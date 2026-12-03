"""Native material/appearance feasibility; not a new Forge public API."""

import json
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Cylinder, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]
MATERIAL = "PETG prototype"
DENSITY = 1.27
DARK = "#30343B"
RED = "#B80D0A"


@pytest.mark.parametrize("appearance_first", [False, True])
def test_native_material_and_override_order(appearance_first):
    output, command = _runtime(f"presentation_order_{appearance_first}")
    body = Box(20, 10, Parameter("height_mm", 10), name="Part")
    body = body - Cylinder(d=4, h=20)
    other = Box(10, 10, 10, name="Other").move(x=40)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            forge.execute(ModelIR((body.to_ir(), other.to_ir())))
            before = forge.measure()
            original = _mass(backend)
            _create(backend)
            if appearance_first:
                _paint(backend, "Part", RED)
            _assign(backend, "Part")
            if not appearance_first:
                assert _color(backend, "Part") == DARK
                _paint(backend, "Part", RED)
            assert _color(backend, "Part") == RED
            assert _mass(backend)["Other"] == original["Other"]
            assert forge.measure() == before
            _verify_mass(backend, "Part")
            _paint(backend, "Other", RED)
            assert _mass(backend)["Other"] == original["Other"]
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert fresh.measure() == before
            assert _color(reopened, "Part") == RED
            _verify_mass(reopened, "Part")
            change = _query(
                reopened, "parameters.change", {"name": "height_mm", "expression": 12}
            )
            assert change["errors"] == []
            _verify_mass(reopened, "Part")
            assert _color(reopened, "Part") == RED
            assert _mass(reopened)["Other"] == original["Other"]
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def test_native_copy_presentation_inheritance():
    output, command = _runtime("presentation_copy")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            body = Box(20, 10, 10, name="Original")
            forge.execute(ModelIR((body.to_ir(),)))
            _create(backend)
            _assign(backend, "Original")
            _paint(backend, "Original", RED)
            _query(
                backend,
                "solid.move",
                {
                    "bodies": ["Original"],
                    "copy": True,
                    "translate": [40, 0, 0],
                    "body_name": "Copy",
                },
            )
            _verify_mass(backend, "Original")
            _verify_mass(backend, "Copy")
            assert _color(backend, "Copy") == RED
            _paint(backend, "Copy", DARK)
            assert _color(backend, "Original") == RED
            assert _color(backend, "Copy") == DARK
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def test_native_linked_component_presentation():
    output, command = _runtime("presentation_linked_component")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            model = forge.load_file_model(STEP / "examples/linked_copy/model.py")
            result = forge.execute(model)
            (component,) = result.created_components
            (name,) = component.bodies
            _create(backend)
            _assign(backend, name)
            _paint(backend, name, RED)
            bodies = _mass(backend)
            assert len(bodies) == 3
            for body_name in bodies:
                _verify_mass(backend, body_name)
                assert _color(backend, body_name) == RED
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _create(backend):
    definition = _query(
        backend,
        "material.create",
        {"name": MATERIAL, "density_g_cm3": DENSITY, "color": DARK},
    )
    assert definition["user"]
    assert definition["density_g_cm3"] == pytest.approx(DENSITY)
    assert definition["appearance"]["color"].upper() == DARK


def _assign(backend, name):
    result = _query(
        backend, "material.assign", {"bodies": [name], "material": MATERIAL}
    )
    assert result["material"] == MATERIAL
    assert len(result["bodies"]) == 1


def _paint(backend, name, color):
    result = _query(
        backend, "appearance.assign", {"bodies": [name], "color": color}
    )
    assert result["appearance"]["color"].upper() == color


def _color(backend, name):
    result = _query(backend, "appearance.list", {"body": name})
    return result["body"]["appearance"]["color"].upper()


def _mass(backend):
    response = _query(backend, "assembly.mass_properties", {"every_placement": True})
    return {
        body["name"]: body
        for occurrence in response["occurrences"]
        for body in occurrence["bodies"]
    }


def _verify_mass(backend, name):
    body = _mass(backend)[name]
    assert body["closed"]
    assert body["material"] == MATERIAL
    assert body["density_g_cm3"] == pytest.approx(DENSITY)
    assert body["mass_kg"] == pytest.approx(body["volume_mm3"] * DENSITY / 1e6)
