"""Public Shell collaboration and executable documentation evidence."""

import json

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_documented_shell_box(native_case, snapshot_examples, write_model_evidence):
    """Prove the published Shell example through the public Forge chain.

    Given: The documented shell_box Python source and independent expected IR.
    When: Forge loads, executes, measures, saves and renders the example.
    Then: The closed named Tray has volume 22112 mm³ and publishes its evidence.
    """
    output, command = native_case("shell_box")
    folder = snapshot_examples / "shell_box"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed and body.name == "Tray"
        assert body.volume_mm3 == pytest.approx(22112)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    write_model_evidence(output, model, result, body, backend)
