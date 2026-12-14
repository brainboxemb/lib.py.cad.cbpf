"""Measure whole-body-set replay before choosing a general result contract."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("initial", [(2, 2), (1, 1)])
def test_nested_body_set_count_replay(
    initial, native_case, native_session, native_query
):
    """Given: A rectangular body set and an unrelated sentinel.
    When: Repeat the entire rectangular feature by 180 degrees and edit both counts.
    Then: Every current member is copied at its exact station through saved reopening.
    """
    output, command = native_case(f"body_set_replay_{initial[0]}_{initial[1]}")
    design = output / "model.sc"
    side = ParameterIR("side_mm", LiteralIR(6), "mm")
    seed = ShapeIR(BoxIR(side, side, side), position=(20, 5, 3), name="Seed")
    sentinel = ShapeIR(BoxIR(4, 4, 4), position=(0, 100, 2), name="Sentinel")
    initial_values = {
        "nx_count": initial[0],
        "ny_count": initial[1],
        "pitch_x_mm": 10,
        "pitch_y_mm": 10,
        "side_mm": 6,
    }
    values = initial_values.copy()
    feature_ids = {}
    surviving = {}

    def verify(backend):
        nx, ny = values["nx_count"], values["ny_count"]
        dx, dy = values["pitch_x_mm"], values["pitch_y_mm"]
        size = values["side_mm"]
        original_centers = [
            (20 + i * dx, 5 + j * dy, 3) for i in range(nx) for j in range(ny)
        ]
        expected = sorted(
            original_centers + [(-x, -y, z) for x, y, z in original_centers]
        )
        bodies = backend.measure()
        assert len(bodies) == 1 + 2 * nx * ny
        by_name = {body.name: body for body in bodies}
        assert len(by_name) == len(bodies)
        fixed = by_name.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64, abs=1e-5)
        assert fixed.minimum == pytest.approx((-2, 98, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((2, 102, 4), abs=1e-5)
        original = by_name["Seed"]
        assert original.minimum == pytest.approx(
            (20 - size / 2, 5 - size / 2, 3 - size / 2), abs=1e-5
        )
        actual = []
        for body in by_name.values():
            assert body.closed and body.volume_mm3 == pytest.approx(size**3, abs=1e-5)
            center = tuple(
                (lo + hi) / 2 for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            for lo, hi, c in zip(body.minimum, body.maximum, center, strict=True):
                assert lo == pytest.approx(c - size / 2, abs=1e-5)
                assert hi == pytest.approx(c + size / 2, abs=1e-5)
            actual.append(center)
        assert len(set(tuple(round(x, 6) for x in c) for c in actual)) == len(expected)
        for actual_center, expected_center in zip(
            sorted(actual, key=lambda p: tuple(round(x, 6) for x in p)),
            expected,
            strict=True,
        ):
            assert actual_center == pytest.approx(expected_center, abs=1e-5)
        assert sum(body.volume_mm3 for body in bodies) == pytest.approx(
            64 + 2 * nx * ny * size**3, abs=1e-4
        )
        # A logical station that survives an edit must retain its observed name.
        stations = {
            tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            ): body.name
            for body in by_name.values()
        }
        if (dx, dy) == (10, 10):
            for center, name in surviving.items():
                if center in stations:
                    assert stations[center] == name, (center, name, stations[center])
            surviving.update(stations)
        for name, identity in feature_ids.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed, sentinel)))
        for key, value in initial_values.items():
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
        first = native_query(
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
        first_bodies = {body.name for body in backend.measure()}
        assert len(first_bodies) == 1 + initial[0] * initial[1]
        assert set(first["bodies"]) == first_bodies
        assert set(first["created_bodies"]) == first_bodies - {"Seed", "Sentinel"}
        assert set(first["changed_bodies"]) <= {"Seed"}
        assert first["removed_bodies"] == []
        first_id = first["feature"]
        assert type(first_id) is int and first_id >= 0
        first_name = native_query(backend, "timeline.inspect", {"feature": first_id})[
            "name"
        ]
        assert first_name == "BodyRectPat"
        feature_ids[first_name] = first_id
        second = native_query(
            backend,
            "solid.pattern.circular",
            {
                "features": [first_name],
                "name": "WholeSetRepeat",
                "axis": "Z",
                "count": 2,
                "angle": "360 deg",
            },
        )
        second_bodies = {body.name for body in backend.measure()}
        assert set(second["bodies"]) == second_bodies
        assert set(second["created_bodies"]) == second_bodies - first_bodies
        assert len(second["created_bodies"]) == initial[0] * initial[1]
        assert set(second["changed_bodies"]) <= first_bodies - {"Sentinel"}
        assert second["removed_bodies"] == []
        assert first_bodies <= second_bodies
        second_id = second["feature"]
        assert type(second_id) is int and second_id != first_id
        second_name = native_query(backend, "timeline.inspect", {"feature": second_id})[
            "name"
        ]
        assert second_name == "WholeSetRepeat"
        feature_ids[second_name] = second_id
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("nx_count", 3),
            ("ny_count", 2),
            ("nx_count", 1),
            ("ny_count", 1),
            ("nx_count", 2),
            ("ny_count", 2),
            ("pitch_x_mm", 12),
            ("pitch_y_mm", 14),
            ("side_mm", 7),
            ("nx_count", 3),
            ("ny_count", 3),
            ("nx_count", initial[0]),
            ("ny_count", initial[1]),
            ("pitch_x_mm", 10),
            ("pitch_y_mm", 10),
            ("side_mm", 6),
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
