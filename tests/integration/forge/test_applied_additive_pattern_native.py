"""Public applied additive patterns retain one exact editable native join."""

import math

import pytest

from cbpf import Face, Faces, ForgeError

_BASE = """
from cbpf import Anchor, Box, Circle2D, Cylinder, Faces, Rectangle2D, Sketch

height_mm = 4
pitch_x_mm = 40
pitch_y_mm = 20

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM, name="Plate")
"""
_TRAY = """
from cbpf import Anchor, Box, Circle2D, Edges, Faces, Rectangle2D, Sketch

height_mm = 4
pitch_x_mm = 58
pitch_y_mm = 49
wall_mm = 2

plate = Box(95, 66, 24, anchor=Anchor.BOTTOM, name="Tray")
plate = plate.fillet(5, edges=Edges.VERTICAL)
plate = plate.shell(wall_mm, open=Faces.TOP)
"""
_SEEDS = {
    "cylinder": """
post = Cylinder(d=6, h=height_mm, anchor=Anchor.BOTTOM).move(-20, -10, 2)
""",
    "extrude": """
with Sketch("Seed", plane=plate.face(Faces.TOP)) as sketch:
    Rectangle2D(6, 4).move(-20, -10)
post = sketch.extrude(height_mm)
""",
    "annulus": """
with Sketch("Seed", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(-20, -10)
    Circle2D(d=2.5).move(-20, -10)
post = sketch.extrude(height_mm)
""",
    "tray-annulus": """
with Sketch("Seed", plane=plate.face(Faces.INNER_BOTTOM)) as sketch:
    Circle2D(d=6).move(-39, -24.5)
    Circle2D(d=2.5).move(-39, -24.5)
post = sketch.extrude(height_mm)
""",
}
_PATTERN = """
plate = plate + post
plate = plate.rectangular_pattern(
    post, count=(2, 2), spacing=(pitch_x_mm, pitch_y_mm)
)
"""


@pytest.mark.verifies("VER-SOLPAT-NATIVE-ADDITIVE", id="TEST-SOLPAT-NATIVE-ADDITIVE")
@pytest.mark.parametrize("kind", ["cylinder", "extrude", "annulus", "tray-annulus"])
def test_applied_additive_pattern_native(
    kind, native_case, native_query, forge_session
):
    """Given: A direct additive seed selected by its authored operand.
    When: Execute its rectangular pattern, reopen and independently edit dimensions.
    Then: Retain one closed receiver, exact feature history and four stations.
    """
    output, command = native_case(f"applied_additive_{kind}")
    seed_command = "solid.cylinder" if kind == "cylinder" else "solid.extrude"
    design = output / "model.sc"
    tray = kind == "tray-annulus"
    name = "Tray" if tray else "Plate"
    px, py = (58, 49) if tray else (40, 20)
    source = _TRAY if tray else _BASE
    with forge_session(output, command, "initial-session.json", role="build") as (
        forge,
        backend,
    ):
        model = forge.load_model(
            source + _SEEDS[kind] + _PATTERN, filename=f"additive_{kind}.py"
        )
        assert len(model.objects) == 1
        result = forge.execute(model)
        assert result.created_bodies == (name,)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [item for item in commands if item["command"] == seed_command]
        assert seed["params"]["operation"] == "join"
        assert seed["params"]["targets"] == [name]
        (pattern,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        assert not any(
            row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
            == "timeline.inspect"
            for row in backend.trace
        )
        observed = native_query(
            backend, "timeline.inspect", {"feature": _feature(backend, seed_command)}
        )
        assert pattern["params"]["features"] == [observed["name"]]
        assert "bodies" not in pattern["params"]
        assert not any(item["command"] == "solid.combine" for item in commands)
        _verify(forge, backend, native_query, kind, 4, px, py)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        fresh,
        reopened,
    ):
        native_query(reopened, "doc.open", {"path": str(design.resolve())})
        _verify(fresh, reopened, native_query, kind, 4, px, py)
        edits = [
            ("height_mm", 5, (5, px, py, 2)),
            ("pitch_x_mm", px - 2, (5, px - 2, py, 2)),
            ("pitch_y_mm", py - 2, (5, px - 2, py - 2, 2)),
        ]
        if tray:
            edits.extend(
                [
                    ("wall_mm", 3, (5, px - 2, py - 2, 3)),
                    ("wall_mm", 2, (5, px - 2, py - 2, 2)),
                ]
            )
        edits.extend(
            [
                ("height_mm", 4, (4, px - 2, py - 2, 2)),
                ("pitch_x_mm", px, (4, px, py - 2, 2)),
                ("pitch_y_mm", py, (4, px, py, 2)),
            ]
        )
        for name, value, expected in edits:
            change = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == [], (name, change)
            _verify(fresh, reopened, native_query, kind, *expected)
        fresh.save(output / "restored.sc")


def _feature(backend, command):
    (request,) = [
        row["request"]
        for row in backend.trace
        if row.get("request", {}).get("params", {}).get("arguments", {}).get("command")
        == command
    ]
    (response,) = [
        row["response"]
        for row in backend.trace
        if row.get("response", {}).get("id") == request["id"]
    ]
    identity = backend._payload(response["result"])["feature"]
    assert type(identity) is int and identity >= 0
    return identity


def _verify(forge, backend, query, kind, height, px, py, wall=2, port=False):
    (body,) = forge.measure()
    assert body.closed
    tray = kind == "tray-annulus"
    annulus = kind in ("annulus", "tray-annulus")
    if tray:
        assert body.name == "Tray"
        assert body.minimum == pytest.approx((-47.5, -33, 0))
        assert body.maximum == pytest.approx((47.5, 33, 24))
        outer = 95 * 66 - (4 - math.pi) * 25
        inner = (95 - 2 * wall) * (66 - 2 * wall) - (4 - math.pi) * (5 - wall) ** 2
        base_volume = 24 * outer - (24 - wall) * inner
        if port:
            base_volume -= 40 * wall
            sketch = query(backend, "sketch.inspect", {"sketch": "Port"})
            assert sketch["plane"]["origin"][1] == pytest.approx(-33)
        x0, y0 = -39, -24.5
    else:
        assert body.name == "Plate"
        assert body.minimum == pytest.approx((-50, -30, 0))
        assert body.maximum == pytest.approx((50, 30, 2 + height))
        base_volume = 12000
        x0, y0 = -20, -10
    area = (
        math.pi * (9 - 1.25**2)
        if annulus
        else math.pi * 9
        if kind == "cylinder"
        else 24
    )
    assert body.volume_mm3 == pytest.approx(
        base_volume + 4 * area * height, abs=1e-4, rel=0
    )
    offsets = (0, 2, 4) if annulus else (0, 4)
    heights = [wall, wall + height, wall] if annulus else [wall + height, wall]
    points = [
        (x0 + i * px + offset, y0 + j * py)
        for i in range(2)
        for j in range(2)
        for offset in offsets
    ]
    hits = query(
        backend,
        "view.pick",
        {
            "bodies": [body.name],
            "clouds": False,
            "rays": [{"origin": [x, y, 34], "dir": [0, 0, -1]} for x, y in points],
        },
    )["hits"]
    assert len(hits) == len(points)
    assert [hit["point"][2] for hit in hits] == pytest.approx(heights * 4)


@pytest.mark.verifies("VER-SHELL-ADDITIVE-LINEAGE", id="TEST-SHELL-ADDITIVE-LINEAGE")
def test_shell_face_after_applied_additive_pattern(
    native_case, native_query, forge_session
):
    """Given: A rounded tray with four attached annular posts.
    When: Cut a rectangular port using the surviving exact outer-front face.
    Then: Preserve the post geometry and native editable shell/port dependency.
    """
    source = (
        _TRAY
        + _SEEDS["tray-annulus"]
        + _PATTERN
        + """
with Sketch("Port", plane=plate.face(Faces.OUTER_FRONT)) as port:
    Rectangle2D(10, 4).move(x=-31.3, y=9.5)
plate = plate - port.extrude(-wall_mm)
"""
    )
    output, command = native_case("shell_face_after_additive_pattern")
    design = output / "model.sc"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_model(source, filename="tray_port.py")
        result = forge.execute(model)
        assert result.created_bodies == ("Tray",)
        commands = [item.to_dict() for item in backend.last_commands]
        cuts = [
            item
            for item in commands
            if item["command"] == "solid.extrude"
            and item["params"]["operation"] == "cut"
        ]
        assert len(cuts) == 1
        assert cuts[0]["params"]["targets"] == ["Tray"]
        owner = model.objects[0]
        for selector, axis, coordinate in (
            (Faces.OUTER_FRONT, 1, -33),
            (Faces.OUTER_RIGHT, 0, 47.5),
            (Faces.OUTER_BOTTOM, 2, 0),
            (Faces.RIM_TOP, 2, 24),
        ):
            face = backend._solid_executor.topology.resolve_face(
                Face(owner, selector), "Tray"
            )
            assert face.exact and face.name
            assert face.point[axis] == pytest.approx(coordinate)
        with pytest.raises(ForgeError) as caught:
            backend._solid_executor.topology.resolve_face(
                Face(owner, Faces.INNER_BOTTOM), "Tray"
            )
        assert caught.value.code == "AMBIGUOUS_FACE"
        _verify(forge, backend, native_query, "tray-annulus", 4, 58, 49, port=True)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json") as (fresh, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify(fresh, backend, native_query, "tray-annulus", 4, 58, 49, port=True)
        for name, value, expected in (
            ("wall_mm", 3, (4, 58, 49, 3)),
            ("height_mm", 5, (5, 58, 49, 3)),
            ("pitch_x_mm", 56, (5, 56, 49, 3)),
            ("pitch_x_mm", 58, (5, 58, 49, 3)),
            ("height_mm", 4, (4, 58, 49, 3)),
            ("wall_mm", 2, (4, 58, 49, 2)),
        ):
            change = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert change["errors"] == []
            _verify(fresh, backend, native_query, "tray-annulus", *expected, port=True)
        fresh.save(output / "restored.sc")


@pytest.mark.verifies(
    "VER-SOLPAT-ADDITIVE-ROW-EDIT", id="TEST-SOLPAT-ADDITIVE-ROW-EDIT"
)
@pytest.mark.parametrize("kind", ["box", "cylinder", "key", "rounded-key", "combine"])
def test_applied_additive_row_saved_edits(
    kind, native_case, native_query, forge_session
):
    """Given: A direct join or a consumed extrusion tool on one plate.
    When: Repeat the join in a row and edit the saved count and spacing.
    Then: Keep the exact joined feature and independently measured material.
    """
    source = (
        _BASE
        + """
from cbpf import Axis, Close, LineTo, Path2D, Plane, Start

copies_count = 3
pitch_mm = 15
length_mm = 6
"""
    )
    if kind == "box":
        source += """
post = Box(4, 4, height_mm, anchor=Anchor.BOTTOM).move(-20, -10, 2)
"""
        command_name = "solid.box"
        volume_per_length = 16
        center_x = -20
    elif kind == "cylinder":
        source += _SEEDS["cylinder"]
        command_name = "solid.cylinder"
        volume_per_length = math.pi * 9
        center_x = -20
    else:
        radius = ", radius=1" if kind == "rounded-key" else ""
        source += f"""
with Sketch("Key", plane=Plane.YZ, offset=-20) as sketch:
    Path2D([
        Start(-12, 2), LineTo(-8, 2), LineTo(-8, 6),
        LineTo(-12, 6{radius}), Close(),
    ])
post = sketch.extrude(length_mm)
"""
        if kind == "combine":
            source += "post = post.move(x=1)\n"
        command_name = "solid.combine" if kind == "combine" else "solid.extrude"
        volume_per_length = 16 - (1 - math.pi / 4) if radius else 16
        center_x = -16 if kind == "combine" else -17
    source += """
plate = plate + post
plate = plate.linear_pattern(
    post, count=copies_count, spacing=pitch_mm, direction=Axis.X
)
"""
    output, command = native_case(f"applied_additive_row_{kind}")
    design = output / "model.sc"

    def verify(forge, backend, count, pitch):
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        length = 4 if kind in {"box", "cylinder"} else 6
        assert body.volume_mm3 == pytest.approx(
            12000 + count * volume_per_length * length, abs=1e-4, rel=0
        )
        assert body.minimum == pytest.approx((-50, -30, 0))
        assert body.maximum == pytest.approx((50, 30, 6))
        xs = [center_x + i * pitch for i in range(count)]
        xs.append(center_x + count * pitch)
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": [body.name],
                "clouds": False,
                "rays": [{"origin": [x, -10, 10], "dir": [0, 0, -1]} for x in xs],
            },
        )["hits"]
        assert [hit["point"][2] for hit in hits] == pytest.approx([6] * count + [2])

    with forge_session(output, command, "initial-session.json", role="build") as (
        forge,
        backend,
    ):
        model = forge.load_model(source, filename=f"additive_row_{kind}.py")
        assert forge.execute(model).created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [
            item
            for item in commands
            if item["command"] == command_name and item["params"]["operation"] == "join"
        ]
        if kind == "combine":
            assert seed["params"]["target"] == "Plate"
            assert seed["params"]["keep_tools"] is False
        else:
            assert seed["params"]["targets"] == ["Plate"]
        (pattern,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        if kind != "box":
            observed = native_query(
                backend,
                "timeline.inspect",
                {"feature": _feature(backend, command_name)},
            )
            assert pattern["params"]["features"] == [observed["name"]]
        assert sum(item["command"] == "solid.combine" for item in commands) == (
            1 if kind == "combine" else 0
        )
        verify(forge, backend, 3, 15)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design.resolve())})
        verify(forge, backend, 3, 15)
        for parameter, value, count, pitch in (
            ("copies_count", 2, 2, 15),
            ("pitch_mm", 12, 2, 12),
            ("copies_count", 3, 3, 12),
            ("pitch_mm", 15, 3, 15),
        ):
            change = native_query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert change["errors"] == []
            verify(forge, backend, count, pitch)
        forge.save(output / "restored.sc")


@pytest.mark.verifies(
    "VER-SOLPAT-ADDITIVE-MODES-EDIT", id="TEST-SOLPAT-ADDITIVE-MODES-EDIT"
)
@pytest.mark.parametrize("mode", ["rectangular", "circular", "path"])
def test_applied_additive_modes_saved_edits(
    mode, native_case, native_query, forge_session
):
    """Given: A direct cylindrical join on a plate.
    When: Repeat in a grid, around an axis or along a turning path.
    Then: Preserve the selected feature and measured stations after saved edits.
    """
    source = """
from cbpf import Anchor, Box, Cylinder, Polygon2D, Sketch

copies_count = 3
pitch_mm = 20
angle_deg = 180
plate = Box(160, 140, 2, anchor=Anchor.BOTTOM, name="Plate")
"""
    if mode == "circular":
        source += """
post = Cylinder(d=6, h=4, anchor=Anchor.BOTTOM).move(30, 0, 2)
plate = plate + post
plate = plate.circular_pattern(post, count=copies_count, angle=angle_deg)
"""
    else:
        source += """
post = Cylinder(d=6, h=4, anchor=Anchor.BOTTOM).move(0, 0, 2)
plate = plate + post
"""
        if mode == "path":
            source += """
with Sketch("Guide") as path:
    Polygon2D([(0, 0), (30, 0), (30, 50), (0, 50)])
plate = plate.path_pattern(post, path=path, count=copies_count, spacing=pitch_mm)
"""
        else:
            source += """
plate = plate.rectangular_pattern(
    post, count=(copies_count, 2), spacing=(pitch_mm, 25)
)
"""
    output, command = native_case(f"applied_additive_{mode}_edits")
    design = output / "model.sc"

    def verify(forge, backend, count, distance):
        if mode == "circular":
            expected = {
                (
                    round(30 * math.cos(math.radians(i * distance / (count - 1))), 6),
                    round(30 * math.sin(math.radians(i * distance / (count - 1))), 6),
                )
                for i in range(count)
            }
        elif mode == "path":
            expected = {
                (min(i * distance, 30), max(i * distance - 30, 0)) for i in range(count)
            }
        else:
            expected = {(i * distance, y) for i in range(count) for y in (0, 25)}
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.volume_mm3 == pytest.approx(
            160 * 140 * 2 + len(expected) * math.pi * 9 * 4, abs=1e-4, rel=0
        )
        assert body.minimum == pytest.approx((-80, -70, 0))
        assert body.maximum == pytest.approx((80, 70, 6))
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(3)
        }
        assert centers == expected

    parameter = "angle_deg" if mode == "circular" else "pitch_mm"
    initial = 180 if mode == "circular" else 20
    changed = 120 if mode == "circular" else 18
    with forge_session(output, command, role="build") as (forge, backend):
        model = forge.load_model(source, filename=f"additive_{mode}.py")
        assert forge.execute(model).created_bodies == ("Plate",)
        commands = [c.to_dict() for c in backend.last_commands]
        (seed,) = [c for c in commands if c["command"] == "solid.cylinder"]
        assert seed["params"]["operation"] == "join"
        (pattern,) = [c for c in commands if c["command"].startswith("solid.pattern.")]
        observed = native_query(
            backend,
            "timeline.inspect",
            {"feature": _feature(backend, "solid.cylinder")},
        )
        assert pattern["params"]["features"] == [observed["name"]]
        assert "bodies" not in pattern["params"]
        verify(forge, backend, 3, initial)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design.resolve())})
        verify(forge, backend, 3, initial)
        for name, value, count, distance in (
            ("copies_count", 2, 2, initial),
            (parameter, changed, 2, changed),
            ("copies_count", 3, 3, changed),
            (parameter, initial, 3, initial),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            verify(forge, backend, count, distance)
        forge.save(output / "restored.sc")


@pytest.mark.verifies("VER-SOLPAT-ADDITIVE-ROW-EDIT", id="TEST-SOLPAT-LOFT-ROW-EDIT")
@pytest.mark.parametrize("operation", ["join", "cut"])
def test_applied_loft_centered_row_saved_edits(
    operation, native_case, native_query, forge_session
):
    """Given: A loft applied to a plate and selected by its exact operation.
    When: Save and reopen a centered row, then edit count and spacing.
    Then: Check exact native feature identity, material and station geometry.
    """
    source = """
from cbpf import Anchor, Axis, Box, Loft, Rectangle2D, Sketch

copies_count = 2
pitch_mm = 20
plate = Box(100, 60, 10, anchor=Anchor.BOTTOM, name="Plate")
"""
    z1, z2 = (10, 15) if operation == "join" else (5, 10)
    operator = "+" if operation == "join" else "-"
    source += f"""
with Sketch("Foot", offset={z1}) as foot:
    Rectangle2D(8, 8)
with Sketch("Tip", offset={z2}) as tip:
    Rectangle2D(4, 4)
key = Loft([foot, tip])
plate = plate {operator} key
plate = plate.linear_pattern(
    key, count=copies_count, spacing=pitch_mm, direction=Axis.X, alignment="center"
)
"""
    output, command = native_case(f"applied_loft_row_{operation}")
    design = output / "model.sc"

    def verify(forge, backend, count, pitch):
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        volume = 5 * (64 + 32 + 16) / 3
        sign = 1 if operation == "join" else -1
        assert body.volume_mm3 == pytest.approx(
            60000 + sign * count * volume, abs=1e-4, rel=0
        )
        # Center alignment keeps the original fixed; an even row has the
        # extra instance on the positive side (see the public contract).
        xs = [0, pitch] if count == 2 else [-pitch, 0, pitch]
        xs.append(40)
        hits = native_query(
            backend,
            "view.pick",
            {
                "bodies": [body.name],
                "clouds": False,
                "rays": [{"origin": [x, 0, 20], "dir": [0, 0, -1]} for x in xs],
            },
        )["hits"]
        assert [hit["point"][2] for hit in hits] == pytest.approx(
            [15 if operation == "join" else 5] * count + [10]
        )

    with forge_session(output, command, "initial-session.json", role="build") as (
        forge,
        backend,
    ):
        model = forge.load_model(source, filename=f"loft_row_{operation}.py")
        assert forge.execute(model).created_bodies == ("Plate",)
        commands = [item.to_dict() for item in backend.last_commands]
        (seed,) = [item for item in commands if item["command"] == "solid.loft"]
        assert seed["params"]["operation"] == operation
        assert seed["params"]["targets"] == ["Plate"]
        (pattern,) = [
            item for item in commands if item["command"] == "solid.pattern.rectangular"
        ]
        observed = native_query(
            backend, "timeline.inspect", {"feature": _feature(backend, "solid.loft")}
        )
        assert pattern["params"]["features"] == [observed["name"]]
        assert "bodies" not in pattern["params"]
        verify(forge, backend, 2, 20)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design.resolve())})
        verify(forge, backend, 2, 20)
        for parameter, value, count, pitch in (
            ("copies_count", 3, 3, 20),
            ("pitch_mm", 16, 3, 16),
            ("copies_count", 2, 2, 16),
            ("pitch_mm", 20, 2, 20),
        ):
            change = native_query(
                backend, "parameters.change", {"name": parameter, "expression": value}
            )
            assert change["errors"] == []
            verify(forge, backend, count, pitch)
