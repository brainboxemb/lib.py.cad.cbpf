"""Configuration authoring without the compiler or native runtime."""

import pytest

from forge import Box, Cylinder, Parameter, feature
from forge.ir.model import ModelIR
from forge.shared.diagnostics import ForgeError


@pytest.mark.verifies(
    "VER-CONFIG-FRONTEND-IDENTITY",
    id="TEST-CONFIG-FRONTEND-IDENTITY",
)
def test_final_shape_configuration_uses_authored_handles():
    """Given: A final shape with an editable dimension and a named cut.
    When: Attach a configuration directly to the final shape.
    Then: Retain the same body and exact neutral parameter and cut identities.
    """
    size = Parameter("size_mm", 80)
    body = Box(size, 20, 4)
    cutter = Cylinder(d=5, h=20)
    with feature("panel_pin") as pin:
        body = body - cutter
    result = body.configure(
        active="Medium",
        columns=(size, pin),
        rows={"Small": (60, True), "Medium": (80, True), "Large": (100, False)},
    )
    assert result is body
    config = body._configuration
    assert config is not None
    assert config.columns[0] is size.ir
    assert config.columns[1] is body.to_ir()
    model = ModelIR((body.to_ir(),), configuration=config)
    assert model.configuration is config


@pytest.mark.verifies(
    "VER-CONFIG-UNRELATED-PARAMETER",
    id="TEST-CONFIG-UNRELATED-PARAMETER",
)
def test_configuration_rejects_unrelated_parameter():
    """Given: Two distinct authored declarations with the same name.
    When: Configure the unused declaration instead of the model parameter.
    Then: Reject the false identity before native execution.
    """
    size = Parameter("size_mm", 80)
    body = Box(size, 20, 4)
    unrelated = Parameter("size_mm", 80)
    body.configure(active="Medium", columns=(unrelated,), rows={"Medium": (80,)})
    with pytest.raises(ForgeError) as caught:
        ModelIR((body.to_ir(),), configuration=body._configuration)
    assert caught.value.code == "INVALID_CONFIGURATION"


@pytest.mark.verifies(
    "VER-CONFIG-FRONTEND-SUPPRESSION",
    id="TEST-CONFIG-FRONTEND-SUPPRESSION",
)
def test_initial_suppression_preserves_named_cut():
    """Given: A named cut authored with initial suppression.
    When: Construct the final neutral body intent.
    Then: Retain the native cut operation and its explicit initial state.
    """
    body = Box(80, 20, 4)
    cutter = Cylinder(d=5, h=20)
    with feature("panel_pin", suppressed=True) as pin:
        body = body - cutter
    assert pin._configuration_target() is body.to_ir()
    assert body.to_ir().feature_suppressed
    assert body.to_ir().to_dict()["feature_suppressed"] is True
