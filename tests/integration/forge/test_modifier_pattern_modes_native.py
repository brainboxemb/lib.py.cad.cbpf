"""Verify grouped and modifier-only repetition in the existing pattern modes."""

import math

import pytest

from cbpf.backend.solidcraft.edges import adjacent_faces


@pytest.mark.parametrize("kind", ["linear", "circular", "path"])
@pytest.mark.parametrize("modifier", ["chamfer", "fillet"])
@pytest.mark.parametrize("grouped", [False, True])
@pytest.mark.verifies("VER-SOLPAT-MODES-EDIT", id="TEST-SOLPAT-MODES-EDIT")
def test_modifier_modes_saved_edits(
    kind, modifier, grouped, native_case, native_query, forge_session
):
    """Given: A named seed hole and an associated top rim modifier.
    When: Repeat the hole and modifier together or as separate patterns.
    Then: Every station has the exact intended geometry through saved edits.
    """
    output, command = native_case(f"{kind}_{modifier}_{grouped}")
    source = """
from cbpf import Anchor, Box, Edges, Faces, Hole, Polygon2D, Sketch, feature

thickness_mm = 8
diameter_mm = 6
size_mm = 0.5
count_count = 3
pitch_mm = 20

plate = Box(120, 100, thickness_mm, anchor=Anchor.BOTTOM, name="Plate")
"""
    x = {"linear": -20, "circular": 20, "path": 0}[kind]
    source += f"""
hole = Hole(d=diameter_mm).on(plate.top, x={x})
with feature("Bore"):
    plate = plate + hole
"""
    if kind == "path":
        source += """
with Sketch("Path") as path:
    Polygon2D([(0, 0), (20, 0), (20, 40), (0, 40)])
"""
    args = "count=count_count"
    if kind != "circular":
        args += ", spacing=pitch_mm"
    if kind == "path":
        args += ", path=path"
    if not grouped:
        source += f"plate = plate.{kind}_pattern(hole, {args})\n"
    source += f"""
beveled = plate.{modifier}(
    size_mm, edges=Edges.from_operation("Bore", faces=(Faces.TOP,)), name="Rim"
)
"""
    selection = "[beveled, hole]" if grouped else "beveled"
    source += f"plate = beveled.{kind}_pattern({selection}, {args})\n"
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "size_mm": 0.5,
        "count_count": 3,
        "pitch_mm": 20,
    }
    design = output / "model.sc"
    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(forge.load_model(source, filename="modifier_modes.py"))
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        (rim,) = [c["params"] for c in commands if c["command"] == f"solid.{modifier}"]
        assert len(rim["edges"]) == 1
        assert isinstance(rim["edges"][0], dict)
        patterns = [
            c["params"] for c in commands if c["command"].startswith("solid.pattern.")
        ]
        assert all("bodies" not in p for p in patterns)
        if grouped:
            (pattern,) = patterns
            assert len(pattern["features"]) == 2
            assert pattern["features"][-1] == "Rim"
        else:
            first, second = patterns
            assert len(first["features"]) == 1
            assert second["features"] == ["Rim"]
            assert first["features"] != second["features"]
        if kind == "path":
            path_sketches = [
                c["params"]
                for c in commands
                if c["command"] == "sketch.create" and c["params"]["name"] == "Path"
            ]
            assert len(path_sketches) == 1
            assert all(p["path_sketch"] == patterns[0]["path_sketch"] for p in patterns)
            assert all(p["path"] == patterns[0]["path"] for p in patterns)
        _verify_modes(forge, backend, native_query, kind, modifier, values)
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_modes(forge, backend, native_query, kind, modifier, values)
        edits = [("diameter_mm", 7), ("thickness_mm", 10), ("size_mm", 0.7)]
        edits += [("count_count", 4)] if kind == "circular" else [("pitch_mm", 18)]
        for name, value in edits:
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_modes(forge, backend, native_query, kind, modifier, values)
        forge.save(output / "edited.sc")


@pytest.mark.parametrize(
    "case,kind,args,indices,slots,full,small",
    [
        (
            "row",
            "linear",
            'spacing=pitch_mm, alignment="center", reversed=True',
            [0, 1],
            [2, 4],
            (0, 1, 2),
            (0, 1),
        ),
        (
            "full_circle",
            "circular",
            "angle=-360",
            [0, 3],
            [2, 5],
            (0, -2, -3),
            (0, -2),
        ),
        (
            "partial_circle",
            "circular",
            'angle=angle_deg, alignment="center", reversed=True',
            [0, 1],
            [2, 4],
            (0, 1, 2),
            (0, 1),
        ),
        (
            "path",
            "path",
            "path=path, spacing=pitch_mm",
            [1, 3],
            [2, 4],
            (0, 2, 4),
            (0, 2),
        ),
    ],
    ids=["row", "full-circle", "partial-circle", "closed-path"],
)
@pytest.mark.parametrize("grouped", [False, True])
@pytest.mark.verifies(
    "VER-SOLPAT-ROW-OMISSION-EDIT", id="TEST-SOLPAT-ROW-OMISSION-EDIT"
)
def test_row_omission_saved_edits(
    case,
    kind,
    args,
    indices,
    slots,
    full,
    small,
    grouped,
    native_case,
    native_query,
    forge_session,
):
    """Given: A hole or hole with entry chamfer and two omitted placements.
    When: Save, reopen, reduce and restore count, and edit pitch or angle.
    Then: The complete omitted placements remain absent and the seed survives.
    """
    output, command = native_case(f"omission_{case}_{grouped}")
    x = 20 if kind == "circular" else 0
    pitch = 20 if kind == "linear" else 28
    source = f"""
from cbpf import Anchor, Box, Edges, Faces, Hole, Polygon2D, Sketch, feature

thickness_mm = 8
diameter_mm = 6
size_mm = 0.5
count_count = 5
pitch_mm = {pitch}
angle_deg = 120
plate = Box(120, 100, thickness_mm, anchor=Anchor.BOTTOM, name="Plate")
hole = Hole(d=diameter_mm).on(plate.top, x={x})
with feature("Bore"):
    plate = plate + hole
"""
    if kind == "path":
        source += """
with Sketch("Path") as path:
    Polygon2D([(0, 0), (20, 0), (20, 30), (0, 30)])
"""
    selection = "hole"
    modifier = None
    if grouped:
        source += """
plate = plate.chamfer(
    size_mm, edges=Edges.from_operation("Bore", faces=(Faces.TOP,)), name="Rim"
)
"""
        selection = "[plate, hole]"
        modifier = "chamfer"
    source += (
        f"plate = plate.{kind}_pattern({selection}, count=count_count, "
        f"{args}, suppress={indices})\n"
    )
    values = {
        "thickness_mm": 8,
        "diameter_mm": 6,
        "size_mm": 0.5,
        "count_count": 5,
        "pitch_mm": pitch,
        "angle_deg": 120,
    }
    design = output / "model.sc"
    edited = output / "edited.sc"
    with forge_session(output, command, role="build") as (forge, backend):
        forge.execute(forge.load_model(source, filename="omission.py"))
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        assert sum(c["command"] == "solid.chamfer" for c in commands) == int(grouped)
        (pattern,) = [
            c["params"] for c in commands if c["command"].startswith("solid.pattern.")
        ]
        assert pattern["skip"] == slots
        assert len(pattern["features"]) == 1 + int(grouped)
        assert "bodies" not in pattern
        if grouped:
            assert pattern["features"][-1] == "Rim"
        centers = _omission_centers(case, full, values)
        _verify_station_geometry(
            forge, backend, native_query, modifier, values, centers
        )
        forge.save(design)
    with forge_session(output, command, "reopen-session.json", role="verify") as (
        forge,
        backend,
    ):
        native_query(backend, "doc.open", {"path": str(design)})
        centers = _omission_centers(case, full, values)
        _verify_station_geometry(
            forge, backend, native_query, modifier, values, centers
        )
        edits = [("count_count", 3)]
        if kind == "linear":
            edits.append(("pitch_mm", 22))
        elif kind == "path":
            edits.append(("pitch_mm", 32))
        elif case == "partial_circle":
            edits.append(("angle_deg", 160))
        edits += [("count_count", 5), ("diameter_mm", 7), ("thickness_mm", 10)]
        if grouped:
            edits.append(("size_mm", 0.7))
        for name, value in edits:
            result = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], (name, value, result)
            values[name] = value
            steps = small if values["count_count"] == 3 else full
            centers = _omission_centers(case, steps, values)
            _verify_station_geometry(
                forge, backend, native_query, modifier, values, centers
            )
        forge.save(edited)
    with forge_session(output, command, "edited-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(edited)})
        centers = _omission_centers(case, full, values)
        _verify_station_geometry(
            forge, backend, native_query, modifier, values, centers
        )


def _omission_centers(case, steps, values):
    """Calculate locations from independently specified surviving steps."""
    pitch = values["pitch_mm"]
    n = values["count_count"]
    if case == "row":
        return {(step * pitch, 0) for step in steps}
    if case in ("full_circle", "partial_circle"):
        step_angle = 360 / n if case == "full_circle" else values["angle_deg"] / (n - 1)
        return {
            (
                round(20 * math.cos(math.radians(step * step_angle)), 6),
                round(20 * math.sin(math.radians(step * step_angle)), 6),
            )
            for step in steps
        }
    centers = set()
    for step in steps:
        distance = step * pitch % 100
        if distance <= 20:
            centers.add((distance, 0))
        elif distance <= 50:
            centers.add((20, distance - 20))
        elif distance <= 70:
            centers.add((70 - distance, 30))
        else:
            centers.add((0, 100 - distance))
    return centers


def _verify_modes(forge, backend, query, kind, modifier, values):
    n = values["count_count"]
    pitch = values["pitch_mm"]
    if kind == "circular":
        centers = {
            (
                round(20 * math.cos(i * 2 * math.pi / n), 6),
                round(20 * math.sin(i * 2 * math.pi / n), 6),
            )
            for i in range(n)
        }
    elif kind == "linear":
        centers = {(-20 + i * pitch, 0) for i in range(n)}
    else:
        centers = {(min(i * pitch, 20), max(0, i * pitch - 20)) for i in range(n)}
    _verify_station_geometry(forge, backend, query, modifier, values, centers)


def _verify_station_geometry(forge, backend, query, modifier, values, centers):
    h = values["thickness_mm"]
    r = values["diameter_mm"] / 2
    c = values["size_mm"]
    n = len(centers)
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-60, -50, 0))
    assert body.maximum == pytest.approx((60, 50, h))
    if modifier == "chamfer":
        removal = math.pi * c**2 * (r + c / 3)
    elif modifier == "fillet":
        area = c**2 * (1 - math.pi / 4)
        moment = c**3 * (5 / 6 - math.pi / 4)
        removal = 2 * math.pi * (r * area + moment)
    else:
        removal = 0
        c = 0
    assert body.volume_mm3 == pytest.approx(
        120 * 100 * h - n * (math.pi * r**2 * h + removal), abs=1e-4, rel=0
    )
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    bores = {
        f["name"]: tuple(round(v, 6) for v in f["cylinder"]["origin"][:2])
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(r)
    }
    assert len(bores) == n and set(bores.values()) == centers
    for face in faces:
        if face["name"] in bores:
            assert face["area"] == pytest.approx(2 * math.pi * r * (h - c))
    if modifier == "chamfer":
        cones = [f for f in faces if f.get("cone")]
        assert len(cones) == n
        assert {
            tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
        } == centers
    elif modifier is None:
        assert not any(f.get("cone") for f in faces)
    edges = query(backend, "model.edges", {"body": body.name})["edges"]
    names = {f["name"] for f in faces}
    rings = [(adjacent_faces(e["name"], names), e["length"]) for e in edges]
    (top,) = [
        f["name"] for f in faces if f.get("plane_normal") == pytest.approx([0, 0, 1])
    ]
    (bottom,) = [
        f["name"] for f in faces if f.get("plane_normal") == pytest.approx([0, 0, -1])
    ]
    for bore in bores:
        (lower,) = [length for pair, length in rings if pair == {bore, bottom}]
        assert lower == pytest.approx(2 * math.pi * r)
        if modifier is None:
            (upper,) = [length for pair, length in rings if pair == {bore, top}]
            assert upper == pytest.approx(2 * math.pi * r)
            continue
        (blend,) = [
            next(iter(pair - {bore}))
            for pair, length in rings
            if pair
            and len(pair) == 2
            and bore in pair
            and bottom not in pair
            and length == pytest.approx(2 * math.pi * r)
        ]
        assert blend not in {top, bottom} and blend not in bores
        (upper,) = [length for pair, length in rings if pair == {blend, top}]
        assert upper == pytest.approx(2 * math.pi * (r + c))
