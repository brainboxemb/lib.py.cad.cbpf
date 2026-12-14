"""Investigate whether a saved body-list move follows changing set membership."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("editable_membership", [False, True])
def test_complete_set_move_replay(
    editable_membership, native_case, native_session, native_query
):
    """Given: A rectangular set of four boxes and one unrelated body.
    When: Move all initially observed members and edit the saved parameters.
    Then: Every current logical member must move, not just the initial names.

    This is a feasibility question, not an accepted CBPF contract. Preserve
    a failing dynamic-member assertion as evidence if the command binds only
    the initially enumerated bodies.
    """
    output, command = native_case(f"complete_set_move_{editable_membership}")
    design = output / "model.sc"
    side = ParameterIR("side_mm", LiteralIR(6), "mm")
    seed = ShapeIR(BoxIR(side, side, side), position=(20, 5, 3), name="Seed")
    sentinel = ShapeIR(BoxIR(4, 4, 4), position=(0, 100, 2), name="Sentinel")
    values = {
        "nx_count": 2,
        "ny_count": 2,
        "pitch_x_mm": 10,
        "pitch_y_mm": 10,
        "side_mm": 6,
        "lift_mm": 20,
    }
    move_feature = None
    move_name = None

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy = values["pitch_x_mm"], values["pitch_y_mm"]
        size, lift = values["side_mm"], values["lift_mm"]
        by_name = {body.name: body for body in backend.measure()}
        fixed = by_name.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64, abs=1e-5)
        assert fixed.minimum == pytest.approx((-2, 98, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((2, 102, 4), abs=1e-5)
        assert len(by_name) == nx * ny
        actual = {}
        for body in by_name.values():
            assert body.closed and body.volume_mm3 == pytest.approx(size**3, abs=1e-5)
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            assert center not in actual
            actual[center] = body.name
        expected = {
            (20 + i * dx, 5 + j * dy, 3 + lift) for i in range(nx) for j in range(ny)
        }
        assert actual.keys() == expected, {
            "missing_moved_stations": sorted(expected - actual.keys()),
            "unexpected_stations": {
                str(center): actual[center] for center in actual.keys() - expected
            },
            "parameters": values.copy(),
        }
        assert (
            native_query(backend, "timeline.inspect", {"feature": move_feature})["name"]
            == move_name
        )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed, sentinel)))
        for key, value in values.items():
            if key != "side_mm":
                native_query(
                    backend,
                    "parameters.add",
                    {
                        "name": key,
                        "expression": value,
                        "unit": "" if key.endswith("_count") else "mm",
                    },
                )
        pattern = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "bodies": ["Seed"],
                "name": "BodyRectPat",
                "dir1": [1, 0, 0],
                "count1": "nx_count",
                "spacing1": "pitch_x_mm",
                "dir2": [0, 1, 0],
                "count2": "ny_count",
                "spacing2": "pitch_y_mm",
                "alignment": "right",
                "alignment2": "right",
                "reversed": False,
                "reversed2": False,
            },
        )
        members = ["Seed", *pattern["created_bodies"]]
        assert len(members) == len(set(members)) == 4
        assert set(pattern["bodies"]) == {*members, "Sentinel"}
        moved = native_query(
            backend,
            "solid.move",
            {
                "bodies": members,
                "translate": [0, 0, "lift_mm"],
                "copy": False,
                "name": "CompleteSetMove",
            },
        )
        assert set(moved["bodies"]) == {*members, "Sentinel"}
        assert set(moved["changed_bodies"]) == set(members)
        assert moved["created_bodies"] == moved["removed_bodies"] == []
        move_feature = moved["feature"]
        move_name = native_query(
            backend, "timeline.inspect", {"feature": move_feature}
        )["name"]
        assert isinstance(move_name, str) and move_name
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("pitch_x_mm", 12), ("side_mm", 7), ("lift_mm", 25)]
        if editable_membership:
            edits += [
                ("nx_count", 3),
                ("ny_count", 3),
                ("nx_count", 1),
                ("nx_count", 2),
            ]
        for key, value in edits:
            changed = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert changed["errors"] == [], (key, changed)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
