"""Compile explicit instance roots without losing editable parameter binding."""

import pytest

from forge.ir.component import ComponentIR
from forge.model_compiler import compile_model_source


@pytest.mark.parametrize(
    "root",
    [
        "model = Part.instance(width_mm=12)",
        'Red = Part.with_appearance("Red")\nmodel = Red.instance(width_mm=12)',
        'model = Part.with_appearance("Red").instance(width_mm=12)',
    ],
)
def test_explicit_instance_root_binds_parameters(root):
    """Given: A local reusable factory or immutable variant.
    When: Select an explicit standalone instance root.
    Then: Bind the same editable constructor fields as the ordinary root.
    """
    source = """
from forge import Box, component

@component
class Part:
    width_mm = 10

    def build(self):
        return Box(self.width_mm, 6, 4)

"""
    model = compile_model_source(source + root, "instance_root.py")
    assert [item.name for item in model.parameters] == ["width_mm"]
    assert len(model.objects) == 1
    assert isinstance(model.objects[0], ComponentIR)
