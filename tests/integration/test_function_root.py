"""Flat and function authoring produce the same neutral model."""

import json
from pathlib import Path

from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_function_plate_matches_flat_model():
    folder = STEP / "examples/parameter_plate_function"
    model = Forge().load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    assert (
        model.to_dict()
        == Forge().load_file_model(STEP / "examples/parameter_plate/model.py").to_dict()
    )
