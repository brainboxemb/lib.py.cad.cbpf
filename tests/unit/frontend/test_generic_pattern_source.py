"""All four public pattern modes share one exact authored source selector."""

import pytest

from cbpf import Boss, Box, Cylinder, ForgeError, Hole, Polygon2D, Sketch, feature
from cbpf.frontend.authoring import collect_component, collect_roots
from cbpf.ir.shape import BodyPatternIR


@pytest.mark.verifies("VER-SOLPAT-GENERIC-SOURCE", id="TEST-SOLPAT-GENERIC-SOURCE")
@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "path"])
@pytest.mark.parametrize(
    "source_kind", ["additive", "boss", "earlier-cut", "fillet", "chamfer"]
)
def test_new_source_selection_keeps_exact_receiver_operation(kind, source_kind):
    """Given: An applied material operation or an earlier edge modifier.
    When: Select that exact source using each public pattern mode.
    Then: Store the same neutral operation offset, not a legacy cut index.
    """
    base = Box(80, 60, 10)
    if source_kind == "additive":
        operand = Cylinder(d=6, h=8).move(z=8)
        applied = base + operand
        receiver = applied
        offset = 0
    elif source_kind == "boss":
        operand = Boss(d=6, h=5).at(0, 0, 5)
        applied = base + operand
        receiver = applied
        offset = 0
    elif source_kind in ("fillet", "chamfer"):
        applied = base.fillet(1) if source_kind == "fillet" else base.chamfer(1)
        operand = applied
        receiver = applied.move(x=2)
        offset = 1
    else:
        operand = Cylinder(d=6, h=20)
        applied = base - operand
        receiver = applied.move(x=2)
        offset = 1

    if kind == "linear":
        result = receiver.linear_pattern(operand, count=2, spacing=20)
    elif kind == "rectangular":
        result = receiver.rectangular_pattern(operand, count=(2, 2), spacing=20)
    elif kind == "circular":
        result = receiver.circular_pattern(operand, count=3)
    else:
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (100, 0), (100, 60), (0, 60)])
        result = receiver.path_pattern(operand, path=path, count=2, spacing=20)

    pattern = result.to_ir().geometry
    assert isinstance(pattern, BodyPatternIR)
    assert pattern.feature_source() is applied.to_ir()
    assert pattern.operation_ref == offset
    assert pattern.source_step is None
    assert pattern.feature is None
    assert pattern.to_dict()["operation_ref"] == offset
    assert "source_step" not in pattern.to_dict()


def test_legacy_named_direct_and_body_selectors_keep_wire_format():
    """Given: A named cut and a body-pattern receiver.
    When: Select the cut by handle or source or omit the source.
    Then: Retain the exact preexisting serialization and identity.
    """
    base = Box(60, 40, 8)
    tool = Cylinder(d=5, h=20)
    with feature("Bore") as named:
        applied = base - tool
    direct = applied.linear_pattern(tool, count=2, spacing=12).to_ir().geometry
    labeled = (
        applied.linear_pattern(feature=named, count=2, spacing=12).to_ir().geometry
    )
    body = applied.linear_pattern(count=2, spacing=80).to_ir().geometry

    assert direct.feature_source() is applied.to_ir()
    assert labeled.feature_source() is applied.to_ir()
    assert direct.to_dict()["source_step"] == 0
    assert labeled.to_dict()["feature"] == "Bore"
    assert body.to_dict()["feature"] is None
    for pattern in (direct, labeled, body):
        assert "operation_ref" not in pattern.to_dict()
    assert "source_step" not in labeled.to_dict()
    assert "source_step" not in body.to_dict()


def test_exact_applied_result_selects_repeated_placed_source():
    """Given: Repeated application of a free placed Boss.
    When: Select the reused source and then the earlier result.
    Then: Reject ambiguity and bind the exact earlier operation.
    """
    body = Box(60, 40, 8)
    boss = Boss(d=6, h=3).at(0, 0, 4)
    first = body + boss
    second = first + boss
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        second.linear_pattern(boss, count=2, spacing=12)
    pattern = second.linear_pattern(first, count=2, spacing=12).to_ir().geometry
    assert pattern.feature_source() is first.to_ir()
    assert pattern.operation_ref == 1


def test_foreign_placed_operand_rejected_before_registration():
    """Given: A placed Hole authored in a different component.
    When: Attempt source selection in the active component.
    Then: Reject ownership and preserve its existing root.
    """
    with collect_roots():
        with collect_component():
            foreign = Hole(d=5).at(0, 0, 4)
        with collect_component() as roots:
            base = Box(60, 40, 8)
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                base.linear_pattern(foreign, count=2, spacing=12)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == before


def test_conflicting_selectors_do_not_register_a_pattern():
    """Given: A completed named cut and its direct operand.
    When: Pass both selectors in a single pattern.
    Then: Reject before creating a new authored root.
    """
    with collect_roots() as roots:
        base = Box(60, 40, 8)
        tool = Cylinder(d=5, h=20)
        with feature("Bore") as named:
            applied = base - tool
        with pytest.raises(ForgeError, match="not both"):
            applied.linear_pattern(tool, feature=named, count=2, spacing=12)
        assert tuple(roots.values()) == (applied,)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_modifier_source_rejects_equal_and_independent_results(kind):
    """Given: Equal modifiers on distinct bodies and an independent copy.
    When: Select an unrelated or private earlier modifier result.
    Then: Reject before creating a feature pattern.
    """
    base = Box(80, 60, 10)
    other = Box(80, 60, 10)
    applied = base.fillet(1) if kind == "fillet" else base.chamfer(1)
    equal = other.fillet(1) if kind == "fillet" else other.chamfer(1)
    assert applied.to_ir() == equal.to_ir()
    assert applied.to_ir() is not equal.to_ir()
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied.linear_pattern(equal, count=2, spacing=20)
    copied = applied.copy()
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        copied.linear_pattern(applied, count=2, spacing=20)


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_modifier_source_rejects_foreign_component(kind):
    """Given: An applied modifier in another component.
    When: Select it in the current component.
    Then: Reject ownership and preserve the current root.
    """
    with collect_roots():
        with collect_component():
            base = Box(80, 60, 10)
            foreign = base.fillet(1) if kind == "fillet" else base.chamfer(1)
        with collect_component() as roots:
            base = Box(80, 60, 10)
            applied = base.fillet(1) if kind == "fillet" else base.chamfer(1)
            with pytest.raises(ForgeError) as caught:
                applied.linear_pattern(foreign, count=2, spacing=20)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == (applied,)


@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "path"])
@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.verifies("VER-SOLPAT-GROUP-IDENTITY", id="TEST-SOLPAT-GROUP-IDENTITY")
def test_grouped_sources_keep_exact_timeline_order(kind, reverse):
    """Given: A hole and its two dependent chamfers.
    When: Select the three sources in either order using each public mode.
    Then: Store the same exact timeline-ordered operation references.
    """
    base = Box(80, 60, 10)
    hole = Hole(d=6).on(base.top, x=-20, y=-15)
    cut = base + hole
    top = cut.chamfer(0.5, edges=[(-17, -15, 5)])
    bottom = top.chamfer(0.5, edges=[(-17, -15, -5)])
    sources = (bottom, top, hole) if reverse else [hole, top, bottom]
    if kind == "linear":
        result = bottom.linear_pattern(sources, count=2, spacing=20)
    elif kind == "rectangular":
        result = bottom.rectangular_pattern(sources, count=(2, 2), spacing=20)
    elif kind == "circular":
        result = bottom.circular_pattern(sources, count=3)
    else:
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (100, 0), (100, 60), (0, 60)])
        result = bottom.path_pattern(sources, path=path, count=2, spacing=20)

    pattern = result.to_ir().geometry
    assert isinstance(pattern, BodyPatternIR)
    assert pattern.operation_refs == (2, 1, 0)
    assert tuple(map(id, pattern.feature_sources())) == tuple(
        id(item.to_ir()) for item in (cut, top, bottom)
    )
    assert pattern.to_dict()["operation_refs"] == [2, 1, 0]
    assert "operation_ref" not in pattern.to_dict()
    assert "source_step" not in pattern.to_dict()


@pytest.mark.parametrize("case", ["empty", "duplicate", "alias", "unapplied"])
@pytest.mark.verifies("VER-SOLPAT-GROUP-INVALID", id="TEST-SOLPAT-GROUP-INVALID")
def test_invalid_group_rejected_before_registration(case):
    """Given: One applied cut and an exact modifier result.
    When: Select an empty, repeated or unrelated source sequence.
    Then: Reject the group without registering a new root.
    """
    with collect_roots() as roots:
        base = Box(80, 60, 10)
        hole = Hole(d=6).on(base.top, x=-20, y=-15)
        cut = base + hole
        top = cut.chamfer(0.5, edges=[(-17, -15, 5)])
        other = Hole(d=6).at(-20, -15, 5)
        sources = {
            "empty": [],
            "duplicate": [hole, hole],
            "alias": [hole, cut],
            "unapplied": [top, other],
        }[case]
        before = tuple(roots.values())
        with pytest.raises(ForgeError) as caught:
            top.rectangular_pattern(sources, count=(2, 2), spacing=20)
        assert caught.value.code == "INVALID_FEATURE"
        assert tuple(roots.values()) == before


def test_single_item_sequence_preserves_existing_wire_format():
    """Given: One applied hole.
    When: Select it directly and in a one-item sequence.
    Then: Preserve the existing single-source wire format exactly.
    """
    base = Box(60, 40, 8)
    hole = Hole(d=6).on(base.top)
    cut = base + hole
    direct = cut.linear_pattern(hole, count=2, spacing=12).to_ir()
    sequence = cut.linear_pattern([hole], count=2, spacing=12).to_ir()
    assert sequence.to_dict() == direct.to_dict()


def test_group_rejects_foreign_source_before_registration():
    """Given: A local applied hole and an operand from a different component.
    When: Request a group containing both operands.
    Then: Reject cross-component ownership without registering a new root.
    """
    with collect_roots():
        with collect_component():
            foreign = Hole(d=5).at(0, 0, 4)
        with collect_component() as roots:
            base = Box(60, 40, 8)
            local = Hole(d=5).on(base.top)
            cut = base + local
            before = tuple(roots.values())
            with pytest.raises(ForgeError) as caught:
                cut.rectangular_pattern([local, foreign], count=(2, 2), spacing=12)
            assert caught.value.code == "CROSS_COMPONENT_REFERENCE"
            assert tuple(roots.values()) == before
