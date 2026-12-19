"""Measure the fixed participant adapter prototype against a saved model."""

import pytest

from cbpf.backend.core.execution import BodyExecution
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.results import observe_fixed_owner, validate_transition
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyMoveIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize(
    ("split", "initial_depth", "include_sentinel"),
    [(True, 2, True), (True, 10, True), (False, 10, True), (False, 10, False)],
)
def test_fixed_participant_bound_cut_replay(
    split, initial_depth, include_sentinel, native_case, native_session, native_query
):
    """Given: Two stable scalar roots and an unrelated intersecting body.
    When: Bind a joint cut using the candidate ledger and adapter contract.
    Then: The exact result inventory and saved geometry agree across edits.

    The test constructs the command directly; model planning and the public
    API are intentionally not part of this research prototype.
    """
    output, command = native_case(
        f"fixed_bound_cut_{split}_{initial_depth}_{include_sentinel}"
    )
    design = output / "model.sc"
    sources = (("A", 0), ("B", 10))
    if include_sentinel:
        sources += (("Sentinel", 30),)
    names = tuple(name for name, _ in sources)
    roots = tuple(
        Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in sources
    )

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
        if include_sentinel:
            sentinel = bodies.pop("Sentinel")
            assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(250)
            assert sentinel.minimum == pytest.approx((30, 0, 0))
            assert sentinel.maximum == pytest.approx((35, 5, 10))
        if depth < 10:
            assert bodies.keys() == {"A", "B"}
            a, b = bodies["A"], bodies["B"]
            area = 5 if split else 25
            assert a.closed and a.volume_mm3 == pytest.approx(250 - area * depth)
            assert a.minimum == pytest.approx((0, 0, 0 if split else depth))
            assert a.maximum == pytest.approx((5, 5, 10))
            assert b.closed and b.volume_mm3 == pytest.approx(25 * (10 - depth))
            assert b.minimum == pytest.approx((10, 0, depth))
            assert b.maximum == pytest.approx((15, 5, 10))
        elif split:
            expected = (((0, 0, 0), (2, 5, 10)), ((3, 0, 0), (5, 5, 10)))
            assert len(bodies) == 2 and "B" not in bodies
            for body, (lo, hi) in zip(
                sorted(bodies.values(), key=lambda item: item.minimum[0]),
                expected,
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(100)
                assert body.minimum == pytest.approx(lo)
                assert body.maximum == pytest.approx(hi)
        else:
            assert not bodies
        return set(bodies)

    with native_session(output, command, role="build") as backend:
        initial = backend.execute(ModelIR(roots))
        assert set(initial.created_bodies) == set(names)
        execution: BodyExecution[str, int] = BodyExecution()
        for name in names:
            assert name in initial.created_bodies
            execution.record((name,))
        native_query(
            backend,
            "parameters.add",
            {
                "name": "cut_depth_mm",
                "expression": initial_depth,
                "unit": "mm",
            },
        )
        sketch = native_query(
            backend, "sketch.create", {"plane": "XY", "name": "Cutters"}
        )["sketch"]
        assert type(sketch) is int and sketch >= 0
        a0, a1 = ([2, -1], [3, 6]) if split else ([-1, -1], [6, 6])
        for p0, p1 in ((a0, a1), ([9, -1], [16, 6]), ([29, -1], [36, 6])):
            native_query(backend, "sketch.rectangle.two_point", {"p0": p0, "p1": p1})
        native_query(backend, "sketch.finish", {})
        targets = execution.fixed_operands((1, 0))
        assert targets == ("B", "A")
        bound = (
            ExtrudeCommand(
                "cut_depth_mm", "positive", operation="cut", all_profiles=True
            )
            .bind_targets(targets)
            .bind_sketch(sketch, ())
        )
        wire = bound.to_dict()
        assert wire["params"]["targets"] == ["B", "A"]
        before = observe_fixed_owner(
            native_query(backend, "component.list", {}), 0, execution.live, set()
        )
        reply = native_query(backend, wire["command"], wire["params"])
        after = native_query(backend, "component.list", {})
        effect = validate_transition(
            bound,
            reply,
            target=None,
            tool=None,
            live=execution.live,
            completed=set(),
            expected_name=None,
            native_owner=None,
            fixed_owner_before=before,
            fixed_owner_after=after,
        )
        assert effect.consumed == targets
        assert set(effect.identities) == verify(backend, initial_depth)
        if initial_depth < 10:
            assert effect.identities == ("B", "A")
        elif not split:
            assert effect.identities == ()
        else:
            assert len(effect.identities) == 2
        feature = effect.feature
        assert type(feature) is int and feature >= 0
        execution.record(effect.identities, consumed=effect.consumed, feature=feature)
        result_index = len(names)
        final_indices = (2, result_index) if include_sentinel else (result_index,)
        independent = ("Sentinel",) if include_sentinel else ()
        assert execution.final(final_indices) == (*independent, *effect.identities)
        assert execution.feature(result_index) == feature
        for old in (0, 1):
            with pytest.raises(ForgeError, match="live operand"):
                execution.operand(old)
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_depth)
        for depth in (5, 10, 2, 10, initial_depth):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": depth},
            )
            assert edit["errors"] == [], (depth, edit)
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == feature_name
            )


def test_fixed_participants_with_independent_editable_moves(
    native_case, native_session, native_query
):
    """Given: Two independently moved roots initially outside the cutter.
    When: Bind the same explicit targets and edit the saved move and cut depth.
    Then: The complete fixed result participates even without initial contact.
    """
    output, command = native_case("fixed_bound_cut_no_contact")
    design = output / "model.sc"
    shift = ParameterIR("shift_mm", LiteralIR(30), "mm")
    targets = []
    for name, x in (("A", 0), ("B", 10)):
        seed = Shape3DIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        targets.append(Shape3DIR(BodyMoveIR(seed, (shift, 0, 0)), name=name))
    sentinel = Shape3DIR(BoxIR(2, 2, 4), position=(7.5, 2.5, 2), name="Sentinel")
    model = ModelIR((*targets, sentinel))
    values = {"shift_mm": 30, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        offset, depth = values["shift_mm"], values["depth_mm"]
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == 3
        assert bodies.keys() == {"A", "B", "Sentinel"}
        fixed = bodies.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(16)
        assert fixed.minimum == pytest.approx((6.5, 1.5, 0))
        assert fixed.maximum == pytest.approx((8.5, 3.5, 4))
        for name, origin in (("A", 0), ("B", 10)):
            body = bodies[name]
            left = origin + offset
            overlap = max(0, min(left + 5, 18) - left)
            assert body.closed
            assert body.volume_mm3 == pytest.approx(250 - 5 * overlap * depth)
            assert body.minimum == pytest.approx(
                (left, 0, depth if overlap == 5 else 0)
            )
            assert body.maximum == pytest.approx((left + 5, 5, 10))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        initial = backend.execute(model)
        assert model.to_dict() == authored
        assert set(initial.created_bodies) == {"A", "B", "Sentinel"}
        execution: BodyExecution[str, int] = BodyExecution()
        for name in ("A", "B", "Sentinel"):
            execution.record((name,))
        native_query(
            backend,
            "parameters.add",
            {"name": "depth_mm", "expression": 3, "unit": "mm"},
        )
        sketch = native_query(
            backend, "sketch.create", {"plane": "XY", "name": "Cutter"}
        )["sketch"]
        assert type(sketch) is int and sketch >= 0
        native_query(
            backend, "sketch.rectangle.two_point", {"p0": [-1, -1], "p1": [18, 6]}
        )
        native_query(backend, "sketch.finish", {})
        bound = (
            ExtrudeCommand("depth_mm", "positive", operation="cut", all_profiles=True)
            .bind_targets(execution.fixed_operands((0, 1)))
            .bind_sketch(sketch, ())
        )
        wire = bound.to_dict()
        assert wire["params"]["targets"] == ["A", "B"]
        before = observe_fixed_owner(
            native_query(backend, "component.list", {}), 0, execution.live, set()
        )
        reply = native_query(backend, wire["command"], wire["params"])
        after = native_query(backend, "component.list", {})
        assert reply["created_bodies"] == reply["removed_bodies"] == []
        effect = validate_transition(
            bound,
            reply,
            target=None,
            tool=None,
            live=execution.live,
            completed=set(),
            expected_name=None,
            native_owner=None,
            fixed_owner_before=before,
            fixed_owner_after=after,
        )
        assert effect.identities == effect.consumed == ("A", "B")
        feature = effect.feature
        assert type(feature) is int and feature >= 0
        execution.record(effect.identities, consumed=effect.consumed, feature=feature)
        assert execution.final((2, 3)) == ("Sentinel", "A", "B")
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert isinstance(feature_name, str) and feature_name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("shift_mm", 1),
            ("shift_mm", 5),
            ("depth_mm", 6),
            ("shift_mm", 30),
            ("shift_mm", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
