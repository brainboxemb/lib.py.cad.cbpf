"""Check whether a downstream named target follows an editable pattern station."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("grid", [False, True])
def test_named_cut_target_follows_logical_pattern_station(
    grid, native_case, native_session, native_query
):
    """Given: A pattern with a named body at logical station (1,0).
    When: Cut that body and edit the saved pattern count and pitch.
    Then: Only the originally selected logical station must be cut.

    A one-axis pattern is a control. Preserve the two-axis counterexample
    if the surviving target name silently points to a different station.
    """
    output, command = native_case(f"pattern_member_target_{grid}")
    design = output / "model.sc"
    seed = ShapeIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    values = {"nx_count": 2, "ny_count": 2 if grid else 1, "pitch_mm": 10}
    feature = None
    target_name = None

    def stations(backend):
        nx, ny, pitch = (values[key] for key in ("nx_count", "ny_count", "pitch_mm"))
        expected = {
            (20 + i * pitch, 5 + j * 12): (i, j)
            for i in range(nx)
            for j in range(ny)
        }
        actual = {}
        for body in backend.measure():
            assert body.closed
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum[:2], body.maximum[:2], strict=True)
            )
            assert center in expected
            station = expected[center]
            assert station not in actual
            actual[station] = body
        assert actual.keys() == set(expected.values())
        return actual

    def verify(backend):
        actual = stations(backend)
        incorrect = {}
        for station, body in actual.items():
            i, j = station
            x, y = 20 + i * values["pitch_mm"], 5 + j * 12
            lower = 2 if station == (1, 0) else 0
            assert body.maximum == pytest.approx((x + 3, y + 3, 6))
            assert body.minimum[:2] == pytest.approx((x - 3, y - 3))
            if (
                body.minimum[2] != pytest.approx(lower)
                or body.volume_mm3 != pytest.approx(36 * (6 - lower))
            ):
                incorrect[str(station)] = (
                    body.name,
                    body.minimum[2],
                    body.volume_mm3,
                )
        assert not incorrect, {
            "incorrect_stations": incorrect,
            "target_name": target_name,
            "values": values.copy(),
        }
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "MemberCut"
        )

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
        initial = stations(backend)
        assert set(pattern["bodies"]) == {body.name for body in initial.values()}
        assert all(body.volume_mm3 == pytest.approx(216) for body in initial.values())
        target_name = initial[(1, 0)].name
        assert target_name.startswith("Grid_")
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutter"})
        native_query(
            backend, "sketch.rectangle.two_point", {"p0": [0, -5], "p1": [80, 45]}
        )
        native_query(backend, "sketch.finish", {})
        result = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutter",
                "profiles": "all",
                "distance": 2,
                "operation": "cut",
                "targets": [target_name],
                "name": "MemberCut",
            },
        )
        assert set(result["bodies"]) == set(pattern["bodies"])
        assert result["changed_bodies"] == [target_name]
        assert result["created_bodies"] == result["removed_bodies"] == []
        feature = result["feature"]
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
        edits.extend([("nx_count", 2), ("pitch_mm", 10)])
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
