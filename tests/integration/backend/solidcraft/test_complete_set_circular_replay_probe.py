"""Measure editable outer circular quantities for a complete body set."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("outer_quantity", ["count", "angle", "combined"])
def test_complete_set_circular_quantity_replay(
    outer_quantity, native_case, native_session, native_query
):
    """Given: A rectangular set and a second ordinary circular repeat.
    When: Edit the outer count or angle and the inner count and pitch.
    Then: Every current member follows the independent angular stations.
    """
    output, command = native_case(f"complete_set_circular_{outer_quantity}")
    design = output / "model.sc"
    side = ParameterIR("side_mm", LiteralIR(6), "mm")
    combined = outer_quantity == "combined"
    base_x, sentinel_y = (120, 250) if combined else (30, 100)
    seed = ShapeIR(BoxIR(side, side, side), position=(base_x, 5, 3), name="Seed")
    sentinel = ShapeIR(BoxIR(4, 4, 4), position=(0, sentinel_y, 2), name="Sentinel")
    values = {"nx_count": 2, "pitch_mm": 14, "side_mm": 6}
    values.update(outer_count=3, sweep_deg=360, ny_count=2 if combined else 1)
    values["pitch_y_mm"] = 16
    feature_ids = {}

    def verify(backend):
        nx, pitch, size = (values[key] for key in ("nx_count", "pitch_mm", "side_mm"))
        ny, pitch_y = values["ny_count"], values["pitch_y_mm"]
        count, angle = values["outer_count"], values["sweep_deg"]
        delta = math.radians(angle / (count if abs(angle) == 360 else count - 1))
        expected = {}
        for step in range(count):
            theta = step * delta
            cos, sin = math.cos(theta), math.sin(theta)
            half = size / 2 * (abs(cos) + abs(sin))
            for i in range(nx):
                for j in range(ny):
                    x, y = base_x + i * pitch, 5 + j * pitch_y
                    center = (x * cos - y * sin, x * sin + y * cos, 3)
                    station = tuple(round(v, 5) for v in center)
                    assert station not in expected
                    expected[station] = (center, (half, half, size / 2))

        measured = backend.measure()
        bodies = {body.name: body for body in measured}
        assert len(bodies) == len(measured) == nx * ny * count + 1
        fixed = bodies.pop("Sentinel")
        assert fixed.closed and fixed.volume_mm3 == pytest.approx(64)
        assert fixed.minimum == pytest.approx((-2, sentinel_y - 2, 0))
        assert fixed.maximum == pytest.approx((2, sentinel_y + 2, 4))
        original = bodies["Seed"]
        assert original.minimum == pytest.approx(
            (base_x - size / 2, 5 - size / 2, 3 - size / 2)
        )
        for body in bodies.values():
            assert body.closed and body.volume_mm3 == pytest.approx(size**3)
            center = tuple(
                (lo + hi) / 2 for lo, hi in zip(body.minimum, body.maximum, strict=True)
            )
            station = tuple(round(v, 5) for v in center)
            assert station in expected, (station, values)
            target, half = expected.pop(station)
            assert center == pytest.approx(target, abs=1e-5)
            assert body.minimum == pytest.approx(
                tuple(c - h for c, h in zip(target, half, strict=True)), abs=1e-5
            )
            assert body.maximum == pytest.approx(
                tuple(c + h for c, h in zip(target, half, strict=True)), abs=1e-5
            )
        assert not expected
        for name, identity in feature_ids.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((seed, sentinel)))
        for key, unit in (
            ("nx_count", ""),
            ("pitch_mm", "mm"),
            ("outer_count", ""),
            ("sweep_deg", "deg"),
        ):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": values[key], "unit": unit},
            )
        grid = {
            "bodies": ["Seed"],
            "name": "BodyGrid",
            "dir1": [1, 0, 0],
            "count1": "nx_count",
            "spacing1": "pitch_mm",
            "alignment": "right",
            "reversed": False,
        }
        if combined:
            for key, unit in (("ny_count", ""), ("pitch_y_mm", "mm")):
                native_query(
                    backend,
                    "parameters.add",
                    {"name": key, "expression": values[key], "unit": unit},
                )
            grid.update(
                dir2=[0, 1, 0],
                count2="ny_count",
                spacing2="pitch_y_mm",
                alignment2="right",
                reversed2=False,
            )
        first = native_query(backend, "solid.pattern.rectangular", grid)
        original_members = {"Seed", *first["created_bodies"]}
        assert len(original_members) == values["nx_count"] * values["ny_count"]
        assert set(first["bodies"]) == {*original_members, "Sentinel"}
        feature_ids["BodyGrid"] = first["feature"]
        outer = native_query(
            backend,
            "solid.pattern.circular",
            {
                "features": ["BodyGrid"],
                "name": "OuterRepeat",
                "axis": "Z",
                "count": 3 if outer_quantity == "angle" else "outer_count",
                "angle": "360 deg" if outer_quantity == "count" else "sweep_deg",
                "alignment": "right",
                "reversed": False,
            },
        )
        added = set(outer["created_bodies"])
        assert len(added) == len(original_members) * (values["outer_count"] - 1)
        assert not added.intersection(original_members | {"Sentinel"})
        assert set(outer["bodies"]) == original_members | added | {"Sentinel"}
        assert set(outer["changed_bodies"]) <= original_members
        assert outer["removed_bodies"] == []
        feature_ids["OuterRepeat"] = outer["feature"]
        assert len(set(feature_ids.values())) == 2
        verify(backend)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        if combined:
            edits = [
                ("outer_count", 4),
                ("sweep_deg", 180),
                ("nx_count", 3),
                ("ny_count", 3),
                ("sweep_deg", 90),
                ("outer_count", 2),
                ("nx_count", 1),
                ("ny_count", 1),
                ("pitch_mm", 18),
                ("pitch_y_mm", 20),
                ("side_mm", 7),
                ("nx_count", 2),
                ("ny_count", 2),
                ("outer_count", 3),
                ("sweep_deg", 360),
                ("sweep_deg", -180),
                ("sweep_deg", -360),
                ("sweep_deg", 360),
            ]
        else:
            if outer_quantity == "count":
                edits = [("outer_count", 4), ("nx_count", 3), ("outer_count", 2)]
            else:
                edits = [("sweep_deg", 180), ("nx_count", 3), ("sweep_deg", 90)]
            edits += [
                ("nx_count", 1),
                ("pitch_mm", 18),
                ("side_mm", 7),
                ("nx_count", 2),
            ]
            edits.append(
                ("outer_count", 3) if outer_quantity == "count" else ("sweep_deg", 360)
            )
        for key, value in edits:
            result = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert result["errors"] == [], (key, result)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
