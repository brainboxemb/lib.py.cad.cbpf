"""Research ordinary moved-cylinder pattern operands on S160 without product edits."""

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.shape import BodyMoveIR, BodyPatternIR, BooleanIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize("operation", ["join", "cut"])
def test_ordinary_symbolic_pattern_tool_baseline(operation, native_case, forge_session):
    """Given: A parametrically moved cylinder with an independent rectangular grid.
    When: Combine the ordinary patterned tool with a plate through the public API.
    Then: Record the S160 planning boundary and intact authored identities.
    """
    output, command = native_case(f"ordinary_symbolic_pattern_tool_{operation}")
    operator = "+" if operation == "join" else "-"
    source = f"""
from cbpf import Anchor, Box, Cylinder

length_mm = 64
inset_mm = 8
pitch_y_mm = 12
plate = Box(length_mm, 30, 5, anchor=Anchor.BOTTOM, name="Plate")
seed = Cylinder(d=6, h=4, anchor=Anchor.BOTTOM).move(
    x=-length_mm / 2 + inset_mm, y=-pitch_y_mm / 2, z=3,
)
tools = seed.rectangular_pattern(count=(2, 2), spacing=(length_mm - 16, pitch_y_mm))
model = plate {operator} tools
"""
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="ordinary_symbolic_grid.py")
        authored = model.to_dict()
        (root,) = model.objects
        assert isinstance(root, ShapeIR)
        boolean = root.geometry
        assert isinstance(boolean, BooleanIR) and boolean.operation == operation
        pattern = boolean.right.geometry
        assert isinstance(pattern, BodyPatternIR) and not pattern.has_feature_source
        assert isinstance(pattern.source.geometry, BodyMoveIR)
        with pytest.raises(ForgeError) as caught:
            ShapeTranslator().translate(model)
        assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"
        assert caught.value.phase == "backend_translation"
        assert model.to_dict() == authored
        assert not backend.last_commands
