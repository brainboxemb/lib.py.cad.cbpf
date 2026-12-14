"""Compile complete material partitions without backend-specific identity."""

import pytest

from cbpf.forge import Forge
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.shape import ShapeIR, SplitIR
from cbpf.shared.diagnostics import ForgeError

SOURCE = """\
from cbpf import Anchor, Box, Parameter, Plane

section = Parameter("section_mm", 7, unit="mm")
height = Parameter("height_mm", 6, unit="mm")
stock = Box(20, 8, height, anchor=Anchor.BOTTOM).move(x=10)
parts = stock.split(Plane.YZ.move(x=section))
witness = Box(2, 2, 2, name="Sentinel").move(y=50)
"""


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-SOURCE", id="TEST-SPLIT-SOURCE")
def test_split_file_memory_and_explicit_selection(tmp_path):
    """Given: A public split with editable stock and plane plus a witness.
    When: Compile equivalent memory and file sources and select the result.
    Then: Preserve the complete partition and exact parameter units.
    """
    path = tmp_path / "partition.py"
    path.write_text(SOURCE, encoding="utf-8")
    forge = Forge()
    implicit = forge.load_model(SOURCE)
    assert forge.load_file_model(path).to_dict() == implicit.to_dict()
    partition, witness = implicit.objects
    assert isinstance(partition, ShapeIR)
    assert isinstance(partition.geometry, SplitIR)
    assert isinstance(witness, ShapeIR) and witness.name == "Sentinel"
    selected = forge.load_model(SOURCE + "\nmodel = parts\n")
    assert selected.to_dict()["objects"] == implicit.to_dict()["objects"][:1]
    assert {p.name: p.unit for p in selected.parameters} == {
        "section_mm": "mm",
        "height_mm": "mm",
    }


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-SOURCE", id="TEST-SPLIT-LINKED-SOURCE")
def test_split_public_linked_owner():
    """Given: A public partition in a component with a linked occurrence.
    When: Compile the design.
    Then: Keep the partition in one shared local material definition.
    """
    source = """\
from cbpf import Anchor, Box, Component, Parameter, Plane

section = Parameter("section_mm", 7, unit="mm")
with Component("Part") as part:
    stock = Box(20, 8, 6, anchor=Anchor.BOTTOM).move(x=10)
    stock.split(Plane.YZ.move(x=section))
part.copy(name="Linked").move(x=60)
"""
    model = Forge().load_model(source)
    part, linked, placement = model.objects
    assert isinstance(part, ComponentIR)
    assert isinstance(linked, OccurrenceIR) and linked.source is part
    assert isinstance(placement, PlacementIR) and placement.target is linked
    (root,) = part.objects
    assert isinstance(root, ShapeIR) and isinstance(root.geometry, SplitIR)
    assert [(p.name, p.unit) for p in model.parameters] == [("section_mm", "mm")]


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-SOURCE", id="TEST-SPLIT-SOURCE-REJECT")
def test_rejected_partition_does_not_leak_roots():
    """Given: A source that reuses its consumed material.
    When: Compile the invalid source followed by an independent valid model.
    Then: Preserve the diagnostic and a fresh root collection.
    """
    forge = Forge()
    with pytest.raises(ForgeError) as caught:
        forge.load_model(SOURCE + "\nstock.split(Plane.YZ)\n")
    assert caught.value.code == "INVALID_SPLIT"
    result = forge.load_model("from cbpf import Box\nmodel = Box(2, 3, 4)\n")
    assert len(result.objects) == 1
    assert not result.parameters
