"""Check explicit fixed material participants across changes in geometric contact."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("initial_shift", [1, 20])
def test_fixed_cut_participants_follow_contact(
    initial_shift, native_case, native_session, native_query
):
    """Given: Two selected roots, one initially in or outside the cutter.
    When: Move the second root into, partly into and out of the saved cut.
    Then: The exact authored selection survives, independent of initial contact.

    A third body intersects the cutter throughout and must remain unchanged.
    Retain any failure to apply the cut after a selected body moves into it.
    """
    output, command = native_case(f"fixed_participant_contact_{initial_shift}")
    design = output / "model.sc"
    roots = (
        ShapeIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="A"),
        ShapeIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B"),
        ShapeIR(BoxIR(2, 2, 4), position=(7.5, 2.5, 2), name="Sentinel"),
    )
    values = {"shift_mm": initial_shift, "depth_mm": 3}
    feature = None
    feature_name = None

    def verify(backend):
        shift, depth = values["shift_mm"], values["depth_mm"]
        actual = {body.name: body for body in backend.measure()}
        assert set(actual) == {"A", "B", "Sentinel"}
        a, b, fixed = (actual[name] for name in ("A", "B", "Sentinel"))
        assert a.closed and b.closed and fixed.closed
        assert a.volume_mm3 == pytest.approx(25 * (10 - depth))
        assert a.minimum == pytest.approx((0, 0, depth))
        assert a.maximum == pytest.approx((5, 5, 10))
        left = 10 + shift
        overlap = max(0, min(left + 5, 18) - left)
        assert b.volume_mm3 == pytest.approx(250 - 5 * overlap * depth), {
            "shift": shift,
            "depth": depth,
            "overlap": overlap,
        }
        assert b.minimum == pytest.approx((left, 0, depth if overlap == 5 else 0))
        assert b.maximum == pytest.approx((left + 5, 5, 10))
        assert fixed.volume_mm3 == pytest.approx(16)
        assert fixed.minimum == pytest.approx((6.5, 1.5, 0))
        assert fixed.maximum == pytest.approx((8.5, 3.5, 4))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR(roots))
        for key, value in values.items():
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": "mm"},
            )
        moved = native_query(
            backend,
            "solid.move",
            {
                "bodies": ["B"],
                "translate": ["shift_mm", 0, 0],
                "copy": False,
            },
        )
        assert set(moved["bodies"]) == {"A", "B", "Sentinel"}
        assert moved["changed_bodies"] == ["B"]
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutter"})
        native_query(
            backend, "sketch.rectangle.two_point", {"p0": [-1, -1], "p1": [18, 6]}
        )
        native_query(backend, "sketch.finish", {})
        result = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutter",
                "profiles": "all",
                "distance": "depth_mm",
                "operation": "cut",
                "targets": ["A", "B"],
            },
        )
        assert set(result["bodies"]) == {"A", "B", "Sentinel"}
        assert result["created_bodies"] == result["removed_bodies"] == []
        assert "A" in result["changed_bodies"]
        assert set(result["changed_bodies"]) <= {"A", "B"}
        if initial_shift == 1:
            assert set(result["changed_bodies"]) == {"A", "B"}
        feature = result["feature"]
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
            ("shift_mm", 20 if initial_shift == 1 else 1),
            ("shift_mm", 5),
            ("depth_mm", 6),
            ("shift_mm", 20),
            ("shift_mm", 1),
            ("depth_mm", 3),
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
