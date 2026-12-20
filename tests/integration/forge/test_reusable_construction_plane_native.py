"""Exercise the actual shared public plane across native sketch and mirror consumers."""

import itertools
import math

import pytest


@pytest.mark.verifies("VER-FRAME-REUSABLE-PUBLIC", id="TEST-FRAME-REUSABLE-PUBLIC")
def test_reusable_plane_public_saved_edits(
    native_case, forge_session, native_session, native_query
):
    """Given: Two sketches and a named independent reflected copy share a plane.
    When: Build one component, place a linked copy, save, reopen and edit inputs.
    Then: Native shared plane ownership and exact physical geometry persist.
    """
    source = """
from cbpf import Box, Component, Parameter, Plane, Rectangle2D, Sketch

angle_x_deg = Parameter("angle_x_deg", 30)
angle_z_deg = Parameter("angle_z_deg", 45)
elevation_mm = Parameter("elevation_mm", 7)
plane = Plane.XZ.move(x=2).move(y=3, z=elevation_mm).rotate(x=angle_x_deg).rotate(z=angle_z_deg)
equivalent = Plane.XZ.move(x=2, y=3, z=elevation_mm).rotate(x=angle_x_deg).rotate(z=angle_z_deg)
with Component("Part") as part:
    seed = Box(4, 2, 6, name="Seed").move(x=10, y=2, z=1)
    seed.copy(name="Reflected").mirror(plane)
    with Sketch("Consumer A", plane=plane) as a:
        Rectangle2D(4, 6).move(x=32, y=3)
    a.extrude(2, name="PrismA")
    with Sketch("Consumer B", plane=equivalent) as b:
        Rectangle2D(4, 6).move(x=42, y=3)
    b.extrude(2, name="PrismB")
part.copy().at(x=100, y=20, z=10, rotation=(0, 0, 90))
"""
    output, command = native_case("reusable_plane_public")
    query = native_query
    path = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="reusable_plane.py")
        assert {p.name: p.unit for p in model.parameters} == {
            "angle_x_deg": "deg",
            "angle_z_deg": "deg",
            "elevation_mm": "mm",
        }
        result = forge.execute(model)
        commands = [item.to_dict() for item in backend.last_commands]
        constructions = [
            item for item in commands if item["command"] == "construct.plane.at_angle"
        ]
        assert len(constructions) == 2
        consumers = [
            item["params"]["plane"]
            for item in commands
            if item["command"] in ("sketch.create", "solid.mirror")
        ]
        assert len(consumers) == 3 and len(set(consumers)) == 1
        plane = consumers[0]
        assert type(plane) is int
        assert query(backend, "timeline.inspect", {"feature": plane})["id"] == plane
        assert not any(
            item["command"] == "solid.move" and "angle" in item["params"]
            for item in commands
        )
        assert len(result.created_sketches) == 2
        (part,) = result.created_components
        _verify(
            backend, query, result.created_sketches, part.component, plane, 30, 45, 7
        )
        forge.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(path)})
        _verify(
            backend, query, result.created_sketches, part.component, plane, 30, 45, 7
        )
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
            _verify(
                backend,
                query,
                result.created_sketches,
                part.component,
                plane,
                ax,
                az,
                elevation,
            )
        backend.save(output / "edited.sc")


@pytest.mark.verifies(
    "VER-FRAME-REUSABLE-PUBLIC", id="TEST-FRAME-REUSABLE-OWNER-ISOLATION"
)
def test_reusable_translated_plane_independent_owners(
    native_case, forge_session, native_query
):
    """Given: Two independent definitions consuming an identical translated plane.
    When: Mirror a body in each definition, then edit the shared plane origin.
    Then: Each definition has its own native plane and exact local reflection.
    """
    source = """
from cbpf import Box, Component, Parameter, Plane
offset = Parameter("offset_mm", 3)
plane = Plane.YZ.move(x=offset)
with Component("First"):
    Box(4, 2, 6, name="Plate").move(x=8).mirror(plane)
with Component("Second") as second:
    Box(4, 2, 6, name="Plate").move(x=8).mirror(plane)
second.at(x=50)
"""
    output, command = native_case("reusable_plane_independent_owners")
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="plane_owners.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        planes = [
            item["params"]["plane"]
            for item in commands
            if item["command"] == "solid.mirror"
        ]
        assert len(planes) == 2 and len(set(planes)) == 2
        assert all(type(plane) is int for plane in planes)
        assert (
            sum(item["command"] == "construct.plane.offset" for item in commands) == 2
        )
        for offset in (3, -2, 0):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "offset_mm", "expression": offset},
            )
            assert edit["errors"] == []
            bodies = sorted(forge.measure(), key=lambda body: body.minimum[0])
            assert len(bodies) == 2
            for body, shift in zip(bodies, (0, 50), strict=True):
                x = 2 * offset - 8 + shift
                assert body.closed and body.volume_mm3 == pytest.approx(48)
                assert body.minimum == pytest.approx((x - 2, -1, -3))
                assert body.maximum == pytest.approx((x + 2, 1, 3))
        forge.save(output / "model.sc")


@pytest.mark.verifies("VER-FRAME-REUSABLE-PUBLIC", id="TEST-FRAME-REUSABLE-BOOLEAN")
def test_reusable_diagonal_named_copy_join(native_case, forge_session):
    """Given: A core and a lip overlapping one edge of the core.
    When: Reflect a named independent copy across X=Y and join both lips.
    Then: The exact union uses a native mirror and no body rotation substitute.
    """
    source = """
from cbpf import Box, Component, Plane
with Component("Corner"):
    diagonal = Plane.XZ.rotate(z=45)
    core = Box(10, 10, 4, name="Core")
    lip_y = Box(4, 2, 4, name="LipY").move(y=-5)
    lip_x = lip_y.copy(name="LipX").mirror(diagonal)
    core + lip_y + lip_x
"""
    output, command = native_case("reusable_diagonal_join")
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="diagonal_join.py"))
        commands = [item.to_dict() for item in backend.last_commands]
        names = [item["command"] for item in commands]
        assert names.count("construct.plane.at_angle") == 1
        assert names.count("solid.mirror") == 1
        assert names.count("solid.combine") == 2
        assert not any(
            item["command"] == "solid.move" and "angle" in item["params"]
            for item in commands
        )
        (body,) = forge.measure()
        assert body.closed and body.volume_mm3 == pytest.approx(432)
        assert body.minimum == pytest.approx((-6, -6, -2))
        assert body.maximum == pytest.approx((5, 5, 2))
        forge.save(output / "model.sc")


def _verify(backend, query, sketches, component, plane, ax, az, elevation):
    a, b = math.radians(ax), math.radians(az)
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
    origin = (2, 3, elevation)
    x_dir = (cb, sb, 0)
    y_dir = (sa * sb, -sa * cb, ca)
    normal = (ca * sb, -ca * cb, -sa)
    assert query(backend, "timeline.inspect", {"feature": plane})["id"] == plane
    for sketch in sketches:
        observed = query(backend, "sketch.inspect", {"sketch": sketch})["plane"]
        assert observed["origin"] == pytest.approx(origin, abs=1e-6)
        assert observed["x_dir"] == pytest.approx(x_dir, abs=1e-6)
        assert observed["y_dir"] == pytest.approx(y_dir, abs=1e-6)
    nodes = query(backend, "component.list", {})["components"]
    (node,) = [item for item in nodes if item["id"] == component]
    assert len(node["occurrences"]) == 2 and len(node["bodies"]) == 4
    seed = list(itertools.product((8, 12), (1, 3), (-2, 4)))
    reflected = []
    for p in seed:
        distance = sum((p[i] - origin[i]) * normal[i] for i in range(3))
        reflected.append(tuple(p[i] - 2 * distance * normal[i] for i in range(3)))
    groups = [seed, reflected]
    for x0 in (30, 40):
        groups.append(
            [
                tuple(
                    origin[i] + u * x_dir[i] + v * y_dir[i] + h * normal[i]
                    for i in range(3)
                )
                for u, v, h in itertools.product((x0, x0 + 4), (0, 6), (0, 2))
            ]
        )
    groups += [[(100 - y, 20 + x, 10 + z) for x, y, z in corners] for corners in groups]
    expected = []
    for corners in groups:
        axes = tuple(zip(*corners, strict=True))
        expected.append((*map(min, axes), *map(max, axes)))
    bodies = backend.measure()
    assert len(bodies) == 8
    assert all(body.closed and body.volume_mm3 == pytest.approx(48) for body in bodies)
    actual = [(*body.minimum, *body.maximum) for body in bodies]
    for bounds in expected:
        (match,) = [row for row in actual if row == pytest.approx(bounds, abs=1e-5)]
        actual.remove(match)
