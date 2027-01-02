"""Measure a diagonal feature group after a revolved bore pattern."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces


@pytest.mark.verifies("VER-SOLPAT-COMBINED-WORKTOP", id="TEST-SOLPAT-COMBINED-WORKTOP")
def test_combined_worktop_saved_geometry(native_case, forge_session, native_query):
    """Given: A corner-beveled component with four revolved lead-in bores.
    When: Cut, chamfer, pattern and mirror one diagonal slot, then edit parameters.
    Then: Both linked placements retain exact openings, bevels and stock geometry.
    """
    source = """
from math import sqrt
from cbpf import (
    Anchor, Axis, Box, Close, Component, Edges, Faces, Left, LineBy,
    Parameter, Path2D, Plane, Right, Sketch, SlotCenterToCenter2D,
    Start, Up, Vector, feature,
)

thickness = Parameter("thickness_mm", 10)
pitch = Parameter("pitch_mm", 25)
bevel = Parameter("bevel_mm", 0.5)

with Component("Worktop") as part:
    board = Box(220, 180, thickness, anchor=Anchor.BOTTOM, name="Plate")
    board = board.chamfer(4, edges=Edges.VERTICAL)
    with Sketch("Bore section", plane=Plane.XZ.move(x=-95, y=-30)) as profile:
        Path2D([
            Start(0, 0), Right(3), Up(thickness - bevel),
            LineBy(bevel, bevel), Left(3 + bevel), Close(),
        ])
    bore = profile.revolve(axis=Axis.Z)
    board = board - bore
    board = board.rectangular_pattern(
        bore, count=(2, 2), spacing=(190, 60), alignment="start",
    )
    with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
        SlotCenterToCenter2D((0, 0), (20 / sqrt(2), 20 / sqrt(2)), 8).move(
            x=pitch, y=pitch,
        )
    tool = slot.extrude(through_all=True)
    with feature("ClampSlot"):
        cut = board - tool
    finished = cut.chamfer(
        bevel, edges=Edges.from_operation("ClampSlot", faces=(Faces.TOP,)),
    )
    pair = finished.linear_pattern(
        [tool, finished], count=2, spacing=2 * sqrt(2) * pitch - 20,
        direction=Vector(1, 1, 0),
    )
    upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
    board = upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
part.copy().at(x=300, y=50, rotation=(0, 0, 90))
"""
    output, command = native_case("combined_worktop")
    values = {"thickness_mm": 10, "pitch_mm": 25, "bevel_mm": 0.5}
    design = output / "model.sc"
    with forge_session(output, command, role="build") as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="combined_worktop.py"))
        (part,) = result.created_components
        (linked,) = result.created_occurrences
        assert linked.component == part.component
        assert len(part.bodies) == 1
        _verify_history(backend, native_query)
        _verify_geometry(forge, backend, native_query, part, linked, values)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_geometry(forge, backend, native_query, part, linked, values)
        for name, value in (
            ("pitch_mm", 24),
            ("thickness_mm", 12),
            ("bevel_mm", 0.7),
            ("bevel_mm", 0.5),
            ("thickness_mm", 10),
            ("pitch_mm", 25),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_geometry(forge, backend, native_query, part, linked, values)
            if value == 0.7:
                edited = output / "edited.sc"
                forge.save(edited)
                native_query(backend, "doc.open", {"path": str(edited)})
                _verify_geometry(forge, backend, native_query, part, linked, values)


def _verify_history(backend, query):
    commands = [item.to_dict() for item in backend.last_commands]
    solid = [item for item in commands if item["command"].startswith("solid.")]
    expected = [
        "solid.box",
        "solid.chamfer",
        "solid.revolve",
        "solid.pattern.rectangular",
        "solid.extrude",
        "solid.chamfer",
        "solid.pattern.rectangular",
        "solid.mirror",
        "solid.mirror",
    ]
    assert [item["command"] for item in solid] == expected
    assert solid[2]["params"]["operation"] == "cut"
    assert solid[4]["params"]["operation"] == "cut"
    assert solid[4]["params"]["through_all"] is True
    assert len(solid[5]["params"]["edges"]) == 4
    requests = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        in expected
    ]
    names = []
    for request in requests:
        (response,) = [
            row["response"]
            for row in backend.trace
            if row.get("response", {}).get("id") == request["id"]
        ]
        identity = backend._payload(response["result"])["feature"]
        names.append(query(backend, "timeline.inspect", {"feature": identity})["name"])
    assert len(names) == len(expected) == len(set(names))
    for index, sources in (
        (3, [2]),
        (6, [4, 5]),
        (7, [4, 5, 6]),
        (8, [4, 5, 6, 7]),
    ):
        params = solid[index]["params"]
        assert "bodies" not in params
        assert params["features"] == [names[i] for i in sources]


def _verify_geometry(forge, backend, query, part, linked, values):
    t, p, c = (values[key] for key in ("thickness_mm", "pitch_mm", "bevel_mm"))
    volume = (
        (220 * 180 - 2 * 4**2 - 4 * math.pi * 3**2 - 8 * (2 * 4 * 20 + math.pi * 4**2))
        * t
        - 4 * math.pi * c**2 * (3 + c / 3)
        - 8 * c**2 * (20 + math.pi * (4 + c / 3))
    )
    first, second = sorted(forge.measure(), key=lambda item: item.minimum[0])
    for body, minimum, maximum in (
        (first, (-110, -90, 0), (110, 90, t)),
        (second, (210, -60, 0), (390, 160, t)),
    ):
        assert body.closed
        assert body.minimum == pytest.approx(minimum, abs=1e-6)
        assert body.maximum == pytest.approx(maximum, abs=1e-6)
        assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
    node = next(
        item
        for item in query(backend, "component.list", {})["components"]
        if item["id"] == part.component
    )
    assert node["bodies"] == list(part.bodies)
    poses = {item["id"]: item["transform"] for item in node["occurrences"]}
    assert set(poses) == {part.occurrence, linked.occurrence}
    for actual, expected in zip(
        poses[linked.occurrence],
        ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 1, 0), (300, 50, 0, 1)),
        strict=True,
    ):
        assert actual == pytest.approx(expected, abs=1e-9)

    bore_stations = {(x, y) for x in (-95, 95) for y in (-30, 30)}
    delta = 20 / math.sqrt(2)
    slots = [
        ((sx * a, sy * a), (sx * b, sy * b))
        for sx in (-1, 1)
        for sy in (-1, 1)
        for a, b in ((p, p + delta), (3 * p - delta, 3 * p))
    ]
    cap_stations = {
        tuple(round(v, 6) for v in point) for pair in slots for point in pair
    }
    faces = query(backend, "model.faces", {"body": part.bodies[0]})["faces"]
    edges = query(backend, "model.edges", {"body": part.bodies[0]})["edges"]
    cylinders = [face for face in faces if face.get("cylinder")]
    cones = [face for face in faces if face.get("cone")]
    assert len(cylinders) == len(cones) == 20
    names = {face["name"] for face in faces}
    (bottom,) = [
        face["name"]
        for face in faces
        if face.get("plane_normal") == pytest.approx([0, 0, -1], abs=1e-9)
    ]
    (top,) = [
        face["name"]
        for face in faces
        if face.get("plane_normal") == pytest.approx([0, 0, 1], abs=1e-9)
    ]
    for radius, stations, angle in (
        (3, bore_stations, 2 * math.pi),
        (4, cap_stations, math.pi),
    ):
        walls = [
            face
            for face in cylinders
            if face["cylinder"]["radius"] == pytest.approx(radius)
        ]
        assert len(walls) == len(stations)
        assert {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2]) for face in walls
        } == stations
        for wall in walls:
            assert wall["area"] == pytest.approx(angle * radius * (t - c))
            (rim,) = [
                edge
                for edge in edges
                if adjacent_faces(edge["name"], names) == {wall["name"], bottom}
            ]
            assert rim["length"] == pytest.approx(angle * radius)
            (cone,) = [
                face
                for face in cones
                if face["cone"]["apex"][:2]
                == pytest.approx(wall["cylinder"]["origin"][:2], abs=1e-6)
            ]
            assert cone["area"] == pytest.approx(
                angle * (radius + c / 2) * c * math.sqrt(2)
            )
            (mouth,) = [
                edge
                for edge in edges
                if adjacent_faces(edge["name"], names) == {cone["name"], top}
            ]
            assert mouth["length"] == pytest.approx(angle * (radius + c))
    slopes = [
        face
        for face in faces
        if face.get("plane_normal")
        and abs(face["plane_normal"][2]) == pytest.approx(1 / math.sqrt(2))
    ]
    assert len(slopes) == 16
    assert all(face["area"] == pytest.approx(20 * c * math.sqrt(2)) for face in slopes)

    # Independently sample both straight sides and both cap ends of each slot.
    samples = [(x + 3 + c / 2, y) for x, y in bore_stations]
    for a, b in slots:
        ux, uy = ((b[i] - a[i]) / 20 for i in (0, 1))
        mx, my = ((a[i] + b[i]) / 2 for i in (0, 1))
        d = 4 + c / 2
        samples.extend(
            [
                (a[0] - d * ux, a[1] - d * uy),
                (b[0] + d * ux, b[1] + d * uy),
                (mx - d * uy, my + d * ux),
                (mx + d * uy, my - d * ux),
            ]
        )
    points = samples + [(300 - y, 50 + x) for x, y in samples]
    hits = query(
        backend,
        "view.pick",
        {
            "rays": [{"origin": [x, y, t + 5], "dir": [0, 0, -1]} for x, y in points],
            "clouds": False,
        },
    )["hits"]
    assert len(hits) == len(points) and all(hits)
    for hit, (x, y) in zip(hits, points, strict=True):
        assert hit["point"] == pytest.approx((x, y, t - c / 2), abs=1e-5)
