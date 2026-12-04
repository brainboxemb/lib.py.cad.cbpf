"""Public authoring collaboration: source file through Forge to a native body."""

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_public_rect_tube_source(native_workspace):
    """Check that the public helper participates in the complete Forge chain.

    Given: An ordinary Python model file using RectTube.
    When: Forge loads, executes and saves it on a real SolidCraft backend.
    Then: The execution returns a real body identity and a native document.
    """
    output, command = native_workspace
    script = output / "model.py"
    script.write_text("from forge import RectTube\nmodel = RectTube(80, 50, 2, 30)\n")
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(command, workspace=output))

    with forge:
        model = forge.load_file_model(script)
        result = forge.execute(model)
        (body,) = forge.measure()
        forge.save(output / "model.sc")

    assert not result.simulated
    assert result.created_bodies == (body.name,)
    assert body.closed
    assert body.volume_mm3 == pytest.approx(15120)
    assert (output / "model.sc").stat().st_size > 0
