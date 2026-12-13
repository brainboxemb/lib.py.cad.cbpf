"""Probe fixed multi-body participation and complete consumption through replay."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize(
    ("explicit", "selection_field"),
    [
        pytest.param(True, "participants", id="True"),
        pytest.param(False, "participants", id="False"),
        pytest.param(True, "targets", id="targets"),
    ],
)
def test_fixed_participant_cut_replay(
    explicit, selection_field, native_case, native_session, native_query
):
    """Given: Three independent bodies and three separated cutter profiles.
    When: Apply a finite cut and edit its depth across complete consumption.
    Then: The exact selected bodies change, disappear and return on replay.

    Compare explicit participant selection with the engine's implicit
    selection. This is a feasibility probe, not an accepted CBPF contract.
    """
    output, command = native_case(f"fixed_{selection_field}_cut_{explicit}")
    design = output / "model.sc"
    roots = tuple(
        ShapeIR(BoxIR(5, 5, 10), position=(x + 2.5, 2.5, 5), name=name)
        for name, x in (("A", 0), ("B", 10), ("C", 30))
    )

    def verify(backend, depth):
        actual = {body.name: body for body in backend.measure()}
        expected = {"B": 250 - 4 * depth, "C": 250 if explicit else 250 - 4 * depth}
        if depth < 10:
            expected["A"] = 25 * (10 - depth)
        assert actual.keys() == expected.keys()
        for name, volume in expected.items():
            body = actual[name]
            assert body.closed
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
            x = {"A": 0, "B": 10, "C": 30}[name]
            assert body.minimum == pytest.approx((x, 0, depth if name == "A" else 0))
            assert body.maximum == pytest.approx((x + 5, 5, 10))

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        native_query(
            backend,
            "parameters.add",
            {"name": "cut_depth_mm", "expression": 10, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutters"})
        for p0, p1 in (
            ([-1, -1], [6, 6]),
            ([12, 2], [14, 4]),
            ([32, 2], [34, 4]),
        ):
            native_query(
                backend, "sketch.rectangle.two_point", {"p0": p0, "p1": p1}
            )
        native_query(backend, "sketch.finish", {})
        params = {
            "sketch": "Cutters",
            "profiles": "all",
            "distance": "cut_depth_mm",
            "operation": "cut",
        }
        if explicit:
            params[selection_field] = ["A", "B"]
        cut = native_query(backend, "solid.extrude", params)
        assert set(cut["bodies"]) == {"B", "C"}
        assert set(cut["changed_bodies"]) == ({"B"} if explicit else {"B", "C"})
        assert cut["removed_bodies"] == ["A"]
        assert cut["created_bodies"] == []
        feature = cut["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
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
            assert native_query(
                backend, "timeline.inspect", {"feature": feature}
            )["name"] == name
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, depth)
