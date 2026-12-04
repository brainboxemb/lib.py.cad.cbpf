"""Public Forge integration: one composed blind cutter and one native pattern."""

import json
import math

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_SOURCE = """
from forge import Anchor, Axis, Box, Cone, Cylinder, Plane

base_depth_mm = 5
straight_mm = 1.5
columns_count = 3
pitch_mm = 20

body = Box(100, 2 * base_depth_mm, 40, name="Plate")
hole = Cylinder(
    d=3, h=straight_mm, axis=Axis.Y, anchor=Anchor.FRONT
) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=straight_mm)
bore = hole.move(x=-30, y=-base_depth_mm, z=-10)
body = body - bore
body = body.rectangular_pattern(
    bore, count=(columns_count, 2), spacing=(pitch_mm, 20), plane=Plane.XZ
)
"""


def test_composed_cut_pattern_saved_edits(native_case, native_session, native_query):
    """Given: A reusable cylinder plus truncated cone, moved into a plate.
    When: Apply and pattern the exact cutter; reopen and edit dimensions.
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
            cuts = [
                item
                for item in commands
                if item["command"] in ("solid.cylinder", "solid.cone")
            ]
            assert [item["command"] for item in cuts] == [
                "solid.cylinder",
                "solid.cone",
            ]
            assert all(
                item["params"]["operation"] == "cut"
                and item["params"]["targets"] == ["Plate"]
                for item in cuts
            )
            assert not any(
                item["command"] in ("solid.combine", "solid.move")
                for item in commands
            )
            (pattern,) = [
                item
                for item in commands
                if item["command"] == "solid.pattern.rectangular"
            ]
            names = pattern["params"]["features"]
            assert len(names) == len(set(names)) == 2
            assert "bodies" not in pattern["params"]
            assert pattern["params"]["count1"] == "columns_count"
            assert pattern["params"]["spacing1"] == "pitch_mm"
            _verify(backend, query, 3, 20, 1.5, 5)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))

    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, query, 3, 20, 1.5, 5)
        for count, pitch, straight, depth in (
            (2, 18, 1, 6),
            (4, 17, 2, 4),
            (3, 20, 1.5, 5),
        ):
            for name, value in (
                ("columns_count", count),
                ("pitch_mm", pitch),
                ("straight_mm", straight),
                ("base_depth_mm", depth),
            ):
                change = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
            _verify(backend, query, count, pitch, straight, depth)
        backend.save(output / "edited.sc")


def _verify(backend, query, count, pitch, straight, depth):
    (body,) = backend.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-50, -depth, -20))
    assert body.maximum == pytest.approx((50, depth, 20))
    cylinder = math.pi * 1.5**2 * straight
    frustum = math.pi * 0.5 * (1.5**2 + 1.5 + 1) / 3
    assert body.volume_mm3 == pytest.approx(
        8000 * depth - count * 2 * (cylinder + frustum), abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    cylinders = [face["cylinder"] for face in faces if face.get("cylinder")]
    centers = {
        (round(cyl["origin"][0], 6), round(cyl["origin"][2], 6))
        for cyl in cylinders
        if cyl["radius"] == pytest.approx(1.5)
    }
    expected = {
        (-30 + col * pitch, -10 + row * 20)
        for col in range(count)
        for row in range(2)
    }
    assert len(cylinders) == 2 * count and centers == expected
    cones = [face["cone"] for face in faces if face.get("cone")]
    assert len(cones) == 2 * count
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
    assert len(floors) == 2 * count
    assert all(
        face["point"][1] == pytest.approx(-depth + straight + 0.5) for face in floors
    )
