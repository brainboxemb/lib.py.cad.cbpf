"""Compile explicit instance roots without losing editable parameter binding."""

import pytest

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir.component import ComponentIR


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
from cbpf import Box, component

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


def test_imported_instance_variant_binds_once(tmp_path, monkeypatch):
    """Given: A reusable component imported from a separate Python module.
    When: Select an explicit root through its immutable presentation variant.
    Then: Bind the same editable constructor dimensions and build only once.
    """
    (tmp_path / "s100_instance_fixture.py").write_text(
        "from cbpf import Box, component\n"
        "calls = []\n"
        "@component\n"
        "class Part:\n"
        "    def __init__(self, width_mm=10):\n"
        "        calls.append('init')\n"
        "        self.width_mm = width_mm\n"
        "    def build(self):\n"
        "        calls.append('build')\n"
        "        return Box(self.width_mm, 6, 4)\n"
    )
    monkeypatch.syspath_prepend(str(tmp_path))
    model = compile_model_source(
        "from s100_instance_fixture import Part, calls\n"
        "Red = Part.with_appearance('Red')\n"
        "model = Red.instance(width_mm=20)\n"
        "assert calls == ['init', 'build']\n",
        "imported_instance.py",
    )
    assert {item.name: item.evaluate() for item in model.parameters} == {"width_mm": 20}
    (part,) = model.objects
    assert isinstance(part, ComponentIR)
    assert part.appearance == "#FF0000"


def test_explicit_root_does_not_reuse_fixed_instance():
    """Given: An earlier fixed instance with the same literal constructor value.
    When: Select a standalone editable instance root.
    Then: Keep its editable parameter binding and select only its definition.
    """
    source = """
from cbpf import Box, component

@component
class Part:
    width_mm = 10

    def build(self):
        return Box(self.width_mm, 6, 4)

fixed = Part.instance(10)
model = Part.instance(10)
"""
    model = compile_model_source(source, "fixed_then_editable.py")
    assert len(model.objects) == 1
    assert {item.name: item.evaluate() for item in model.parameters} == {"width_mm": 10}
