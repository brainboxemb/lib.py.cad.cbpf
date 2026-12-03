"""Read-only composition proof for accepted S69/S70 consumer capabilities."""

import json
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime
from test_signed_extrusion_hole_native import _consumer_body

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_mft_corner_bracket_native_holes_and_material():
    output, command = _runtime("probe287_consumer_with_material")
    folder = Path(__file__).resolve().parents[1] / "fixtures/issue287"
    source = (folder / "model.py").read_text()
    assert source.count("        return body\n") == 1
    model_file = output / "model.py"
    model_file.write_text(
        source.replace(
            "        return body\n",
            '        return body.with_material(\n'
            '            "PETG prototype", density_g_cm3=1.27, color="#30343B"\n'
            "        )\n",
        )
    )
    expected = json.loads((folder / "model.expected.json").read_text())
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(model_file)
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            assert len(result.created_components) == 1
            _verify(forge, backend, expected)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            _trace(output, "initial", backend)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify(fresh, reopened, expected)
            for edit in expected["edits"]:
                change = _query(
                    reopened,
                    "parameters.change",
                    {"name": edit["name"], "expression": edit["value"]},
                )
                assert change["errors"] == []
                _verify(fresh, reopened, edit)
            fresh.save(output / "edited.sc")
        finally:
            _trace(output, "reopen", reopened)


def test_native_material_only_and_appearance_only_are_independent():
    output, command = _runtime("probe_presentation_single_categories")
    plain = Box(10, 10, 10, name="Plain")
    red = Box(10, 10, 10, name="Red").move(x=20).with_appearance("#B80D0A")
    steel = Box(10, 10, 10, name="Steel").move(x=40)
    steel = steel.with_material("Galvanized steel prototype", density_g_cm3=7.85)
    model = ModelIR((plain.to_ir(), red.to_ir(), steel.to_ir()))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            forge.execute(model)
            bodies = _mass(backend)
            assert bodies["Red"]["material"] == bodies["Plain"]["material"]
            assert bodies["Red"]["density_g_cm3"] == bodies["Plain"]["density_g_cm3"]
            assert bodies["Red"]["mass_kg"] == bodies["Plain"]["mass_kg"]
            assert bodies["Steel"]["material"] == "Galvanized steel prototype"
            assert bodies["Steel"]["density_g_cm3"] == pytest.approx(7.85)
            assert bodies["Steel"]["mass_kg"] == pytest.approx(0.00785)
            material = _query(
                backend,
                "material.inspect",
                {"material": "Galvanized steel prototype"},
            )
            assert material.get("appearance") is None
            look = _query(backend, "appearance.list", {"body": "Red"})
            assert look["body"]["appearance"]["color"].upper() == "#B80D0A"
            forge.save(output / "model.sc")
        finally:
            _trace(output, "initial", backend)


def _verify(forge, backend, expected):
    _consumer_body(forge, backend, expected)
    bodies = _mass(backend)
    (name,) = tuple(bodies)
    body = bodies[name]
    volume = expected["bodies"][0]["volume_mm3"]
    assert body["material"] == "PETG prototype"
    assert body["density_g_cm3"] == pytest.approx(1.27)
    assert body["mass_kg"] == pytest.approx(volume * 1.27 / 1e6, abs=1e-8)
    look = _query(backend, "appearance.list", {"body": name})
    assert look["body"]["appearance"]["color"].upper() == "#30343B"


def _mass(backend):
    response = _query(backend, "assembly.mass_properties", {"every_placement": True})
    return {
        body["name"]: body
        for occurrence in response["occurrences"]
        for body in occurrence["bodies"]
    }


def _trace(output, stage, backend):
    (output / (stage + "-session.json")).write_text(json.dumps(backend.trace, indent=2))
