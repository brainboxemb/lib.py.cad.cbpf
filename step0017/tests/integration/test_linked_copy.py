import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import ForgeError
from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_linked_copy():
    folder = STEP / "examples/linked_copy"
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    (part,) = result.created_components
    first, second = result.created_occurrences
    assert (part.component, part.occurrence) == (17, 31)
    assert (first.component, first.occurrence, first.source) == (17, 42, 31)
    assert (second.component, second.occurrence, second.source) == (17, 58, 42)
    assert result.created_bodies == ("LocalBox",)
    assert [item["request"] for item in backend.trace if "request" in item] == [
        item["request"] for item in fixture
    ]
    evidence = Path(os.environ["FORGE_EVIDENCE"]) / "examples"
    output = evidence / "linked_copy"
    output.mkdir(parents=True, exist_ok=True)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    simulated = evidence / "stub_linked_copy"
    simulated.mkdir(parents=True, exist_ok=True)
    (simulated / "execution.json").write_text(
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
    "payload",
    [{"component": 18, "occurrence": 42}, {"component": 17, "occurrence": 31}],
)
def test_bad_copy_identity(payload):
    folder = STEP / "examples/linked_copy"
    forge = Forge()
    ir = forge.load_model(folder / "model.py")
    fixture = json.loads((folder / "connector-fixture.json").read_text())[:6]
    fixture[-1]["response"]["result"]["content"][0]["text"] = json.dumps(payload)
    forge.configure_backend(SolidCraftBackend(connector=StubConnector(fixture)))
    with forge:
        with pytest.raises(ForgeError) as error:
            forge.execute(ir)
    assert error.value.code == "BACKEND_INVALID_RESPONSE"
