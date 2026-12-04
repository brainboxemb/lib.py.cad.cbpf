import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("case", ["component_context", "component_decorator"])
def test_component_example(case):
    folder = STEP / "examples" / case
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads(
        (STEP / "examples/component_context/connector-fixture.json").read_text()
    )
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
    output = evidence / case
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    stub = evidence / ("stub_" + case)
    stub.mkdir(parents=True, exist_ok=True)
    (stub / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": [
                    command.to_dict() for command in backend.last_commands
                ],
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    ("field", "value"),
    [("component", None), ("occurrence", True), ("parent", 2), ("grounded", "yes")],
)
def test_invalid_component_identity(field, value):
    folder = STEP / "examples/component_context"
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())[:3]
    payload = fixture[2]["response"]["result"]["content"][0]
    observed = json.loads(payload["text"])
    observed[field] = value
    payload["text"] = json.dumps(observed)
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"
