"""Verify independent oriented Split role intent and material ownership."""

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, material_ownership
from cbpf.ir.operations.history import material_closure
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR, SplitIR, SplitSideIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Keep, Plane


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-IR", id="TEST-SPLIT-ROLE-IDENTITY")
@pytest.mark.parametrize("reverse", [False, True])
def test_role_identity_and_serialization(reverse):
    """Given: Two geometrically equal but independently authored partitions.
    When: Move both oriented roles in either order and inspect the model.
    Then: Emit exactly two producer declarations with distinct local indices.
    """
    partitions = tuple(
        Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, 6)), Plane.YZ)) for _ in range(2)
    )
    assert partitions[0] == partitions[1] and partitions[0] is not partitions[1]
    roots = []
    for producer in partitions:
        positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
        negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE))
        sides = (negative, positive) if reverse else (positive, negative)
        roots.extend((sides[0].translated(3, 0, 0), sides[1]))
    model = ModelIR(tuple(roots))
    paths, nodes, shared = material_ownership(model.objects)
    assert shared == {id(producer) for producer in partitions}
    assert set(paths) == set(nodes)
    assert all(count == 1 for count in paths.values())
    for producer in partitions:
        assert nodes[id(producer)] is producer
        assert material_closure(producer) == (producer, producer.geometry.source)
    payload = model.to_dict()
    assert payload == model.to_dict()
    for index in range(2):
        moved, untouched = payload["objects"][2 * index : 2 * index + 2]
        role = moved["geometry"]["source"]["geometry"]
        sibling = untouched["geometry"]
        assert role["producer_index"] == sibling["producer_index"] == index
        assert role["producer"] == partitions[index].to_dict()
        assert "producer" not in sibling
        assert {role["role"], sibling["role"]} == {"positive", "negative"}
        assert moved["geometry"]["offset"] == [3, 0, 0]
    assert ModelIR((partitions[0],)).to_dict()["objects"] == [partitions[0].to_dict()]


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-IR", id="TEST-SPLIT-ROLE-DEPENDENCIES")
def test_role_parameter_dependencies():
    """Given: A shared partition with a parameter and independently moved sides.
    When: Compile direct neutral model intent.
    Then: Preserve the shared declaration and independent length expressions.
    """
    height = ParameterIR("height_mm", LiteralIR(6), "mm")
    offset = ParameterIR("distance_mm", LiteralIR(15), "mm")
    producer = Shape3DIR(SplitIR(Shape3DIR(BoxIR(20, 8, height)), Plane.YZ))
    positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE))
    moved = positive.translated(0, offset, 0).translated(3, 0, 1)
    model = ModelIR((negative, moved))
    assert {p.name: p.unit for p in model.parameters} == {
        "height_mm": "mm",
        "distance_mm": "mm",
    }
    assert moved.geometry.source.geometry.source is positive
    assert positive.geometry.producer is negative.geometry.producer is producer
    assert moved.translated(0, 0, 0) is moved
    for side in (positive, moved, negative):
        with pytest.raises(ForgeError):
            side.center_position()
        with pytest.raises(ForgeError):
            side.rotated(0, 0, 30)


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-IR", id="TEST-SPLIT-ROLE-REFUSALS")
def test_invalid_role_ownership():
    """Given: One complete partition and two explicit side references.
    When: Reuse the stock, omit or duplicate a side, or consume the aggregate.
    Then: Reject invalid ownership before any backend execution.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    producer = Shape3DIR(SplitIR(stock, Plane.YZ))
    positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE))
    repeated = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    moved = positive.translated(3, 0, 0)
    for roots in (
        (positive,),
        (positive, positive, negative),
        (positive, repeated, negative),
        (positive, negative, producer),
        (positive, negative, stock),
        (positive, moved, negative),
        (Shape3DIR(BooleanIR(moved, Shape3DIR(BoxIR(2, 2, 2)))), negative),
    ):
        with pytest.raises(ForgeError, match="Split"):
            ModelIR(roots)
    with pytest.raises(ForgeError):
        SplitSideIR(producer, Keep.BOTH)
    with pytest.raises(ForgeError):
        SplitSideIR(Shape3DIR(SplitIR(stock, Plane.YZ, Keep.POSITIVE)), Keep.NEGATIVE)
    with pytest.raises(ForgeError):
        Shape3DIR(SplitSideIR(producer, Keep.POSITIVE), name="Side")
    component = ComponentIR("Part", (positive, negative))
    with pytest.raises(ForgeError):
        ModelIR((component, ComponentIR("Other", (positive, negative))))
    assert (
        ModelIR((positive, negative)).to_dict()["objects"][0]["geometry"]["producer"]
        == producer.to_dict()
    )


def test_role_serialization_reuses_source_payload(monkeypatch):
    """Given: A shared partition and two ordered moves of one role.
    When: Serialize the owner-local model.
    Then: Serialize each source subtree once per root, not per Move.
    """
    stock = Shape3DIR(BoxIR(20, 8, 6))
    producer = Shape3DIR(SplitIR(stock, Plane.YZ))
    positive = Shape3DIR(SplitSideIR(producer, Keep.POSITIVE))
    negative = Shape3DIR(SplitSideIR(producer, Keep.NEGATIVE))
    moved = positive.translated(3, 0, 0).translated(0, 4, 0)
    model = ModelIR((moved, negative))
    expected = model.to_dict()
    original = Shape3DIR.to_dict
    calls: list[int] = []

    def observe(shape):
        calls.append(id(shape))
        return original(shape)

    monkeypatch.setattr(Shape3DIR, "to_dict", observe)
    assert model.to_dict() == expected
    assert calls.count(id(positive)) == 1
    assert calls.count(id(producer)) == 2
    assert calls.count(id(stock)) == 2
