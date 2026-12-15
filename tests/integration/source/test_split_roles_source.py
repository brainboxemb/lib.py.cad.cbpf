"""Compile independent Split role sources with complete material accounting."""

import pytest

from cbpf.forge import Forge
from cbpf.shared.diagnostics import ForgeError

SOURCE = """from cbpf import Box, Parameter, Plane

distance = Parameter("move_mm", 15, unit="mm")
parts = Box(20, 8, 6).split(Plane.YZ)
left = parts.negative.move(x=-distance)
right = parts.positive.move(x=distance)
"""


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-SOURCE", id="TEST-SPLIT-ROLE-SOURCE")
def test_role_source_equivalence(tmp_path):
    """Given: A source with two independently translated sides.
    When: Compile equivalent memory and file sources.
    Then: Preserve the shared producer and both parameterized Move operations.
    """
    forge = Forge()
    path = tmp_path / "roles.py"
    path.write_text(SOURCE, encoding="utf-8")
    model = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    assert {p.name: p.unit for p in model.parameters} == {"move_mm": "mm"}
    left, right = model.to_dict()["objects"]
    a = left["geometry"]["source"]["geometry"]
    b = right["geometry"]["source"]["geometry"]
    assert a["producer_index"] == b["producer_index"] == 0
    assert a["role"] == "negative" and b["role"] == "positive"
    assert a["producer"]["geometry"]["type"] == "split"
    assert "producer" not in b


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-SOURCE", id="TEST-SPLIT-ROLE-SELECTION")
@pytest.mark.parametrize("selection", ["left", "right", "parts"])
def test_explicit_partial_or_stale_role_selection(selection):
    """Given: A complete partition whose two roles have been moved.
    When: Select only one side or the consumed aggregate explicitly.
    Then: Refuse the selection rather than dropping or recreating material.
    """
    with pytest.raises(ForgeError) as caught:
        Forge().load_model(SOURCE + f"\nmodel = {selection}\n")
    assert caught.value.code == "INVALID_SPLIT"
