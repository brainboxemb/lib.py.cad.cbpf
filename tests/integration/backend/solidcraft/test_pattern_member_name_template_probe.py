"""Check whether an explicit pattern name template identifies a logical station."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("grid", [False, True])
def test_pattern_template_names_follow_logical_stations(
    grid, native_case, native_session, native_query
):
    """Given: A count-driven pattern with an explicit copy-name template.
    When: Edit its saved counts and pitch, including shrink and regrowth.
    Then: Every surviving or restored logical station retains its own name.

    The one-axis control distinguishes sequential names from a stable grid
    address. A failure is research evidence, not a product acceptance test.
    """
    output, command = native_case(f"pattern_member_template_{grid}")
    design = output / "model.sc"
    seed = ShapeIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    values = {"nx_count": 2, "ny_count": 2 if grid else 1, "pitch_mm": 10}
    history = {}
    feature = None

    def verify(backend):
        nx, ny, pitch = (values[key] for key in ("nx_count", "ny_count", "pitch_mm"))
        expected = {
            (20 + i * pitch, 5 + j * 12, 3): (i, j)
            for i in range(nx)
            for j in range(ny)
        }
        actual = {}
        names = set()
        for body in backend.measure():
            assert body.closed and body.volume_mm3 == pytest.approx(216)
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            assert center in expected
            station = expected[center]
            assert station not in actual and body.name not in names
            actual[station] = body.name
            names.add(body.name)
            assert body.minimum == pytest.approx(tuple(v - 3 for v in center))
            assert body.maximum == pytest.approx(tuple(v + 3 for v in center))
            if station == (0, 0):
                assert body.name == "Seed"
            else:
                assert body.name.startswith("Grid_")
        assert actual.keys() == set(expected.values())
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "GridPattern"
        )
        changed = {
            station: (history[station], name)
            for station, name in actual.items()
            if station in history and name != history[station]
        }
        assert not changed, {"changed_station_names": changed, "values": values.copy()}
        history.update(actual)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed,)))
        for key, value in values.items():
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
                "name": "GridPattern",
                "dir1": [1, 0, 0],
                "count1": "nx_count",
                "spacing1": "pitch_mm",
                "dir2": [0, 1, 0],
                "count2": "ny_count",
                "spacing2": 12,
                "alignment": "right",
                "alignment2": "right",
                "body_name_template": "Grid_{i}",
            },
        )
        feature = pattern["feature"]
        assert type(feature) is int and feature >= 0
        assert set(pattern["bodies"]) == {body.name for body in backend.measure()}
        assert (
            len(pattern["created_bodies"])
            == values["nx_count"] * values["ny_count"] - 1
        )
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        edits = [("pitch_mm", 14), ("nx_count", 3)]
        if grid:
            edits.extend([("ny_count", 3), ("ny_count", 2)])
        edits.extend([("nx_count", 1), ("nx_count", 3), ("pitch_mm", 10)])
        for key, value in edits:
            result = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert result["errors"] == [], result
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
