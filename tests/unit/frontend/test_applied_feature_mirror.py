"""Test-first direct feature mirror contract for Change 0408."""

import pytest

from cbpf import Box, Cylinder, ForgeError, Hole, Plane, feature
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.operations.history import Continuity, Relation, lineage_of
from cbpf.ir.shape import BodyMirrorIR


def _seed(modifier="chamfer"):
    plate = Box(120, 100, 10)
    hole = Hole(d=8, through_all=True).on(plate.top, x=20, y=15)
    with feature("Bore") as named:
        cut = plate + hole
    modified = getattr(cut, modifier)(1, edges=[(24, 15, 5)])
    return hole, cut, modified, named


@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.verifies("VER-FMIRROR-SOURCE", id="TEST-FMIRROR-SOURCE")
def test_direct_mirror_preserves_exact_operation_group(modifier, reverse):
    """Given: A cut and dependent upper rim modification.
    When: Mirror both in either authored selection order.
    Then: The IR selects cut then modifier on the same receiver.
    """
    with collect_roots() as roots:
        hole, cut, modified, _ = _seed(modifier)
        sources = [modified, hole] if reverse else [hole, modified]
        result = modified.mirror(Plane.YZ, source=sources)
        intent = result.to_ir()
        geometry = intent.geometry
        first, second = geometry.feature_sources()
        assert first is cut.to_ir()
        assert second is modified.to_ir()
        assert geometry.to_dict() == {
            "type": "feature_mirror",
            "source": modified.to_ir().to_dict(),
            "plane": Plane.YZ.value,
            "operation_refs": [1, 0],
        }
        relation = lineage_of(intent)
        assert relation is not None
        assert relation.receiver is modified.to_ir()
        assert relation.relation is Relation.MIRROR
        assert relation.continuity is Continuity.SAME
        assert intent.origin_position() == modified.to_ir().origin_position()
        assert tuple(roots.values()) == (result,)


@pytest.mark.parametrize("selector", ["operand", "result", "named"])
@pytest.mark.verifies("VER-FMIRROR-NAMED", id="TEST-FMIRROR-NAMED")
def test_direct_mirror_selects_one_exact_earlier_cut(selector):
    """Given: A named hole followed by an upper chamfer.
    When: Select only the earlier hole by any of three identities.
    Then: The modifier is not implicitly selected.
    """
    hole, cut, modified, named = _seed()
    kwargs = {
        "operand": {"source": hole},
        "result": {"source": cut},
        "named": {"feature": named},
    }[selector]
    result = modified.mirror(Plane.YZ, **kwargs)
    geometry = result.to_ir().geometry
    assert geometry.to_dict()["operation_refs"] == [1]
    (actual,) = geometry.feature_sources()
    assert actual is cut.to_ir()


def test_singleton_sequence_has_same_wire_as_single_source():
    """Given: One applied cut.
    When: Mirror the operand directly or in a singleton sequence.
    Then: Both encode exactly the same receiver-spine reference.
    """
    hole, cut, _, _ = _seed()
    direct = cut.mirror(Plane.YZ, source=hole)
    grouped = cut.mirror(Plane.YZ, source=[hole])
    assert direct.to_ir().to_dict() == grouped.to_ir().to_dict()
    assert direct.to_ir().geometry.to_dict()["operation_refs"] == [0]


def test_feature_mirror_preserves_receiver_origin_and_name():
    """Given: An off-center named plate and applied cylinder cut.
    When: Mirror the cut across the owner YZ plane.
    Then: The authored origin and receiver name do not reflect.
    """
    plate = Box(120, 100, 10, name="Plate").move(x=5)
    tool = Cylinder(d=8, h=20).move(x=20, y=15)
    cut = plate - tool
    reflected = cut.mirror(Plane.YZ, source=tool)
    assert reflected.to_ir().origin_position() == (5, 0, 0)
    assert reflected.name == cut.name == "Plate"


@pytest.mark.parametrize("case", ["empty", "alias", "unapplied", "conflict"])
@pytest.mark.verifies("VER-FMIRROR-INVALID", id="TEST-FMIRROR-INVALID")
def test_invalid_mirror_selection_preserves_roots(case):
    """Given: A named cut and dependent chamfer.
    When: Select invalid or conflicting sources.
    Then: INVALID_FEATURE occurs without registering a new root.
    """
    with collect_roots() as roots:
        hole, cut, modified, named = _seed()
        other = Hole(d=8).at(20, 15, 5)
        kwargs = {
            "empty": {"source": []},
            "alias": {"source": [hole, cut]},
            "unapplied": {"source": other},
            "conflict": {"source": hole, "feature": named},
        }[case]
        before = tuple(roots.values())
        with pytest.raises(ForgeError) as caught:
            modified.mirror(Plane.YZ, **kwargs)
        assert caught.value.code == "INVALID_FEATURE"
        assert tuple(roots.values()) == before


def test_foreign_mirror_source_preserves_roots():
    """Given: A hole authored in a separate component.
    When: Select it on the local receiver.
    Then: CROSS_COMPONENT_REFERENCE occurs without changing roots.
    """
    with collect_roots():
        with collect_component():
            foreign = Hole(d=8).at(20, 15, 5)
        with collect_component() as roots:
            hole, _, modified, _ = _seed()
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                modified.mirror(Plane.YZ, source=[hole, foreign])
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == before


def test_independent_copy_does_not_expose_private_feature_history():
    """Given: A completed hole and an independent body copy.
    When: Mirror the old hole on the copied body.
    Then: Reject selection across the body-history boundary.
    """
    hole, _, modified, _ = _seed()
    copy = modified.copy()
    with pytest.raises(ForgeError) as caught:
        copy.mirror(Plane.YZ, source=hole)
    assert caught.value.code == "INVALID_FEATURE"


def test_whole_body_mirror_retains_boundary_and_legacy_serialization():
    """Given: A body with one cut and its chamfer.
    When: Reflect without selectors.
    Then: Preserve the previous whole-body replacement contract.
    """
    _, _, modified, _ = _seed()
    result = modified.mirror(Plane.YZ)
    intent = result.to_ir()
    assert isinstance(intent.geometry, BodyMirrorIR)
    assert intent.geometry.to_dict() == {
        "type": "body_mirror",
        "source": modified.to_ir().to_dict(),
        "plane": Plane.YZ.value,
    }
    relation = lineage_of(intent)
    assert relation is not None
    assert relation.continuity is Continuity.BOUNDARY
