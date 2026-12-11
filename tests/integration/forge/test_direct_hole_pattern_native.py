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
    with forge_session(output, command) as (forge, backend):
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
    with forge_session(output, command) as (forge, backend):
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
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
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
