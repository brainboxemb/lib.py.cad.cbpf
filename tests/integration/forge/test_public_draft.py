"""Execute the documented public Draft example."""

import json
import math

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge


@pytest.mark.verifies("VER-DRAFT-EXAMPLE", id="TEST-DRAFT-EXAMPLE")
def test_documented_draft_box(native_case, snapshot_examples, write_model_evidence):
    """Given: A 20 x 12 x 6 block with two side faces and 5 degree Draft.
    When: Load and execute the example through Forge.
    Then: The exact IR and independent closed volume agree.
    """
    output, command = native_case("draft_box")
    folder = snapshot_examples / "draft_box"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Slide" and body.closed
        assert body.volume_mm3 == pytest.approx(
            20 * 6 * (12 - 20 * math.tan(math.radians(5))), abs=1e-4, rel=0
        )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    write_model_evidence(output, model, result, body, backend)
