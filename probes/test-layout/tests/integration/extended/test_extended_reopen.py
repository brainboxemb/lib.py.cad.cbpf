"""Extended example: verify persisted parametric geometry after a real reopen."""

import pytest

from forge import Box, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR


def test_saved_parameter_edit(native_workspace):
    """Prove one saved-model regression independently of the primary run.

    Given: A saved 60 x 40 x 10 mm box with a named width parameter.
    When: A fresh runtime opens the file and changes width_mm to 50.
    Then: Its new volume is 30000 mm³.
    """
    output, command = native_workspace
    model = ModelIR((Box(60, Parameter("width_mm", 40), 10).to_ir(),))
    forge = Forge()
    forge.configure_backend(SolidCraftBackend(command, workspace=output))
    with forge:
        forge.execute(model)
        forge.save(output / "model.sc")

    backend = SolidCraftBackend(command, workspace=output)
    backend.open()
    try:
        session = backend._require_session()
        session.call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        result = backend._payload(
            session.call(
                "execute",
                {
                    "command": "parameters.change",
                    "params": {"name": "width_mm", "expression": 50},
                },
            )
        )
        assert result["errors"] == []
        (body,) = backend.measure()
        assert body.volume_mm3 == pytest.approx(60 * 50 * 10)
    finally:
        backend.close()
