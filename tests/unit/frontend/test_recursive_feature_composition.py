"""Recursive repetition selects generated operations, never implicit seeds."""

import pytest

from cbpf import Axis, Box, ForgeError, Hole, Plane, Polygon2D, Sketch
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.operations.history import Continuity, Relation, lineage_of
from cbpf.ir.shape import BodyPatternIR, FeatureMirrorIR


def _seed():
    plate = Box(120, 100, 10)
    hole = Hole(d=8).on(plate.top, x=20, y=15)
    cut = plate + hole
    bevel = cut.chamfer(1, edges=[(24, 15, 5)])
    return hole, cut, bevel


@pytest.mark.parametrize("prior", ["pattern", "mirror"])
@pytest.mark.parametrize("mode", ["linear", "rectangular", "circular", "path"])
@pytest.mark.verifies("VER-SOLPAT-RECURSIVE-IR", id="TEST-SOLPAT-RECURSIVE-IR")
def test_recursive_pattern_selects_exact_repeat(prior, mode):
    """Given: A finished hole and an applied repeat.
    When: Repeat only that earlier operation in any public pattern mode.
    Then: The IR references its exact result, not its original cut.
    """
    hole, _, bevel = _seed()
    if prior == "pattern":
        previous = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    else:
        previous = bevel.mirror(Plane.YZ, source=[hole, bevel])
    if mode == "linear":
        result = previous.linear_pattern(
            previous, count=2, spacing=20, direction=Axis.Y
        )
    elif mode == "rectangular":
        result = previous.rectangular_pattern(previous, count=(1, 2), spacing=20)
    elif mode == "circular":
        result = previous.circular_pattern(previous, count=2)
    else:
        with Sketch("Guide") as path:
            Polygon2D([(0, 0), (0, 20), (20, 20), (20, 0)])
        result = previous.path_pattern(previous, path=path, count=2, spacing=20)
    intent = result.to_ir()
    geometry = intent.geometry
    assert isinstance(geometry, BodyPatternIR)
    assert geometry.feature_source() is previous.to_ir()
    assert geometry.to_dict()["operation_ref"] == 0
    assert geometry.source_step is None
    relation = lineage_of(intent)
    assert relation is not None
    assert relation.receiver is previous.to_ir()
    assert relation.continuity is Continuity.SAME
    assert relation.relation is Relation.PATTERN


@pytest.mark.parametrize("prior", ["pattern", "mirror"])
@pytest.mark.parametrize("include_seed", [False, True])
@pytest.mark.verifies("VER-SOLPAT-RECURSIVE-MEMBERS", id="TEST-SOLPAT-RECURSIVE-MEMBERS")
def test_recursive_mirror_membership_is_explicit(prior, include_seed):
    """Given: A direct hole/modifier repeat.
    When: Mirror copies alone or explicitly include the seed group.
    Then: Only the exact selected operations are encoded in timeline order.
    """
    hole, cut, bevel = _seed()
    if prior == "pattern":
        previous = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    else:
        previous = bevel.mirror(Plane.YZ, source=[hole, bevel])
    sources = [previous, bevel, hole] if include_seed else previous
    result = previous.mirror(Plane.XZ, source=sources)
    geometry = result.to_ir().geometry
    assert isinstance(geometry, FeatureMirrorIR)
    expected = (cut, bevel, previous) if include_seed else (previous,)
    assert tuple(map(id, geometry.feature_sources())) == tuple(
        id(item.to_ir()) for item in expected
    )
    assert geometry.to_dict()["operation_refs"] == (
        [2, 1, 0] if include_seed else [0]
    )


def test_eight_hole_example_keeps_one_root():
    """Given: One hole and its rim chamfer.
    When: Compose a pattern and two feature mirrors.
    Then: Preserve the four exact source identities and one authored root.
    """
    with collect_roots() as roots:
        hole, cut, bevel = _seed()
        pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
        upper = pair.mirror(Plane.YZ, source=[hole, bevel, pair])
        result = upper.mirror(Plane.XZ, source=[hole, bevel, pair, upper])
        geometry = result.to_ir().geometry
        assert geometry.to_dict()["operation_refs"] == [3, 2, 1, 0]
        assert tuple(map(id, geometry.feature_sources())) == tuple(
            id(item.to_ir()) for item in (cut, bevel, pair, upper)
        )
        assert tuple(roots.values()) == (result,)


@pytest.mark.parametrize("kind", ["pattern", "mirror"])
def test_independent_repeat_cannot_be_an_applied_source(kind):
    """Given: An independent whole-body repetition.
    When: Use it as an applied source on its own result.
    Then: Reject the independent body boundary.
    """
    base = Box(60, 40, 8)
    repeat = (
        base.linear_pattern(count=2, spacing=80)
        if kind == "pattern"
        else base.mirror(Plane.YZ)
    )
    with pytest.raises(ForgeError) as caught:
        repeat.mirror(Plane.XZ, source=repeat)
    assert caught.value.code == "INVALID_FEATURE"


@pytest.mark.parametrize("kind", ["equal", "duplicate", "copy"])
def test_recursive_selection_rejects_invalid_identity(kind):
    """Given: Two equal but distinct repeats and an independent copy.
    When: Select an unrelated repeat, duplicate or private history.
    Then: Reject without substituting equal geometry.
    """
    hole, _, bevel = _seed()
    pair = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
    other_hole, _, other_bevel = _seed()
    equal = other_bevel.linear_pattern([other_hole, other_bevel], count=2, spacing=20)
    assert pair.to_ir() == equal.to_ir()
    receiver = pair.copy() if kind == "copy" else pair
    source = {"equal": equal, "duplicate": [pair, pair], "copy": pair}[kind]
    with pytest.raises(ForgeError) as caught:
        receiver.mirror(Plane.XZ, source=source)
    assert caught.value.code == "INVALID_FEATURE"


def test_foreign_repeat_is_rejected_before_registration():
    """Given: A repeated cut from another component.
    When: Include its result in a local feature mirror.
    Then: Reject ownership and preserve the local root.
    """
    with collect_roots():
        with collect_component():
            hole, _, bevel = _seed()
            foreign = bevel.linear_pattern([hole, bevel], count=2, spacing=20)
        with collect_component() as roots:
            hole, _, bevel = _seed()
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                bevel.mirror(Plane.YZ, source=[hole, foreign])
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == before
