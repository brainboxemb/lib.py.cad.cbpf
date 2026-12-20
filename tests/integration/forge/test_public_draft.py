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
    write_model_evidence(output, model, result, (body,), backend)


@pytest.mark.verifies("VER-DRAFT-PROFILE-EXAMPLE", id="TEST-DRAFT-PROFILE-EXAMPLE")
def test_documented_draft_profile(native_case, snapshot_examples, write_model_evidence):
    """Given: An offset trapezoid with two authored inclined flank references.
    When: Execute the public example using negative extrusion and Draft.
    Then: The exact serialized model and independent volume agree.
    """
    output, command = native_case("draft_profile")
    folder = snapshot_examples / "draft_profile"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Slide" and body.closed
        expected = 12 * 54 - 12 * 12 * 6 * math.sqrt(1.25) * math.tan(math.radians(-5))
        assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
        assert body.minimum[0] == pytest.approx(12)
        assert body.maximum[0] == pytest.approx(24)
        assert body.minimum[2] == pytest.approx(0)
        assert body.maximum[2] == pytest.approx(6)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    write_model_evidence(output, model, result, (body,), backend)
