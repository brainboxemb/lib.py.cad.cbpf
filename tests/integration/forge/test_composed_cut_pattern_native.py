"""Public Forge integration: one composed blind cutter and four native patterns."""

import json
import math
import time

import pytest

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge

_SOURCE = """
from cbpf import Anchor, Axis, Box, Cone, Cylinder, Plane, cadmath

size_mm = 80
base_depth_mm = 3
pitch_mm = 10
lane_mm = 7.5
cut_depth_mm = cadmath.min(2, base_depth_mm - 0.7)
straight_depth_mm = cut_depth_mm - 0.5
station_count = cadmath.floor((size_mm / 2 - 5.5) / pitch_mm) - 1

body = Box(size_mm, base_depth_mm, size_mm, anchor=Anchor.BACK, name="Plate")
hole = Cylinder(
    d=3, h=straight_depth_mm, axis=Axis.Y, anchor=Anchor.FRONT
) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=straight_depth_mm)
for sign in (-1, 1):
    for axis in (Axis.X, Axis.Z):
        if axis is Axis.X:
            x, z = sign * 2 * pitch_mm, -lane_mm
            count = (station_count, 2)
            spacing = (pitch_mm, 2 * lane_mm)
            reversed_axes = (sign < 0, False)
        else:
            x, z = -lane_mm, sign * 2 * pitch_mm
            count = (2, station_count)
            spacing = (2 * lane_mm, pitch_mm)
            reversed_axes = (False, sign < 0)
        bore = hole.move(x=x, y=-base_depth_mm, z=z)
        body = body - bore
        body = body.rectangular_pattern(
            bore, count=count, spacing=spacing, plane=Plane.XZ,
            reversed=reversed_axes,
        )
"""


@pytest.mark.verifies("VER-SOLPAT-NATIVE-COMPOSED", id="TEST-SOLPAT-NATIVE-COMPOSED")
def test_composed_cut_pattern_saved_edits(native_case, native_session, native_query):
    """Given: The consumer's reusable cylinder/frustum cutter and four grids.
    When: Apply and pattern it; reopen and edit 80/60/100/80 dimensions.
    Then: One closed plate has the exact repeated cylindrical and flat-floor
          tapered bores, with no tool bodies or Python-expanded patterns.
    """
    output, command = native_case("composed_cut_pattern")
    query = native_query
    forge = Forge()
    model = forge.load_model(_SOURCE, filename="composed_cut_pattern.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Plate",)
            commands = [item.to_dict() for item in backend.last_commands]
            geometry = [
                item for item in commands if item["command"].startswith("solid.")
            ]
            assert [item["command"] for item in geometry] == ["solid.box"] + [
                "solid.cylinder",
                "solid.cone",
                "solid.pattern.rectangular",
            ] * 4
            names = []
            for index in range(4):
                cylinder, cone, pattern = geometry[1 + 3 * index : 4 + 3 * index]
                for cut in (cylinder, cone):
                    assert cut["params"]["operation"] == "cut"
                    assert cut["params"]["targets"] == ["Plate"]
                params = pattern["params"]
                assert len(params["features"]) == 2
                names.extend(params["features"])
                assert "bodies" not in params
                assert (params["reversed"], params["reversed2"]) == (
                    (True, False),
                    (False, True),
                    (False, False),
                    (False, False),
                )[index]
                count_key = "count1" if index % 2 == 0 else "count2"
                pitch_key = "spacing1" if index % 2 == 0 else "spacing2"
                assert "size_mm" in params[count_key]
                assert "pitch_mm" in params[count_key]
                assert params[pitch_key] == "pitch_mm"
            assert len(names) == len(set(names)) == 8
            # The eight immediate mutation replies own the pattern names.
            # Check the real MCP trace, not just translated geometry commands.
            requests = [
                event["request"]["params"]["arguments"]
                for event in backend.trace
                if event.get("request", {}).get("method") == "tools/call"
            ]
            assert not any(
                request["command"] == "timeline.inspect" for request in requests
            )
            _verify(backend, query, 80, 3, 10, 7.5)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    states = ((60, 2.4, 10, 7.5), (100, 3.2, 11, 8), (80, 3, 10, 7.5))
    names = ("size_mm", "base_depth_mm", "pitch_mm", "lane_mm")
    rows = ["mode state seconds recomputed restored"]
    for mode in ("sequential", "batched"):
        trace = (
            "reopen-session.json" if mode == "sequential" else "batch-reopen-session.json"
        )
        with native_session(output, command, trace) as backend:
            query(backend, "doc.open", {"path": str(output / "model.sc")})
            _verify(backend, query, 80, 3, 10, 7.5)
            for index, state in enumerate(states):
                changes = dict(zip(names, state, strict=True))
                started = time.perf_counter()
                replies = []
                if mode == "sequential":
                    for name, value in changes.items():
                        change = query(
                            backend,
                            "parameters.change",
                            {"name": name, "expression": value},
                        )
                        assert change["errors"] == [], (name, change)
                        replies.append(change)
                else:
                    change = query(
                        backend, "parameters.change", {"changes": changes}
                    )
                    assert change["errors"] == [], change
                    assert change["changed"] == pytest.approx(changes)
                    replies.append(change)
                elapsed = time.perf_counter() - started
                recomputed = sum(reply["recomputed"] for reply in replies)
                restored = sum(reply["restored"] for reply in replies)
                rows.append(f"{mode} {index} {elapsed:.6f} {recomputed} {restored}")
                _verify(backend, query, *state)
            name = "edited.sc" if mode == "sequential" else "batched.sc"
            backend.save(output / name)
    (output / "batch-edit-pilot.txt").write_text("\n".join(rows) + "\n")


def _verify(backend, query, size, depth, pitch, lane):
    (body,) = backend.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-size / 2, -depth, -size / 2))
    assert body.maximum == pytest.approx((size / 2, 0, size / 2))
    count = math.floor((size / 2 - 5.5) / pitch) - 1
    cut_depth = min(2, depth - 0.7)
    straight = cut_depth - 0.5
    cylinder = math.pi * 1.5**2 * straight
    frustum = math.pi * 0.5 * (1.5**2 + 1.5 + 1) / 3
    assert body.volume_mm3 == pytest.approx(
        size**2 * depth - 8 * count * (cylinder + frustum), abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    cylinders = [face["cylinder"] for face in faces if face.get("cylinder")]
    centers = {
        (round(cyl["origin"][0], 6), round(cyl["origin"][2], 6))
        for cyl in cylinders
        if cyl["radius"] == pytest.approx(1.5)
    }
    expected = set()
    for sign in (-1, 1):
        for station in range(count):
            for side in (-lane, lane):
                distance = sign * (2 + station) * pitch
                expected.update(((distance, side), (side, distance)))
    assert len(cylinders) == 8 * count and centers == expected
    cones = [face["cone"] for face in faces if face.get("cone")]
    assert len(cones) == 8 * count
    assert all(
        abs(cone["axis"][1]) == pytest.approx(1)
        and cone["half_angle_deg"] == pytest.approx(45)
        for cone in cones
    )
    assert {
        (round(cone["apex"][0], 6), round(cone["apex"][2], 6)) for cone in cones
    } == expected
    floors = [
        face
        for face in faces
        if face.get("plane_normal")
        and abs(face["plane_normal"][1]) == pytest.approx(1)
        and face["area"] == pytest.approx(math.pi)
    ]
    assert len(floors) == 8 * count
    assert all(face["point"][1] == pytest.approx(-depth + cut_depth) for face in floors)
