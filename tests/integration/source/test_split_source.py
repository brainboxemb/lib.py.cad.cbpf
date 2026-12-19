"""Compile complete material partitions without backend-specific identity."""

import pytest

from cbpf.forge import Forge
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.shape import BodyMoveIR, Shape3DIR, SplitIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep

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
    assert isinstance(partition, Shape3DIR)
    assert isinstance(partition.geometry, SplitIR)
    assert isinstance(witness, Shape3DIR) and witness.name == "Sentinel"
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
    assert isinstance(root, Shape3DIR) and isinstance(root.geometry, SplitIR)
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


@pytest.mark.parametrize("keep", list(Keep))
@pytest.mark.verifies("VER-SHAPE-SPLIT-RETENTION-SOURCE", id="TEST-KEEP-SOURCE")
def test_retention_file_and_memory(tmp_path, keep):
    """Given: A public split with editable stock and plane.
    When: Compile equivalent memory and file sources for each mode.
    Then: Preserve the mode, exact source and independent parameter roles.
    """
    source = SOURCE.replace("Box, Parameter", "Box, Keep, Parameter").replace(
        "move(x=section))", f"move(x=section), keep=Keep.{keep.name})"
    )
    path = tmp_path / "retention.py"
    path.write_text(source, encoding="utf-8")
    forge = Forge()
    model = forge.load_model(source)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    partition, witness = model.objects
    assert isinstance(partition, Shape3DIR)
    assert isinstance(partition.geometry, SplitIR)
    assert partition.geometry.keep is keep
    assert isinstance(witness, Shape3DIR) and witness.name == "Sentinel"
    assert {p.name: p.unit for p in model.parameters} == {
        "section_mm": "mm",
        "height_mm": "mm",
    }
    expected = forge.load_model(SOURCE).to_dict()
    if keep is not Keep.BOTH:
        expected["objects"][0]["geometry"]["keep"] = keep.value
    assert model.to_dict() == expected


@pytest.mark.parametrize("keep", [Keep.POSITIVE, Keep.NEGATIVE])
@pytest.mark.verifies("VER-SHAPE-SPLIT-MOVE-SOURCE", id="TEST-KEEP-MOVE-SOURCE")
def test_retained_move_file_and_memory(tmp_path, keep):
    """Given: A public split followed by two ordered relative moves.
    When: Compile equivalent memory and file sources.
    Then: Retain the split and move lineage with independent parameter units.
    """
    source = SOURCE.replace("Box, Parameter", "Box, Keep, Parameter").replace(
        "move(x=section))", f"move(x=section), keep=Keep.{keep.name})"
    )
    source += (
        '\ndistance = Parameter("move_mm", 15, unit="mm")\n'
        "model = parts.move(y=distance).move(x=3)\n"
    )
    path = tmp_path / "retained_move.py"
    path.write_text(source, encoding="utf-8")
    forge = Forge()
    model = forge.load_model(source)
    assert forge.load_file_model(path).to_dict() == model.to_dict()
    (root,) = model.objects
    assert isinstance(root, Shape3DIR) and isinstance(root.geometry, BodyMoveIR)
    first = root.geometry.source
    assert isinstance(first.geometry, BodyMoveIR)
    partition = first.geometry.source
    assert isinstance(partition.geometry, SplitIR)
    assert partition.geometry.keep is keep
    assert {p.name: p.unit for p in model.parameters} == {
        "section_mm": "mm",
        "height_mm": "mm",
        "move_mm": "mm",
    }
