"""Public Shell collaboration and executable documentation evidence."""

import json

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge


@pytest.mark.verifies("VER-SHELL-PUBLIC-EXAMPLE", id="TEST-SHELL-PUBLIC-EXAMPLE")
def test_documented_shell_box(native_case, snapshot_examples, write_model_evidence):
    """Verify the public open-top tray example.

    Given: An 80 x 50 x 30 mm box with a 2 mm wall and open top.
    When: Load and execute the documented shell_box example through Forge.
    Then: IR matches the example; the closed Tray has volume 22112 mm³.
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
        assert body.volume_mm3 == pytest.approx(80 * 50 * 30 - 76 * 46 * 28)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    write_model_evidence(output, model, result, (body,), backend)
