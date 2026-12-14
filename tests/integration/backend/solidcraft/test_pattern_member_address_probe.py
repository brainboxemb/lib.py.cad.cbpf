"""Measure saved logical omission independently from generated copy names."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR


@pytest.mark.parametrize("member", [False, True])
def test_pattern_omission_preserves_logical_address(
    member, native_case, native_session, native_query
):
    """Given: A two-axis body grid with logical station (1,0) omitted.
    When: Edit both counts and pitch, remove and restore the omitted station.
    Then: The same address remains omitted, not its previous flattened ordinal.

    This tests the operation's own omission contract, not downstream body
    selection or a claim that generated body names are stable.
    """
    output, command = native_case(f"pattern_omission_address_{member}")
    design = output / "model.sc"
    seed = ShapeIR(BoxIR(6, 6, 6), position=(20, 5, 3), name="Seed")
    values = {"nx_count": 2, "ny_count": 2, "pitch_mm": 10}
    feature = None

    def verify(backend):
        nx, ny, pitch = (values[key] for key in ("nx_count", "ny_count", "pitch_mm"))
        expected = {
            (20 + i * pitch, 5 + j * 12, 3)
            for i in range(nx)
            for j in range(ny)
            if (i, j) != (1, 0)
        }
        actual = set()
        for body in backend.measure():
            assert body.closed and body.volume_mm3 == pytest.approx(216)
            center = tuple(
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            assert center not in actual
            actual.add(center)
            assert body.minimum == pytest.approx(tuple(v - 3 for v in center))
            assert body.maximum == pytest.approx(tuple(v + 3 for v in center))
        assert actual == expected, {"values": values.copy()}
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == "GridPattern"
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
        omission = {"skip_members": [[3, 0, 0]]} if member else {"skip": [3]}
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
                **omission,
            },
        )
        feature = pattern["feature"]
        assert type(feature) is int and feature >= 0
        assert set(pattern["bodies"]) == {body.name for body in backend.measure()}
        assert len(pattern["created_bodies"]) == 2
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("pitch_mm", 14),
            ("nx_count", 3),
            ("ny_count", 3),
            ("nx_count", 1),
            ("nx_count", 3),
            ("ny_count", 2),
            ("pitch_mm", 10),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
