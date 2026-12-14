"""Measure fixed target selection after upstream result cardinality changes."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("split", "selection_field"),
    [
        (True, "participants"),
        (False, "participants"),
        (True, "targets"),
        (False, "targets"),
    ],
)
def test_fixed_participants_after_upstream_cardinality_change(
    split, selection_field, native_case, native_session, native_query
):
    """Given: Two selected roots and an earlier editable cut on the first.
    When: Apply a second cut and let the earlier result disappear or split.
    Then: The later cut must follow the entire intended authored result.

    This is a feasibility oracle, not accepted public behavior. Preserve a
    failure if explicit target names cannot follow a changing result.
    """
    output, command = native_case(
        f"fixed_participant_history_{selection_field}_{split}"
    )
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in (("A", 0), ("B", 10), ("Sentinel", 30))
    )
    feature_ids = {}

    def verify(backend, depth):
        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured)
        sentinel = bodies.pop("Sentinel")
        assert sentinel.closed and sentinel.volume_mm3 == pytest.approx(250)
        assert sentinel.minimum == pytest.approx((30, 0, 0))
        assert sentinel.maximum == pytest.approx((35, 5, 10))
        b = bodies.pop("B")
        assert b.closed and b.volume_mm3 == pytest.approx(200)
        assert b.minimum == pytest.approx((10, 1, 0))
        assert b.maximum == pytest.approx((15, 5, 10))

        if depth < 10:
            (a,) = bodies.values()
            expected_volume = 200 - 4 * depth if split else 20 * (10 - depth)
            assert a.closed and a.volume_mm3 == pytest.approx(expected_volume)
            assert a.minimum == pytest.approx((0, 1, 0 if split else depth))
            assert a.maximum == pytest.approx((5, 5, 10))
        elif split:
            expected = (((0, 1, 0), (2, 5, 10)), ((3, 1, 0), (5, 5, 10)))
            assert len(bodies) == 2
            for body, (lo, hi) in zip(
                sorted(bodies.values(), key=lambda item: item.minimum[0]),
                expected,
                strict=True,
            ):
                assert body.closed and body.volume_mm3 == pytest.approx(80)
                assert body.minimum == pytest.approx(lo)
                assert body.maximum == pytest.approx(hi)
        else:
            assert not bodies
        for name, identity in feature_ids.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        native_query(
            backend,
            "parameters.add",
            {"name": "first_depth_mm", "expression": 2, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "FirstCutter"})
        p0, p1 = ([2, -1], [3, 6]) if split else ([-1, -1], [6, 6])
        native_query(backend, "sketch.rectangle.two_point", {"p0": p0, "p1": p1})
        native_query(backend, "sketch.finish", {})
        first = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "FirstCutter",
                "profiles": "all",
                "distance": "first_depth_mm",
                "operation": "cut",
                "targets": ["A"],
            },
        )
        assert set(first["bodies"]) == {"A", "B", "Sentinel"}
        assert first["changed_bodies"] == ["A"]
        assert first["created_bodies"] == first["removed_bodies"] == []
        native_query(backend, "sketch.create", {"plane": "XY", "name": "SecondCutter"})
        native_query(
            backend, "sketch.rectangle.two_point", {"p0": [-1, -1], "p1": [36, 1]}
        )
        native_query(backend, "sketch.finish", {})
        second = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "SecondCutter",
                "profiles": "all",
                "distance": 10,
                "operation": "cut",
                selection_field: ["A", "B"],
            },
        )
        assert set(second["bodies"]) == {"A", "B", "Sentinel"}
        assert set(second["changed_bodies"]) == {"A", "B"}
        assert second["created_bodies"] == second["removed_bodies"] == []
        for result in (first, second):
            identity = result["feature"]
            name = native_query(backend, "timeline.inspect", {"feature": identity})[
                "name"
            ]
            assert isinstance(name, str) and name
            feature_ids[name] = identity
        assert len(feature_ids) == 2 and len(set(feature_ids.values())) == 2
        verify(backend, 2)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 2)
        for depth in (5, 10, 2, 10, 5):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "first_depth_mm", "expression": depth},
            )
            assert edit["errors"] == [], (depth, edit)
            verify(backend, depth)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
