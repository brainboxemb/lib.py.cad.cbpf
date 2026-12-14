"""Investigate whether explicit cut targets follow count-driven body membership."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


def test_cut_targets_follow_dynamic_pattern_membership(
    native_case, native_session, native_query
):
    """Given: A rectangular body set and an intersecting, unrelated sentinel.
    When: Cut all initially observed set members and grow the saved source count.
    Then: Every current set member must be cut and the sentinel must stay unchanged.

    This is an independent feasibility oracle. Retain the failure if explicit
    target names bind only the initially observed set.
    """
    output, command = native_case("dynamic_pattern_cut_targets")
    design = output / "model.sc"
    seed = ShapeIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    sentinel = ShapeIR(BoxIR(4, 4, 4), position=(70, 5, 2), name="Sentinel")
    values = {"nx_count": 2, "pitch_mm": 10, "cut_depth_mm": 1}

    def verify(backend):
        nx, pitch, depth = (
            values[key] for key in ("nx_count", "pitch_mm", "cut_depth_mm")
        )
        actual = {body.name: body for body in backend.measure()}
        fixed = actual.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64, abs=1e-5)
        assert fixed.minimum == pytest.approx((68, 3, 0), abs=1e-5)
        assert fixed.maximum == pytest.approx((72, 7, 4), abs=1e-5)
        expected = {(20 + i * pitch, 5 + j * 10) for i in range(nx) for j in range(2)}
        by_center = {}
        for body in actual.values():
            assert body.closed
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum[:2], body.maximum[:2], strict=True)
            )
            assert center not in by_center
            by_center[center] = body
        assert by_center.keys() == expected
        wrong = {
            str(center): (body.name, body.volume_mm3, body.minimum[2])
            for center, body in by_center.items()
            if body.volume_mm3 != pytest.approx(36 * (6 - depth), abs=1e-5)
            or body.minimum[2] != pytest.approx(depth, abs=1e-5)
        }
        assert not wrong, {"incorrect_cut_members": wrong, "parameters": values.copy()}
        for (x, y), body in by_center.items():
            assert body.minimum == pytest.approx((x - 3, y - 3, depth), abs=1e-5)
            assert body.maximum == pytest.approx((x + 3, y + 3, 6), abs=1e-5)

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed, sentinel)))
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
                "name": "BodyRectPat",
                "dir1": [1, 0, 0],
                "count1": "nx_count",
                "spacing1": "pitch_mm",
                "dir2": [0, 1, 0],
                "count2": 2,
                "spacing2": 10,
                "alignment": "right",
                "alignment2": "right",
            },
        )
        members = ["Seed", *pattern["created_bodies"]]
        assert len(members) == len(set(members)) == 4
        assert set(pattern["bodies"]) == {*members, "Sentinel"}
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutter"})
        native_query(
            backend, "sketch.rectangle.two_point", {"p0": [0, -5], "p1": [90, 25]}
        )
        native_query(backend, "sketch.finish", {})
        cut = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutter",
                "profiles": "all",
                "distance": "cut_depth_mm",
                "operation": "cut",
                "targets": members,
            },
        )
        assert set(cut["bodies"]) == {*members, "Sentinel"}
        assert set(cut["changed_bodies"]) == set(members)
        assert cut["created_bodies"] == cut["removed_bodies"] == []
        feature = cut["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
        assert isinstance(name, str) and name
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("pitch_mm", 12),
            ("cut_depth_mm", 2),
            ("nx_count", 3),
            ("nx_count", 1),
            ("nx_count", 2),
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
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == name
            )
