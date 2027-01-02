"""Direct applied Hole source in linear, circular and path native patterns."""

import math

import pytest

from cbpf import Box, Hole, Polygon2D, Sketch
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["linear", "circular", "path"])
@pytest.mark.verifies(
    "VER-SOLPAT-NATIVE-DIRECT-HOLE", id="TEST-SOLPAT-NATIVE-DIRECT-HOLE"
)
def test_direct_hole_pattern_native(kind, native_case, native_query, forge_session):
    """Given: A plate with one explicitly applied single Hole.
    When: Apply the linear, circular or path feature pattern.
    Then: The closed body has exact hole centers, volume and one native seed.
    """
    output, command = native_case("direct_hole_" + kind)
    plate = Box(200, 160, 10)
    hole = Hole(d=6).on(plate.top, x=30 if kind == "circular" else 0)
    plate = plate + hole
    if kind == "linear":
        plate = plate.linear_pattern(hole, count=3, spacing=20)
        expected = {(0, 0), (20, 0), (40, 0)}
    elif kind == "circular":
        plate = plate.circular_pattern(hole, count=4)
        expected = {(30, 0), (0, 30), (-30, 0), (0, -30)}
    else:
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (100, 0), (100, 60), (0, 60)])
        plate = plate.path_pattern(hole, path=path, count=3, spacing=20)
        expected = {(0, 0), (20, 0), (40, 0)}
    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(ModelIR((plate.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            (200 * 160 - len(expected) * math.pi * 9) * 10
        )
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        centers = {
            tuple(round(value, 6) for value in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(3)
        }
        assert centers == expected
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        (pattern,) = [c for c in commands if c["command"].startswith("solid.pattern.")]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        forge.save(output / "model.sc")


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.verifies("VER-SOLPAT-GROUP-CIRCULAR", id="TEST-SOLPAT-GROUP-CIRCULAR")
def test_circular_hole_and_two_chamfers(
    reverse, native_case, native_query, forge_session
):
    """Given: A disc with an off-center hole and two chamfers.
    When: Repeat the three exact sources in either selection order.
    Then: All six holes have both chamfers, including after saved edits.
    """
    output, command = native_case(f"circular_chamfer_group_{reverse}")
    source = """
from cbpf import Anchor, Cylinder, Hole

thickness_mm = 10
diameter_mm = 6
setback_mm = 0.5
count_count = 6

disc = Cylinder(d=60, h=thickness_mm, anchor=Anchor.BOTTOM, name="Disc")
hole = Hole(d=diameter_mm).on(disc.top, x=20)
disc = disc + hole
top = disc.chamfer(setback_mm, edges=[(23, 0, 10)], name="TopChamfer")
bottom = top.chamfer(setback_mm, edges=[(23, 0, 0)], name="BottomChamfer")
"""
    sources = "[bottom, top, hole]" if reverse else "[hole, top, bottom]"
    source += f"disc = bottom.circular_pattern({sources}, count=count_count)\n"
    values = {"thickness_mm": 10, "diameter_mm": 6, "setback_mm": 0.5, "count_count": 6}
    design = output / "model.sc"
    with forge_session(output, command, role="build") as (forge, backend):
        model = forge.load_model(source, filename="chamfered_disc.py")
        assert len(model.objects) == 1
        forge.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        (pattern,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.circular"
        ]
        assert "bodies" not in pattern
        assert len(pattern["features"]) == 3
        assert pattern["features"][1:] == ["TopChamfer", "BottomChamfer"]
        assert len(set(pattern["features"])) == 3
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        assert sum(c["command"] == "solid.chamfer" for c in commands) == 2
        _verify_chamfered_disc(forge, backend, native_query, values)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_chamfered_disc(forge, backend, native_query, values)
        for name, value in (
            ("count_count", 5),
            ("diameter_mm", 7),
            ("thickness_mm", 12),
            ("setback_mm", 0.7),
            ("setback_mm", 0.5),
            ("thickness_mm", 10),
            ("diameter_mm", 6),
            ("count_count", 6),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_chamfered_disc(forge, backend, native_query, values)
        forge.save(output / "restored.sc")


def _verify_chamfered_disc(forge, backend, query, values):
    h = values["thickness_mm"]
    r = values["diameter_mm"] / 2
    c = values["setback_mm"]
    count = values["count_count"]
    (body,) = forge.measure()
    assert body.closed and body.name == "Disc"
    assert body.minimum == pytest.approx((-30, -30, 0), abs=1e-6)
    assert body.maximum == pytest.approx((30, 30, h), abs=1e-6)
    expected = math.pi * 900 * h - count * (
        math.pi * r**2 * h + 2 * math.pi * c**2 * (r + c / 3)
    )
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    bores = [
        face
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(r)
    ]
    expected_centers = {
        (
            round(20 * math.cos(i * 2 * math.pi / count), 6),
            round(20 * math.sin(i * 2 * math.pi / count), 6),
        )
        for i in range(count)
    }
    assert len(bores) == count
    assert {
        tuple(round(v, 6) for v in face["cylinder"]["origin"][:2]) for face in bores
    } == expected_centers
    for face in bores:
        assert face["area"] == pytest.approx(2 * math.pi * r * (h - 2 * c))
    cones = [face for face in faces if face.get("cone")]
    assert len(cones) == 2 * count
    for center in expected_centers:
        pair = [
            face
            for face in cones
            if tuple(round(v, 6) for v in face["cone"]["apex"][:2]) == center
        ]
        assert len(pair) == 2
        assert sorted(face["cone"]["apex"][2] for face in pair) == pytest.approx(
            (r + c, h - r - c)
        )


_OMISSION_CASES = {
    # Explicit physical offsets from the original, independent of native slots.
    "start": {
        "alignment": ("start", "start"),
        "reverse": (False, False),
        "indices": [(1, 0), (2, 2)],
        "slots": [4, 9],
        "x": ([0, 1, 2, 3], [0, 1, 2]),
        "y": ([0, 1, 2], [0, 1]),
        "omitted": {(1, 0), (2, 2)},
    },
    "mixed": {
        "alignment": ("end", "start"),
        "reverse": (False, True),
        "indices": [(0, 0), (1, 1)],
        "slots": [8, 12],
        "x": ([-3, -2, -1, 0], [-2, -1, 0]),
        "y": ([-2, -1, 0], [-1, 0]),
        "omitted": {(-3, -2), (-2, -1)},
    },
    "center": {
        "alignment": ("center", "center"),
        "reverse": (True, False),
        "indices": [(0, 0), (3, 2)],
        "slots": [8, 12],
        "x": ([-2, -1, 0, 1], [-1, 0, 1]),
        "y": ([-1, 0, 1], [0, 1]),
        "omitted": {(-2, -1), (1, 1)},
    },
}


@pytest.mark.parametrize("case", list(_OMISSION_CASES))
@pytest.mark.parametrize("grouped", [False, True])
@pytest.mark.verifies("VER-SOLPAT-OMISSION-EDIT", id="TEST-SOLPAT-OMISSION-EDIT")
def test_feature_grid_omission_saved_edits(
    case, grouped, native_case, native_query, forge_session
):
    """Given: An applied hole or hole-plus-chamfer on a nontrivial grid.
    When: Omit two initial physical indices and edit saved counts and pitches.
    Then: Only intended complete instances remain and inactive omissions restore.
    """
    layout = _OMISSION_CASES[case]
    output, command = native_case(f"feature_omission_{case}_{grouped}")
    source = """
from cbpf import Anchor, Box, Hole

columns_count = 4
rows_count = 3
pitch_x_mm = 12
pitch_y_mm = 15
diameter_mm = 6
thickness_mm = 8

plate = Box(120, 100, thickness_mm, anchor=Anchor.BOTTOM, name="Plate")
hole = Hole(d=diameter_mm).on(plate.top)
plate = plate + hole
"""
    if grouped:
        source += """
chamfer_mm = 0.5
plate = plate.chamfer(chamfer_mm, edges=[(3, 0, 8)], name="BoreChamfer")
"""
    selected = "[plate, hole]" if grouped else "hole"
    source += f"""
plate = plate.rectangular_pattern(
    {selected}, count=(columns_count, rows_count),
    spacing=(pitch_x_mm, pitch_y_mm),
    alignment={layout["alignment"]!r}, reversed={layout["reverse"]!r},
    suppress={layout["indices"]!r},
)
"""
    design = output / "model.sc"
    values = {
        "columns_count": 4,
        "rows_count": 3,
        "pitch_x_mm": 12,
        "pitch_y_mm": 15,
    }
    with forge_session(output, command, role="build") as (forge, backend):
        model = forge.load_model(source, filename="omitted_grid.py")
        (root,) = model.objects
        assert root.geometry.to_dict()["suppress"] == [
            list(i) for i in layout["indices"]
        ]
        forge.execute(model)
        commands = [c.to_dict() for c in backend.last_commands]
        (pattern,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert pattern["skip"] == layout["slots"]
        assert len(pattern["features"]) == (2 if grouped else 1)
        assert "bodies" not in pattern
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        assert sum(c["command"] == "solid.chamfer" for c in commands) == int(grouped)
        _verify_omitted_grid(forge, backend, native_query, layout, values, grouped)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_omitted_grid(forge, backend, native_query, layout, values, grouped)
        for name, value in (
            ("rows_count", 2),
            ("columns_count", 3),
            ("pitch_x_mm", 11),
            ("pitch_y_mm", 14),
            ("columns_count", 4),
            ("rows_count", 3),
            ("pitch_x_mm", 12),
            ("pitch_y_mm", 15),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_omitted_grid(forge, backend, native_query, layout, values, grouped)
            if name in {"rows_count", "columns_count"}:
                saved = output / f"{name}-{value}.sc"
                forge.save(saved)
                native_query(backend, "doc.open", {"path": str(saved)})
                _verify_omitted_grid(
                    forge, backend, native_query, layout, values, grouped
                )


def _verify_omitted_grid(forge, backend, query, layout, values, grouped):
    x = layout["x"][int(values["columns_count"] == 3)]
    y = layout["y"][int(values["rows_count"] == 2)]
    steps = {(i, j) for i in x for j in y} - layout["omitted"]
    centers = {(i * values["pitch_x_mm"], j * values["pitch_y_mm"]) for i, j in steps}
    assert (0, 0) in centers
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-60, -50, 0))
    assert body.maximum == pytest.approx((60, 50, 8))
    removal = math.pi * 9 * 8
    if grouped:
        removal += math.pi * 0.5**2 * (3 + 0.5 / 3)
    assert body.volume_mm3 == pytest.approx(
        120 * 100 * 8 - len(centers) * removal, abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    bores = [
        f
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(3)
    ]
    assert len(bores) == len(centers)
    assert {
        tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in bores
    } == centers
    for bore in bores:
        assert bore["area"] == pytest.approx(2 * math.pi * 3 * (7.5 if grouped else 8))
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == (len(centers) if grouped else 0)
    if grouped:
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == centers
        assert all(f["cone"]["apex"][2] == pytest.approx(4.5) for f in cones)


@pytest.mark.parametrize("kind", ["countersink", "revolve"])
@pytest.mark.verifies("VER-SOLPAT-ALTERNATIVE-CUT", id="TEST-SOLPAT-ALTERNATIVE-CUT")
def test_alternative_rectangular_cut_saved_edits(
    kind, native_case, native_query, forge_session
):
    """Given: A direct countersink or a positioned revolved cutting profile.
    When: Repeat the cut in a rectangular grid and edit the saved dimensions.
    Then: Exact four bore stations, geometry and independent volume agree.
    """
    output, command = native_case(f"rectangular_{kind}")
    source = """
from cbpf import Axis, Box, CountersinkHole, Plane, Rectangle2D, Sketch

station_mm = -20
lateral_mm = -12
pitch_x_mm = 40
pitch_y_mm = 24
radius_mm = 3

plate = Box(100, 80, 12, name="Plate")
"""
    if kind == "countersink":
        source += """
recess_mm = 6
tool = CountersinkHole(r=radius_mm, countersink_r=recess_mm).on(
    plate.top, x=station_mm, y=lateral_mm
)
plate = plate + tool
"""
    else:
        source += """
with Sketch("Seat", plane=Plane.XZ.move(
    x=station_mm, y=lateral_mm, z=-6
)) as profile:
    Rectangle2D(radius_mm, 12).move(x=radius_mm / 2, y=6)
tool = profile.revolve(axis=Axis.Z)
plate = plate - tool
"""
    source += """
plate = plate.rectangular_pattern(
    tool, count=(2, 2), spacing=(pitch_x_mm, pitch_y_mm)
)
"""
    design = output / "model.sc"
    values = {
        "station_mm": -20,
        "lateral_mm": -12,
        "pitch_x_mm": 40,
        "pitch_y_mm": 24,
        "radius_mm": 3,
        "recess_mm": 6,
    }
    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(forge.load_model(source, filename="alternative_cut.py"))
        commands = [c.to_dict() for c in backend.last_commands]
        seed = "solid.hole" if kind == "countersink" else "solid.revolve"
        assert sum(c["command"] == seed for c in commands) == 1
        (pattern,) = [
            c for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        assert not any(c["command"] == "solid.combine" for c in commands)
        _verify_alternative_grid(forge, backend, native_query, kind, values)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_alternative_grid(forge, backend, native_query, kind, values)
        edits = [
            ("station_mm", -18),
            ("lateral_mm", -10),
            ("pitch_x_mm", 36),
            ("pitch_y_mm", 20),
            ("radius_mm", 3.5),
        ]
        if kind == "countersink":
            edits.append(("recess_mm", 5.5))
        for name, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_alternative_grid(forge, backend, native_query, kind, values)
        forge.save(output / "edited.sc")


def _verify_alternative_grid(forge, backend, query, kind, values):
    r = values["radius_mm"]
    recess = values["recess_mm"]
    depth = recess - r if kind == "countersink" else 0
    centers = {
        (
            values["station_mm"] + i * values["pitch_x_mm"],
            values["lateral_mm"] + j * values["pitch_y_mm"],
        )
        for i in range(2)
        for j in range(2)
    }
    removal = math.pi * r**2 * (12 - depth)
    removal += math.pi * depth * (r**2 + r * recess + recess**2) / 3
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-50, -40, -6))
    assert body.maximum == pytest.approx((50, 40, 6))
    assert body.volume_mm3 == pytest.approx(
        100 * 80 * 12 - 4 * removal, abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    bores = [
        f
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(r)
    ]
    assert len(bores) == 4
    assert {
        tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in bores
    } == centers
    for bore in bores:
        assert bore["area"] == pytest.approx(2 * math.pi * r * (12 - depth))
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == (4 if kind == "countersink" else 0)
    if cones:
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == centers
        assert all(f["cone"]["apex"][2] == pytest.approx(6 - recess) for f in cones)


@pytest.mark.verifies("VER-SOLPAT-RIM-EDIT", id="TEST-SOLPAT-RIM-EDIT")
def test_semantic_hole_rim_group_saved_edits(native_case, native_query, forge_session):
    """Given: A named hole and an unrelated bore on a parameterized plate.
    When: Select the named hole's top rim and repeat the two operations.
    Then: Only the four intended bores have a bevel through saved edits.
    """
    output, command = native_case("semantic_hole_rim_group")
    source = """
from cbpf import Anchor, Box, Edges, Faces, Hole, feature

diameter_mm = 6
thickness_mm = 8
pitch_mm = 20
bevel_mm = 0.5
station_mm = -10

plate = Box(100, 80, thickness_mm, anchor=Anchor.BOTTOM, name="Plate")
hole = Hole(d=diameter_mm).on(plate.top, x=station_mm, y=-10)
with feature("Bore"):
    plate = plate + hole
plate = plate + Hole(d=4).on(plate.top, x=35, y=25)
beveled = plate.chamfer(
    bevel_mm, edges=Edges.from_operation("Bore", faces=(Faces.TOP,)), name="Bevel"
)
plate = beveled.rectangular_pattern([hole, beveled], count=(2, 2), spacing=pitch_mm)
"""
    design = output / "model.sc"
    values = {
        "diameter_mm": 6,
        "thickness_mm": 8,
        "pitch_mm": 20,
        "bevel_mm": 0.5,
        "station_mm": -10,
    }
    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(forge.load_model(source, filename="semantic_rim.py"))
        commands = [c.to_dict() for c in backend.last_commands]
        (bevel,) = [c for c in commands if c["command"] == "solid.chamfer"]
        assert len(bevel["params"]["edges"]) == 1
        (pattern,) = [
            c for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["params"]["features"]) == 2
        _verify_semantic_rim(forge, backend, native_query, values)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_semantic_rim(forge, backend, native_query, values)
        for name, value in (
            ("station_mm", -12),
            ("diameter_mm", 7),
            ("thickness_mm", 10),
            ("pitch_mm", 22),
            ("bevel_mm", 0.7),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_semantic_rim(forge, backend, native_query, values)
        forge.save(output / "edited.sc")


def _verify_semantic_rim(forge, backend, query, values):
    h = values["thickness_mm"]
    r = values["diameter_mm"] / 2
    c = values["bevel_mm"]
    pitch = values["pitch_mm"]
    x = values["station_mm"]
    centers = {(x + i * pitch, -10 + j * pitch) for i in range(2) for j in range(2)}
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-50, -40, 0))
    assert body.maximum == pytest.approx((50, 40, h))
    removal = math.pi * r**2 * h + math.pi * c**2 * (r + c / 3)
    assert body.volume_mm3 == pytest.approx(
        100 * 80 * h - 4 * removal - math.pi * 4 * h, abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    bores = [f for f in faces if f.get("cylinder")]
    assert len(bores) == 5
    for bore in bores:
        cylinder = bore["cylinder"]
        center = tuple(round(v, 6) for v in cylinder["origin"][:2])
        if center == (35, 25):
            assert cylinder["radius"] == pytest.approx(2)
            assert bore["area"] == pytest.approx(4 * math.pi * h)
        else:
            assert center in centers
            assert cylinder["radius"] == pytest.approx(r)
            assert bore["area"] == pytest.approx(2 * math.pi * r * (h - c))
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == 4
    assert {tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones} == centers
    assert all(f["cone"]["apex"][2] == pytest.approx(h - r - c) for f in cones)
