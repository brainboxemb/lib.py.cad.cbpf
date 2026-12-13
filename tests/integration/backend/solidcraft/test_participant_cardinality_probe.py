"""Probe mixed split/consume and empty participant results on saved replay."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("split", "selection_field"),
    [
        pytest.param(True, "participants", id="True"),
        pytest.param(False, "participants", id="False"),
        pytest.param(True, "targets", id="targets-split"),
        pytest.param(False, "targets", id="targets-empty"),
    ],
)
def test_participant_cardinality_replay(
    split, selection_field, native_case, native_session, native_query
):
    """Given: Two selected bodies and an intersecting, unselected sentinel.
    When: Cut through the participants, then vary the saved cut depth.
    Then: The complete result changes cardinality, not the sentinel.

    The initial cut tests the mixed split/consume or empty-result response.
    Later checks use independent volumes and bounds, not generated names.
    """
    output, command = native_case(f"{selection_field}_cardinality_{split}")
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in (("A", 0), ("B", 10), ("Sentinel", 30))
    )

    def verify(backend, depth):
        actual = {body.name: body for body in backend.measure()}
        sentinel = actual.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(250)
        assert sentinel.minimum == pytest.approx((30, 0, 0))
        assert sentinel.maximum == pytest.approx((35, 5, 10))
        if depth < 10:
            assert actual.keys() == {"A", "B"}
            a = actual["A"]
            assert a.closed
            area = 5 if split else 25
            assert a.volume_mm3 == pytest.approx(250 - area * depth)
            assert a.minimum == pytest.approx((0, 0, 0 if split else depth))
            assert a.maximum == pytest.approx((5, 5, 10))
            b = actual["B"]
            assert b.closed and b.volume_mm3 == pytest.approx(25 * (10 - depth))
            assert b.minimum == pytest.approx((10, 0, depth))
            assert b.maximum == pytest.approx((15, 5, 10))
        elif split:
            assert len(actual) == 2 and "B" not in actual
            expected = (((0, 0, 0), (2, 5, 10)), ((3, 0, 0), (5, 5, 10)))
            for body, (lo, hi) in zip(
                sorted(actual.values(), key=lambda item: item.minimum[0]),
                expected,
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(100)
                assert body.minimum == pytest.approx(lo)
                assert body.maximum == pytest.approx(hi)
        else:
            assert actual == {}
        return set(actual) | {"Sentinel"}

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        native_query(
            backend,
            "parameters.add",
            {"name": "cut_depth_mm", "expression": 10, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutters"})
        a0, a1 = ([2, -1], [3, 6]) if split else ([-1, -1], [6, 6])
        for p0, p1 in ((a0, a1), ([9, -1], [16, 6]), ([29, -1], [36, 6])):
            native_query(
                backend, "sketch.rectangle.two_point", {"p0": p0, "p1": p1}
            )
        native_query(backend, "sketch.finish", {})
        result = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutters",
                "profiles": "all",
                "distance": "cut_depth_mm",
                "operation": "cut",
                selection_field: ["A", "B"],
            },
        )
        before = {"A", "B", "Sentinel"}
        after = verify(backend, 10)
        assert set(result["bodies"]) == after
        assert set(result["created_bodies"]) == after - before
        assert set(result["removed_bodies"]) == before - after
        assert set(result["changed_bodies"]) == (before & after) - {"Sentinel"}
        assert "B" in result["removed_bodies"]
        feature = result["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 10)
        for depth in (5, 10, 2, 10):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": depth},
            )
            assert changed["errors"] == [], changed
            verify(backend, depth)
            assert native_query(
                backend, "timeline.inspect", {"feature": feature}
            )["name"] == name
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)


@pytest.mark.parametrize("selection_field", ["participants", "targets"])
def test_all_model_bodies_consumed_and_restored(
    selection_field, native_case, native_session, native_query
):
    """Given: A model with two explicitly selected solids and no other bodies.
    When: Consume both with a cut, save the empty model and edit the depth.
    Then: The exact empty inventory and feature persist; both solids reappear.
    """
    output, command = native_case(f"all_bodies_consumed_{selection_field}")
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in (("A", 0), ("B", 10))
    )

    def verify(backend, depth):
        actual = {body.name: body for body in backend.measure()}
        if depth == 10:
            assert actual == {}
            return
        assert actual.keys() == {"A", "B"}
        for name, x in (("A", 0), ("B", 10)):
            body = actual[name]
            assert body.closed
            assert body.volume_mm3 == pytest.approx(25 * (10 - depth))
            assert body.minimum == pytest.approx((x, 0, depth))
            assert body.maximum == pytest.approx((x + 5, 5, 10))

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        native_query(
            backend,
            "parameters.add",
            {"name": "cut_depth_mm", "expression": 10, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutters"})
        for p0, p1 in (([-1, -1], [6, 6]), ([9, -1], [16, 6])):
            native_query(
                backend, "sketch.rectangle.two_point", {"p0": p0, "p1": p1}
            )
        native_query(backend, "sketch.finish", {})
        result = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutters",
                "profiles": "all",
                "distance": "cut_depth_mm",
                "operation": "cut",
                selection_field: ["A", "B"],
            },
        )
        assert result["bodies"] == []
        assert result["created_bodies"] == []
        assert result["changed_bodies"] == []
        assert set(result["removed_bodies"]) == {"A", "B"}
        feature = result["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
        assert isinstance(name, str) and name
        verify(backend, 10)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 10)
        for depth in (5, 10, 2, 10):
            changed = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": depth},
            )
            assert changed["errors"] == [], changed
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == name
            )
