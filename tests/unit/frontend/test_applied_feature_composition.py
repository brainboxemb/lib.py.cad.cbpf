"""Proposed Change 0407 contracts; test-first draft for S141 review.

These 20 cases describe the target frontend/neutral IR behavior.
The S140 baseline does not implement the new feature-mirror contract.
Do not merge until the contract is approved and the tests pass.
"""

import pytest

from cbpf import Axis, Box, ForgeError, Hole, Plane, Polygon2D, Sketch, feature
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.operations.history import Continuity, Relation, lineage_of
from cbpf.ir.shape import BodyMirrorIR, BodyPatternIR


def _seed():
    """Author one applied hole and its upper chamfer."""
    plate = Box(120, 100, 10)
    hole = Hole(d=8, through_all=True).on(plate.top, x=20, y=15)
    with feature("Bore") as named:
        cut = plate + hole
    # Fixed local edge pick isolates composition from semantic rim selection.
    bevel = cut.chamfer(1, edges=[(24, 15, 5)])
    return hole, cut, bevel, named


def _repeat(receiver, source, mode):
    """Call the public repeat operation without computing expected results."""
    if mode == "linear":
        return receiver.linear_pattern(
            source, count=2, spacing=20, direction=Axis.Y
        )
    if mode == "rectangular":
        return receiver.rectangular_pattern(
            source, count=(1, 2), spacing=(20, 20)
        )
    if mode == "circular":
        return receiver.circular_pattern(source, count=2)
    with Sketch("Guide") as path:
        Polygon2D([(0, 0), (0, 20), (20, 20), (20, 0)])
    return receiver.path_pattern(source, path=path, count=2, spacing=20)


def _assert_sources(result, receiver, expected, relation):
    """Assert identity rather than equality of geometrically equal operations."""
    intent = result.to_ir()
    geometry = intent.geometry
    actual = geometry.feature_sources()
    assert len(actual) == len(expected)
    assert all(a is b.to_ir() for a, b in zip(actual, expected))
    lineage = lineage_of(intent)
    assert lineage is not None
    assert lineage.receiver is receiver.to_ir()
    assert lineage.continuity is Continuity.SAME
    assert lineage.relation is relation
    return geometry


@pytest.mark.parametrize("mode", ["linear", "rectangular", "circular", "path"])
def test_group_order(mode):
    """Given: A hole and its chamfer selected in reverse order.
    When: Repeat the group using one of the four existing modes.
    Then: Bind the exact cut before the modifier, not the input order.
    """
    hole, cut, bevel, _ = _seed()
    result = _repeat(bevel, [bevel, hole], mode)
    geometry = _assert_sources(result, bevel, (cut, bevel), Relation.PATTERN)
    assert isinstance(geometry, BodyPatternIR)
    assert geometry.to_dict()["operation_refs"] == [1, 0]


@pytest.mark.parametrize("mode", ["linear", "rectangular", "circular", "path"])
def test_pattern_of_pattern(mode):
    """Given: One finished hole and a linear pattern of that group.
    When: Select only the earlier pattern using another repeat mode.
    Then: The IR selects only the pattern operation, not its original sources.
    """
    hole, _, bevel, _ = _seed()
    pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    result = _repeat(pair, pair, mode)
    geometry = _assert_sources(result, pair, (pair,), Relation.PATTERN)
    assert geometry.to_dict()["operation_ref"] == 0


def test_feature_mirror_group():
    """Given: One finished hole.
    When: Reflect its cut and chamfer in reverse selection order.
    Then: Select both exact operations on the same body in timeline order.
    """
    hole, cut, bevel, _ = _seed()
    result = bevel.mirror(Plane.YZ, source=[bevel, hole])
    geometry = _assert_sources(result, bevel, (cut, bevel), Relation.MIRROR)
    wire = geometry.to_dict()
    assert wire["type"] == "feature_mirror"
    assert wire["plane"] == Plane.YZ.value
    assert wire["operation_refs"] == [1, 0]


def test_mirror_pattern_copies_only():
    """Given: One cut, its chamfer and the pair pattern.
    When: Mirror only the pattern result.
    Then: The selection does not also reference the seed cut or chamfer.
    """
    hole, _, bevel, _ = _seed()
    pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    result = pair.mirror(Plane.YZ, source=pair)
    geometry = _assert_sources(result, pair, (pair,), Relation.MIRROR)
    assert geometry.to_dict()["operation_refs"] == [0]


def test_mirror_seed_and_copies():
    """Given: A patterned finished hole.
    When: Select the original group and the earlier pattern explicitly.
    Then: All three logical operations are bound once in timeline order.
    """
    hole, cut, bevel, _ = _seed()
    pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    result = pair.mirror(Plane.YZ, source=[pair, bevel, hole])
    geometry = _assert_sources(result, pair, (cut, bevel, pair), Relation.MIRROR)
    assert geometry.to_dict()["operation_refs"] == [2, 1, 0]


def test_mirror_of_mirror():
    """Given: A mirrored hole and chamfer group.
    When: Select the first mirror as the only source of a second mirror.
    Then: The second selection contains the first mirror alone.
    """
    hole, _, bevel, _ = _seed()
    first = bevel.mirror(Plane.YZ, source=[hole, bevel])
    second = first.mirror(Plane.XZ, source=first)
    geometry = _assert_sources(second, first, (first,), Relation.MIRROR)
    assert geometry.to_dict()["operation_refs"] == [0]


def test_pattern_of_mirror():
    """Given: A mirrored group.
    When: Apply a linear pattern to only the reflected operations.
    Then: The earlier mirror, not its original seed, is the exact source.
    """
    hole, _, bevel, _ = _seed()
    reflected = bevel.mirror(Plane.YZ, source=[hole, bevel])
    result = reflected.linear_pattern(
        reflected, count=2, spacing=20, direction=Axis.Y
    )
    geometry = _assert_sources(
        result, reflected, (reflected,), Relation.PATTERN
    )
    assert geometry.to_dict()["operation_ref"] == 0


def test_eight_hole_composition_retains_one_authored_root():
    """Given: A single finished hole and its linear pattern.
    When: Reflect the pair, then the four upper holes.
    Then: The original group and each repeat are selected exactly once.
    """
    with collect_roots() as roots:
        hole, cut, bevel, _ = _seed()
        pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
        upper = pair.mirror(Plane.YZ, source=[hole, bevel, pair])
        result = upper.mirror(
            Plane.XZ, source=[hole, bevel, pair, upper]
        )
        geometry = _assert_sources(
            result, upper, (cut, bevel, pair, upper), Relation.MIRROR
        )
        assert geometry.to_dict()["operation_refs"] == [3, 2, 1, 0]
        assert tuple(roots.values()) == (result,)


def test_named_mirror_source():
    """Given: A completed named cut followed by its chamfer.
    When: Select the cut by the existing named-feature handle.
    Then: The mirror selects the cut alone and retains its exact identity.
    """
    _, cut, bevel, named = _seed()
    result = bevel.mirror(Plane.YZ, feature=named)
    geometry = _assert_sources(result, bevel, (cut,), Relation.MIRROR)
    assert geometry.to_dict()["operation_refs"] == [1]


def test_existing_body_mirror_remains_boundary():
    """Given: An asymmetric body with an applied hole.
    When: Reflect without a feature selector.
    Then: Keep the existing independent body reflection contract.
    """
    _, _, bevel, _ = _seed()
    result = bevel.mirror(Plane.YZ)
    intent = result.to_ir()
    assert isinstance(intent.geometry, BodyMirrorIR)
    assert intent.geometry.to_dict()["type"] == "body_mirror"
    lineage = lineage_of(intent)
    assert lineage is not None
    assert lineage.continuity is Continuity.BOUNDARY
    assert lineage.receiver is bevel.to_ir()


@pytest.mark.parametrize("case", ["empty", "alias", "unapplied"])
def test_invalid_mirror_selection_is_atomic(case):
    """Given: A local applied cut and a modifier.
    When: Select nothing, two aliases of one cut or an unapplied hole.
    Then: Refuse the request without changing the registered roots.
    """
    with collect_roots() as roots:
        hole, cut, bevel, _ = _seed()
        other = Hole(d=8).at(20, 15, 5)
        sources = {"empty": [], "alias": [hole, cut], "unapplied": [other]}
        before = tuple(roots.values())
        with pytest.raises(ForgeError) as caught:
            bevel.mirror(Plane.YZ, source=sources[case])
        assert caught.value.code == "INVALID_FEATURE"
        assert tuple(roots.values()) == before


def test_foreign_mirror_source_is_atomic():
    """Given: A hole in another component and a local applied cut.
    When: Select both for a local feature mirror.
    Then: Reject cross-component ownership without registering a new root.
    """
    with collect_roots():
        with collect_component():
            foreign = Hole(d=8).at(20, 15, 5)
        with collect_component() as roots:
            hole, _, bevel, _ = _seed()
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                bevel.mirror(Plane.YZ, source=[hole, foreign])
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == before
