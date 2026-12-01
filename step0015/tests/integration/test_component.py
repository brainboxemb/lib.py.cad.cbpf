import json
import os
from dataclasses import asdict
from pathlib import Path

from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_component_example():
    folder = STEP / "examples/component_context"
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    (part,) = result.created_components
    assert (part.component, part.occurrence) == (17, 31)
    assert part.bodies == ("LocalBox", "LocalCylinder")
    assert result.created_bodies == ("LocalBox", "LocalCylinder", "RootBox")
    assert result.simulated
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / "component_context"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    stub = evidence / "stub_component_context"
    stub.mkdir(parents=True, exist_ok=True)
    (stub / "execution.json").write_text(
        json.dumps(
            {**asdict(result), "status": "passed", "trace": backend.trace}, indent=2
        )
    )
