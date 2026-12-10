"""Exploratory shared native construction plane witness for S128."""

import itertools
import math

import pytest


@pytest.mark.verifies("VER-SC-FRAME-REUSABLE-RAW", id="TEST-SC-FRAME-REUSABLE-RAW")
def test_native_shared_angled_offset_plane(native_case, native_session, native_query):
    """Given: A symbolic angled plane, offset, sketch and independent mirror.
    When: Save, reopen and edit angle and offset through signed values.
    Then: Both consumers retain native identities and match exact geometry.
    """
    output, command = native_case("shared_angled_offset_plane")
    query = native_query
    path = output / "model.sc"
    with native_session(output, command, role="build") as backend:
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
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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


@pytest.mark.verifies("VER-SC-FRAME-REUSABLE-OWNER", id="TEST-SC-FRAME-REUSABLE-OWNER")
def test_native_plane_owner_and_noncommuting_angles(
    native_case, native_session, native_query
):
    """Given: A translated plane in a definition with two owner-axis rotations.
    When: Mirror, extrude, place two occurrences, reopen and edit both angles.
    Then: The shared owner-local frame and physical bounds remain associative.
    """
    output, command = native_case("plane_owner_and_rotation_order")
    query = native_query
    path = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        for name, value, unit in (
            ("angle_x_deg", 30, "deg"),
            ("angle_z_deg", 45, "deg"),
            ("elevation_mm", 7, "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        owner = query(
            backend, "component.create", {"name": "Part", "parent": 0, "activate": True}
        )
        component = owner["component"]
        origin = [2, 3, "elevation_mm"]
        base = {"origin": origin, "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]}
        for name, axis, angle in (
            ("AngleX", [1, 0, 0], "angle_x_deg"),
            ("AngleZ", [0, 0, 1], "angle_z_deg"),
        ):
            base = query(
                backend,
                "construct.plane.at_angle",
                {
                    "name": name,
                    "base": base,
                    "axis": {"origin": origin, "dir": axis},
                    "angle": angle,
                },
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
        query(
            backend,
            "solid.mirror",
            {
                "bodies": ["Seed"],
                "plane": base,
                "combine": False,
                "body_name": "Reflected",
            },
        )
        sketch = query(backend, "sketch.create", {"name": "Consumer", "plane": base})[
            "sketch"
        ]
        query(
            backend,
            "sketch.line",
            {"points": [[30, 0], [34, 0], [34, 6], [30, 6]], "closed": True},
        )
        query(backend, "sketch.finish", {})
        query(
            backend,
            "solid.extrude",
            {"sketch": sketch, "distance": 2, "body_name": "Prism"},
        )
        _verify_owner(backend, query, sketch, component, 30, 45, 7, False)
        query(backend, "component.activate", {"component": 0})
        nodes = query(backend, "component.list", {})["components"]
        (node,) = [item for item in nodes if item["id"] == component]
        (occ,) = node["occurrences"]
        linked = query(backend, "occurrence.copy", {"occurrence": occ["id"]})
        query(
            backend,
            "occurrence.move",
            {
                "occurrence": linked["occurrence"],
                "capture": True,
                "move_grounded": True,
                "to_matrix": [
                    [0, -1, 0, 100],
                    [1, 0, 0, 20],
                    [0, 0, 1, 10],
                    [0, 0, 0, 1],
                ],
            },
        )
        _verify_owner(backend, query, sketch, component, 30, 45, 7, True)
        backend.save(path)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify_owner(backend, query, sketch, component, 30, 45, 7, True)
        for ax, az, elevation in ((-20, 0, 11), (0, -45, 2), (60, 30, -3)):
            for name, value in (
                ("angle_x_deg", ax),
                ("angle_z_deg", az),
                ("elevation_mm", elevation),
            ):
                change = query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
            _verify_owner(backend, query, sketch, component, ax, az, elevation, True)
        backend.save(output / "edited.sc")


def _verify_owner(backend, query, sketch, component, ax, az, elevation, linked):
    a, b = math.radians(ax), math.radians(az)
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
    origin = (2, 3, elevation)
    x_dir = (cb, sb, 0)
    y_dir = (sa * sb, -sa * cb, ca)
    normal = (ca * sb, -ca * cb, -sa)
    observed = query(backend, "sketch.inspect", {"sketch": sketch})["plane"]
    assert observed["origin"] == pytest.approx(origin, abs=1e-6)
    assert observed["x_dir"] == pytest.approx(x_dir, abs=1e-6)
    assert observed["y_dir"] == pytest.approx(y_dir, abs=1e-6)
    nodes = query(backend, "component.list", {})["components"]
    (node,) = [item for item in nodes if item["id"] == component]
    assert len(node["occurrences"]) == (2 if linked else 1)
    assert len(node["bodies"]) == 3
    seed = list(itertools.product((8, 12), (1, 3), (-2, 4)))
    reflected = []
    for p in seed:
        distance = sum((p[i] - origin[i]) * normal[i] for i in range(3))
        reflected.append(tuple(p[i] - 2 * distance * normal[i] for i in range(3)))
    prism = [
        tuple(origin[i] + u * x_dir[i] + v * y_dir[i] + h * normal[i] for i in range(3))
        for u, v, h in itertools.product((30, 34), (0, 6), (0, 2))
    ]
    groups = [seed, reflected, prism]
    if linked:
        groups += [
            [(100 - y, 20 + x, 10 + z) for x, y, z in corners] for corners in groups
        ]
    expected = []
    for corners in groups:
        axes = tuple(zip(*corners, strict=True))
        expected.append((*map(min, axes), *map(max, axes)))
    bodies = backend.measure()
    assert len(bodies) == len(expected)
    assert all(body.closed and body.volume_mm3 == pytest.approx(48) for body in bodies)
    actual = [(*body.minimum, *body.maximum) for body in bodies]
    for bounds in expected:
        (match,) = [row for row in actual if row == pytest.approx(bounds, abs=1e-5)]
        actual.remove(match)
