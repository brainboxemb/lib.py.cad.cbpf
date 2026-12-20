"""Compile positive material scale without backend-specific identity."""

import pytest

from cbpf.forge import Forge
from cbpf.ir.shape import ScaleIR, Shape3DIR
from cbpf.shared.diagnostics import ForgeError

SOURCE = """\
from cbpf import Box, Parameter

factor = Parameter("factor_n", 1.25, unit="")
height = Parameter("height_mm", 6, unit="mm")
stock = Box(20, 10, height).move(x=10)
scaled = stock.scale((factor, 0.5, 1), origin=(3, -2, 0))
witness = Box(2, 2, 2, name="Sentinel").move(y=50)
"""


@pytest.mark.verifies("VER-SHAPE-SCALE-SOURCE", id="TEST-SCALE-SOURCE")
def test_scale_file_memory_and_explicit_selection(tmp_path):
    """Given: Public symbolic scale and independent material.
    When: Compile equivalent file and memory sources and select the scaled result.
    Then: Preserve exact neutral intent and separate dimensionless/length roles.
    """
    path = tmp_path / "scale.py"
    path.write_text(SOURCE, encoding="utf-8")
    forge = Forge()
    implicit = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == implicit.to_dict()
    scaled, witness = implicit.objects
    assert isinstance(scaled, Shape3DIR) and isinstance(scaled.geometry, ScaleIR)
    assert isinstance(witness, Shape3DIR) and witness.name == "Sentinel"
    selected = forge.load_model(SOURCE + "\nmodel = scaled\n")
    assert selected.to_dict()["objects"] == implicit.to_dict()["objects"][:1]
    assert {p.name: p.unit for p in selected.parameters} == {
        "factor_n": "",
        "height_mm": "mm",
    }


@pytest.mark.verifies("VER-SHAPE-SCALE-SOURCE", id="TEST-SCALE-SOURCE-REJECT")
def test_scale_stale_source_does_not_leak_roots():
    """Given: Source code that reuses consumed stock.
    When: Compile invalid source followed by an independent valid model.
    Then: Report the diagnostic and retain a fresh root collection.
    """
    forge = Forge()
    with pytest.raises(ForgeError) as caught:
        forge.load_model(SOURCE + "\nstock.scale(2)\n")
    assert caught.value.code == "INVALID_SCALE"
    result = forge.load_model("from cbpf import Box\nmodel = Box(2, 3, 4)\n")
    assert len(result.objects) == 1
    assert not result.parameters
