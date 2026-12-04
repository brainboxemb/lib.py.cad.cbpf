"""Source integration: simulated copy execution and retained wire evidence."""

import json
import os
from dataclasses import asdict
from pathlib import Path

from forge.backend.solidcraft import SolidCraftBackend, StubConnector
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[3]


def test_native_copy_wire_contract():
    """Verify body copy through the scripted execution chain.

    Given: The body-copy model, independent IR and connector fixture.
    When: Load and execute through Forge and the simulated SolidCraft adapter.
    Then: One primitive and one copy produce the expected named bodies and wire trace.
    """
    folder = STEP / "examples/body_copy"
    fixture = json.loads((folder / "connector-fixture.json").read_text())
    forge = Forge()
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(connector=StubConnector(fixture))
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
    assert result.created_bodies == ("Left", "RightPlate")
    assert result.created_features == (73,)
    assert result.simulated
    requests = [item["request"] for item in backend.trace if "request" in item]
    assert requests == [item["request"] for item in fixture]
    commands = [command.to_dict() for command in backend.last_commands]
    assert sum(cmd["command"] == "solid.box" for cmd in commands) == 1
    assert sum(cmd["params"].get("copy") is True for cmd in commands) == 1
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples/stub_body_copy"
    output.mkdir(parents=True, exist_ok=True)
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "connector": "stub",
                "trace": backend.trace,
                "translated_commands": commands,
            },
            indent=2,
        )
    )
