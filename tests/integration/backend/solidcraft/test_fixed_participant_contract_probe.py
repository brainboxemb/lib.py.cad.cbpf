"""Measure the fixed participant adapter prototype against a saved model."""

import pytest

from cbpf.backend.execution import BodyExecution
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.results import validate_transition
from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize(
    ("split", "initial_depth"),
    [(True, 2), (True, 10), (False, 10)],
)
def test_fixed_participant_bound_cut_replay(
    split, initial_depth, native_case, native_session, native_query
):
    """Given: Two stable scalar roots and an unrelated intersecting body.
    When: Bind a joint cut using the candidate ledger and adapter contract.
    Then: The exact result inventory and saved geometry agree across edits.

    The test constructs the command directly; model planning and the public
    API are intentionally not part of this research prototype.
    """
    output, command = native_case(f"fixed_bound_cut_{split}_{initial_depth}")
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in (("A", 0), ("B", 10), ("Sentinel", 30))
    )

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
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
        assert set(initial.created_bodies) == {"A", "B", "Sentinel"}
        execution: BodyExecution[str, int] = BodyExecution()
        for name in ("A", "B", "Sentinel"):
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
        reply = native_query(backend, wire["command"], wire["params"])
        effect = validate_transition(
            bound,
            reply,
            target=None,
            tool=None,
            live=execution.live,
            completed=set(),
            expected_name=None,
            native_owner=None,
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
        execution.record(
            effect.identities, consumed=effect.consumed, feature=feature
        )
        assert execution.final((2, 3)) == ("Sentinel", *effect.identities)
        assert execution.feature(3) == feature
        for old in (0, 1):
            with pytest.raises(ForgeError, match="live operand"):
                execution.operand(old)
        feature_name = native_query(
            backend, "timeline.inspect", {"feature": feature}
        )["name"]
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
