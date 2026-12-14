"""Check an explicit material selection when all selected bodies miss the cutter."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


def test_cut_with_no_initial_selected_contact_replays(
    native_case, native_session, native_query
):
    """Given: Two selected solids outside a cutter and an intersecting sentinel.
    When: Author the cut and move both selected solids into and out of contact.
    Then: The no-contact feature preserves its exact selection through saved edits.

    The initial result is unchanged but not empty. A refusal to create or
    replay this feature is retained as a separate feasibility result.
    """
    output, command = native_case("fixed_participant_no_initial_contact")
    design = output / "model.sc"
    roots = (
        ShapeIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="A"),
        ShapeIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B"),
        ShapeIR(BoxIR(2, 2, 4), position=(7.5, 2.5, 2), name="Sentinel"),
    )
    values = {"shift_mm": 30, "depth_mm": 3}
    feature = None

    def verify(backend):
        shift, depth = values["shift_mm"], values["depth_mm"]
        actual = {body.name: body for body in backend.measure()}
        assert actual.keys() == {"A", "B", "Sentinel"}
        fixed = actual.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(16)
        assert fixed.minimum == pytest.approx((6.5, 1.5, 0))
        assert fixed.maximum == pytest.approx((8.5, 3.5, 4))
        for name, origin in (("A", 0), ("B", 10)):
            body = actual[name]
            left = origin + shift
            overlap = max(0, min(left + 5, 18) - left)
            assert body.closed
            assert body.volume_mm3 == pytest.approx(250 - 5 * overlap * depth)
            assert body.minimum == pytest.approx(
                (left, 0, depth if overlap == 5 else 0)
            )
            assert body.maximum == pytest.approx((left + 5, 5, 10))
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "FixedCut"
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
                "bodies": ["A", "B"],
                "translate": ["shift_mm", 0, 0],
                "copy": False,
            },
        )
        assert set(moved["bodies"]) == {"A", "B", "Sentinel"}
        assert set(moved["changed_bodies"]) == {"A", "B"}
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
                "name": "FixedCut",
            },
        )
        assert set(result["bodies"]) == {"A", "B", "Sentinel"}
        assert result["created_bodies"] == result["removed_bodies"] == []
        assert set(result["changed_bodies"]) <= {"A", "B"}
        feature = result["feature"]
        assert type(feature) is int and feature >= 0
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
