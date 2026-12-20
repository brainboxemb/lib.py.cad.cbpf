"""Source selection distinguishes a component from its occurrence producer."""

import pytest

from cbpf.compilation.compiler import compile_model_source
from cbpf.ir import ComponentIR, OccurrencePatternIR, PlacementIR, Shape3DIR
from cbpf.shared.diagnostics import ForgeError

SOURCE = """\
from cbpf import Axis, Box, Component, Parameter

count = Parameter("count_n", 3, unit="")
pitch = Parameter("pitch_mm", 15, unit="mm")
with Component("Part") as part:
    Box(6, 4, 4)
part.at(x=20, y=5, rotation=(0, 0, 90))
row = part.linear_pattern(count=count, spacing=pitch, direction=-Axis.Y)
Box(2, 2, 2, name="Sentinel").move(x=100)
"""


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-SOURCE", id="TEST-OCCURRENCE-PATTERN-SOURCE"
)
def test_implicit_and_explicit_pattern_selection():
    """Given: A placed component pattern and an independent solid.
    When: Compile implicitly and select either the source or producer.
    Then: Retain precisely the selected roots and symbolic quantities.
    """
    implicit = compile_model_source(SOURCE, "pattern.py")
    part, placement, row, witness = implicit.objects
    assert isinstance(part, ComponentIR)
    assert isinstance(placement, PlacementIR) and placement.target is part
    assert isinstance(row, OccurrencePatternIR) and row.source is part
    assert isinstance(witness, Shape3DIR) and witness.name == "Sentinel"
    selected = compile_model_source(SOURCE + "\nmodel = row\n", "pattern.py")
    assert selected.to_dict()["objects"] == implicit.to_dict()["objects"][:3]
    assert {p.name: p.unit for p in selected.parameters} == {
        "count_n": "",
        "pitch_mm": "mm",
    }
    original = compile_model_source(SOURCE + "\nmodel = part\n", "pattern.py")
    assert original.to_dict()["objects"] == implicit.to_dict()["objects"][:2]
    assert not original.parameters


@pytest.mark.parametrize("action", ["part.move(x=5)", "part.copy()"])
def test_later_source_actions_do_not_silently_disappear(action):
    """Given: A terminal pattern followed by a source move or copy.
    When: Compile an explicit selection of that pattern.
    Then: Reject the later action instead of silently omitting it.
    """
    with pytest.raises(ForgeError, match="before its terminal pattern"):
        compile_model_source(SOURCE + f"\n{action}\nmodel = row\n", "pattern.py")
