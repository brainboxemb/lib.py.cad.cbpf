import json
from pathlib import Path

from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_component_example():
    folder = STEP / "examples/component_context"
    actual = Forge().load_model(folder / "model.py").to_dict()
    assert actual == json.loads((folder / "expected-ir.yml").read_text())
