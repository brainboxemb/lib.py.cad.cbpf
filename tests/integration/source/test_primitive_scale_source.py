"""Compile curved primitive scale without backend-specific identity."""

import pytest

from cbpf.forge import Forge
from cbpf.ir import SphereIR
from cbpf.ir.shape import ScaleIR, Shape3DIR

SOURCE = """\
from cbpf import Sphere, Parameter

radius = Parameter("radius_mm", 6, unit="mm")
factor = Parameter("factor_n", 2, unit="")
model = Sphere(radius).scale((factor, 0.5, 1))
"""


@pytest.mark.verifies(
    "VER-SHAPE-PRIMITIVE-SCALE-SOURCE", id="TEST-PRIMITIVE-SCALE-SOURCE"
)
def test_primitive_scale_file_memory(tmp_path):
    """Given: A symbolic sphere radius and independent scale factor.
    When: Compile equivalent file and memory sources.
    Then: Preserve the primitive, exact neutral scale and parameter roles.
    """
    path = tmp_path / "scale.py"
    path.write_text(SOURCE, encoding="utf-8")
    forge = Forge()
    model = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    (shape,) = model.objects
    assert isinstance(shape, Shape3DIR)
    assert isinstance(shape.geometry, ScaleIR)
    assert isinstance(shape.geometry.source.geometry, SphereIR)
    assert {p.name: p.unit for p in model.parameters} == {
        "factor_n": "",
        "radius_mm": "mm",
    }
