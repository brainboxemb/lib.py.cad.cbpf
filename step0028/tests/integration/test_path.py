import json
import os
from dataclasses import asdict
from pathlib import Path

from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_mixed_path_independent_connector_fixture():
    folder = STEP / "examples/path_mixed"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.simulated and result.created_bodies == ("ObservedBody",)
    assert result.created_sketches == (71,)
    assert result.created_features == (93,)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_path_mixed"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
            },
            indent=2,
        )
    )
