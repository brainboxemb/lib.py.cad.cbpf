"""Exploratory shared native construction plane witness for S128."""

import itertools
import math

import pytest


def test_native_shared_angled_offset_plane(native_case, native_session, native_query):
    """Given: A symbolic angled plane, offset, sketch and independent mirror.
    When: Save, reopen and edit angle and offset through signed values.
    Then: Both consumers retain native identities and match exact geometry.
    """
    output, command = native_case("shared_angled_offset_plane")
    query = native_query
    path = output / "model.sc"
    with native_session(output, command) as backend:
        for name, value, unit in (
            ("angle_deg", 45, "deg"),
            ("offset_mm", 3, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        rotated = query(
            backend,
            "construct.plane.at_angle",
            {
                "name": "Angled",
                "base": {
                    "origin": [0, 0, 0],
                    "x_dir": [1, 0, 0],
                    "y_dir": [0, 0, 1],
                },
                "axis": {"origin": [0, 0, 0], "dir": [0, 0, 1]},
                "angle": "angle_deg",
            },
        )["feature"]
        plane = query(
            backend,
            "construct.plane.offset",
            {"base": rotated, "offset": "offset_mm", "name": "Shared"},
        )["feature"]
        query(
            backend,
            "solid.box",
            {
                "length": 4,
                "width": 2,
                "height": 6,
                "corner": [8, 1, -2],
                "body_name": "Seed",
            },
        )
        mirror = query(
            backend,
            "solid.mirror",
            {
                "bodies": ["Seed"],
                "plane": plane,
                "combine": False,
                "body_name": "Reflected",
            },
        )
        assert mirror["created_bodies"] == ["Reflected"]
        sketch = query(
            backend,
            "sketch.create",
            {"name": "Plane consumer", "plane": plane},
        )["sketch"]
        query(
            backend,
            "sketch.line",
            {"points": [[30, 0], [34, 0], [34, 6], [30, 6]], "closed": True},
        )
        query(backend, "sketch.finish", {})
        query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": 2,
                "operation": "new",
                "body_name": "Prism",
            },
        )
        _verify(backend, query, sketch, plane, 45, 3)
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify(backend, query, sketch, plane, 45, 3)
        for angle, offset in ((-45, 3), (0, 3), (30, -5), (45, 0)):
            for name, value in (("angle_deg", angle), ("offset_mm", offset)):
                changed = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _verify(backend, query, sketch, plane, angle, offset)
        backend.save(output / "edited.sc")


def _verify(backend, query, sketch, plane, angle, offset):
    c = math.cos(math.radians(angle))
    s = math.sin(math.radians(angle))
    x_dir = (c, s, 0)
    y_dir = (0, 0, 1)
    normal = (s, -c, 0)
    origin = tuple(offset * n for n in normal)
    observed = query(backend, "sketch.inspect", {"sketch": sketch})["world_plane"]
    assert observed["origin"] == pytest.approx(origin, abs=1e-6)
    assert observed["x_dir"] == pytest.approx(x_dir, abs=1e-6)
    assert observed["y_dir"] == pytest.approx(y_dir, abs=1e-6)
    assert query(backend, "timeline.inspect", {"feature": plane})["id"] == plane
    bodies = {body.name: body for body in backend.measure()}
    assert set(bodies) == {"Seed", "Reflected", "Prism"}
    assert all(body.closed for body in bodies.values())
    assert all(body.volume_mm3 == pytest.approx(48) for body in bodies.values())
    assert bodies["Seed"].minimum == pytest.approx((8, 1, -2))
    assert bodies["Seed"].maximum == pytest.approx((12, 3, 4))
    reflected = []
    for x, y, z in itertools.product((8, 12), (1, 3), (-2, 4)):
        distance = x * s - y * c - offset
        reflected.append((x - 2 * distance * s, y + 2 * distance * c, z))
    prism = [
        ((offset + h) * s + x * c, -(offset + h) * c + x * s, y)
        for x, y, h in itertools.product((30, 34), (0, 6), (0, 2))
    ]
    for name, corners in (("Reflected", reflected), ("Prism", prism)):
        axes = tuple(zip(*corners, strict=True))
        assert bodies[name].minimum == pytest.approx(tuple(map(min, axes)), abs=1e-5)
        assert bodies[name].maximum == pytest.approx(tuple(map(max, axes)), abs=1e-5)
