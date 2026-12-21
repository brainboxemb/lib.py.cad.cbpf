"""Check exact partition authoring and terminal ownership."""

import pytest

from cbpf import Anchor, Box, ForgeError, Parameter, Plane
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import SplitIR


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-INTENT", id="TEST-SPLIT-INTENT")
def test_split_preserves_exact_source_and_plane():
    """Given: A stock and unrelated witness.
    When: Partition with a parameterized owner-local plane.
    Then: Consume only stock and preserve the source and length parameter.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6, anchor=Anchor.BOTTOM).move(x=10)
        witness = Box(2, 2, 2).move(y=20)
        section = Parameter("section_mm", 7, unit="mm")
        result = stock.split(Plane.YZ.move(x=section))
        assert tuple(roots.values()) == (witness, result)
        intent = result.to_ir().geometry
        assert isinstance(intent, SplitIR)
        assert intent.source is stock.to_ir()
        assert isinstance(intent.plane, ConstructionPlaneIR)
        model = ModelIR((witness.to_ir(), result.to_ir()))
        assert [(p.name, p.unit) for p in model.parameters] == [("section_mm", "mm")]
        assert intent.to_dict()["type"] == "split"


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-REJECTION", id="TEST-SPLIT-STALE")
def test_split_rejects_stale_and_invalid_operands():
    """Given: A consumed source and a current body.
    When: Attempt invalid plane or stale source authoring.
    Then: Leave the current root unchanged.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        current = stock.move(x=10)
        for source, plane in ((stock, Plane.YZ), (current, None)):
            with pytest.raises(ForgeError):
                source.split(plane)
            assert tuple(roots.values()) == (current,)


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-REJECTION", id="TEST-SPLIT-OWNER")
def test_split_rejects_foreign_owner():
    """Given: Separate parent and component ownership.
    When: Split parent stock within the component.
    Then: Reject cross-owner use without consuming either root.
    """
    with collect_roots() as parent:
        stock = Box(20, 8, 6)
        with collect_component() as local:
            witness = Box(2, 2, 2)
            with pytest.raises(ForgeError) as caught:
                stock.split(Plane.YZ)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(local.values()) == (witness,)
        assert tuple(parent.values()) == (stock,)


@pytest.mark.parametrize("operation", ["move", "fillet", "split", "boolean", "reuse"])
@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-REJECTION", id="TEST-SPLIT-TERMINAL")
def test_partition_is_not_a_scalar_body(operation):
    """Given: A complete material partition.
    When: Attempt scalar continuation or independent source reuse.
    Then: Refuse without choosing a partition member.
    """
    with collect_roots() as roots:
        stock = Box(20, 8, 6)
        witness = Box(2, 2, 2)
        result = stock.split(Plane.YZ)
        before = tuple(roots.values())
        with pytest.raises(ForgeError):
            if operation == "move":
                result.move(x=1)
            elif operation == "fillet":
                result.fillet(1)
            elif operation == "split":
                result.split(Plane.XY)
            elif operation == "boolean":
                result - witness
            else:
                ModelIR((stock.to_ir(), result.to_ir()))
        assert tuple(roots.values()) == before
