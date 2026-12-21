"""Test-first neutral feature mirror geometry contract."""

import pytest

from cbpf.ir import BoxIR, Shape3DIR
from cbpf.ir.operations.history import Continuity, Relation, lineage_of
from cbpf.ir.shape import (
    BodyCopyIR,
    BodyPatternIR,
    BooleanIR,
    EdgeModifierIR,
    FeatureMirrorIR,
)
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Edges, Plane


def _receiver():
    base = Shape3DIR(BoxIR(120, 100, 10), position=(5, 0, 0), name="Plate")
    cutter = Shape3DIR(BoxIR(2, 2, 20), position=(20, 15, 0))
    cut = Shape3DIR(BooleanIR(base, cutter, "cut"), name="Plate")
    bevel = Shape3DIR(
        EdgeModifierIR(cut, 0.5, Edges.HORIZONTAL, kind="chamfer"), name="Plate"
    )
    return cut, bevel


@pytest.mark.parametrize("refs", [(0, 1), (1, 0)])
@pytest.mark.verifies("VER-FMIRROR-IR", id="TEST-FMIRROR-IR")
def test_feature_mirror_ir_normalizes_exact_operations(refs):
    """Given: A cut and chamfer on one receiver.
    When: Construct the IR using offsets in either order.
    Then: Preserve the exact oldest-first operations and receiver origin.
    """
    cut, bevel = _receiver()
    geometry = FeatureMirrorIR(bevel, Plane.YZ, refs)
    result = Shape3DIR(geometry, name="Plate")
    first, second = geometry.feature_sources()
    assert first is cut
    assert second is bevel
    assert geometry.operation_refs == (1, 0)
    assert geometry.to_dict() == {
        "type": "feature_mirror",
        "source": bevel.to_dict(),
        "plane": "YZ",
        "operation_refs": [1, 0],
    }
    relation = lineage_of(result)
    assert relation is not None
    assert relation.receiver is bevel
    assert relation.continuity is Continuity.SAME
    assert relation.relation is Relation.MIRROR
    assert result.origin_coordinates() == bevel.origin_coordinates()


@pytest.mark.parametrize("refs", [(), (0, 0), (True,), (-1,), (2,), (0.0,), [0]])
@pytest.mark.verifies("VER-FMIRROR-IR-INVALID", id="TEST-FMIRROR-IR-INVALID")
def test_feature_mirror_ir_rejects_malformed_refs(refs):
    """Given: Two applied receiver operations.
    When: Construct a mirror with malformed or unavailable offsets.
    Then: Reject with a model-definition diagnostic.
    """
    _, bevel = _receiver()
    with pytest.raises(ForgeError) as caught:
        FeatureMirrorIR(bevel, Plane.YZ, refs)
    assert caught.value.code == "INVALID_FEATURE"
    assert caught.value.phase == "model_definition"


def test_feature_mirror_ir_rejects_invalid_plane():
    """Given: A valid applied cut.
    When: Pass a string instead of a typed plane.
    Then: Reject the invalid mirror definition.
    """
    cut, _ = _receiver()
    with pytest.raises(ForgeError) as caught:
        FeatureMirrorIR(cut, "YZ", (0,))
    assert caught.value.code == "INVALID_MIRROR"


def test_feature_mirror_ir_stops_at_independent_body_boundary():
    """Given: A copied finished receiver.
    When: Reference the old cut through the copy's history.
    Then: Reject the inaccessible prior operation.
    """
    _, bevel = _receiver()
    copy = Shape3DIR(BodyCopyIR(bevel))
    with pytest.raises(ForgeError) as caught:
        FeatureMirrorIR(copy, Plane.YZ, (1,))
    assert caught.value.code == "INVALID_FEATURE"


def test_feature_mirror_ir_selects_recursive_pattern_source():
    """Given: An existing applied pattern.
    When: Select that pattern as a feature mirror source.
    Then: Retain the prior pattern itself, not its original cut.
    """
    cut, _ = _receiver()
    pattern = Shape3DIR(
        BodyPatternIR(cut, "linear", (2,), (20,), (1, 0, 0), operation_refs=(0,))
    )
    reflected = FeatureMirrorIR(pattern, Plane.YZ, (0,))
    assert reflected.feature_sources()[0] is pattern
    assert reflected.to_dict()["operation_refs"] == [0]
