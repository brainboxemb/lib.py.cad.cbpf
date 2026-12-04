import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("mode", ["exact", "legacy", "reversed"])
def test_face_cut_observed_identity(mode):
    folder = STEP / "examples/face_through"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    if mode == "legacy":
        payload = json.loads(fixture[4]["response"]["result"]["content"][0]["text"])
        payload["attachment"] = "internal_legacy_face"
        fixture[4]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
        fixture = fixture[:5]
    elif mode == "reversed":
        payload = json.loads(fixture[7]["response"]["result"]["content"][0]["text"])
        payload["plane"]["y_dir"] = [0, -1, 0]
        fixture[7]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
        fixture[8]["request"]["params"]["arguments"]["params"]["direction"] = "positive"
    forge = Forge()
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    if mode == "legacy":
        with forge, pytest.raises(ForgeError, match="exact face history"):
            forge.execute(ir)
        return
    with forge:
        result = forge.execute(ir)
    assert result.created_bodies == ("FixtureBody",)
    assert result.created_sketches == (71,)
    assert result.created_features == (83,)
    if mode == "exact":
        output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_face_through"
        output.mkdir(parents=True, exist_ok=True)
        (output / "execution.json").write_text(
            json.dumps({**asdict(result), "status": "passed"}, indent=2)
        )
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
