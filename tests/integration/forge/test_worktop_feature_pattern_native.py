"""Worktop-size feature pattern witness, independent of catalog acceptance."""

import math

import pytest


@pytest.mark.verifies("VER-SOLPAT-WORKTOP", id="TEST-SOLPAT-WORKTOP")
def test_worktop_group_and_slot_geometry(native_case, native_query, forge_session):
    """Given: A worktop grid with twelve reserved diagonal locations.
    When: Repeat a hole and its semantically selected bevel and cut eight slots.
    Then: The complete board has 51 beveled bores and unchanged slot geometry.
    """
    output, command = native_case("worktop_feature_group")
    # Match the layout at catalog dev 6a2fce2, without changing that model.
    # This candidate bevel size is a test dimension, not a catalog decision.
    source = """
from math import sqrt
from cbpf import Anchor, Axis, Box, Edges, Faces, Hole, Sketch
from cbpf import SlotCenterToCenter2D, Vector, feature

thickness_mm = 18
pitch_mm = 76
diameter_mm = 20
bevel_mm = 0.5

board = Box(805, 555, thickness_mm, anchor=Anchor.BOTTOM, name="Board")
hole = Hole(d=diameter_mm).on(board.top)
with feature("DogHole"):
    board = board + hole
beveled = board.chamfer(
    bevel_mm, edges=Edges.from_operation("DogHole", faces=(Faces.TOP,))
)
board = beveled.rectangular_pattern(
    [hole, beveled],
    count=(9, 7), spacing=pitch_mm, alignment="center",
    suppress=[(4 + i, 3 + j) for i in (-3, -2, -1, 1, 2, 3)
              for j in (-3, -2, -1, 1, 2, 3) if abs(i) == abs(j)],
)
with Sketch("Clamp slots", plane=board.face(Faces.TOP)) as slots:
    master = SlotCenterToCenter2D(
        (0, 0), (80 / sqrt(2), 80 / sqrt(2)), 24
    ).move(x=pitch_mm, y=pitch_mm)
    upper_right = slots.linear_pattern(
        master, count=2, spacing=2 * sqrt(2) * pitch_mm - 80,
        direction=Vector(1, 1, 0),
    )
    upper_left = slots.mirror(upper_right, Axis.Y)
    slots.mirror(upper_right, Axis.X)
    slots.mirror(upper_left, Axis.X)
board = board - slots.extrude(through_all=True)
board = board.chamfer(20, edges=Edges.VERTICAL)
"""
    design = output / "model.sc"
    values = {"thickness_mm": 18, "pitch_mm": 76, "diameter_mm": 20, "bevel_mm": 0.5}
    with forge_session(output, command) as (forge, backend):
        forge.execute(forge.load_model(source, filename="worktop.py"))
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        assert sum(c["command"] == "solid.chamfer" for c in commands) == 2
        (pattern,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert len(pattern["features"]) == 2
        assert len(pattern["skip"]) == 12
        assert "bodies" not in pattern
        _verify_worktop(forge, backend, native_query, values)
        forge.save(design)
        forge.screenshot(output / "preview.png")
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_worktop(forge, backend, native_query, values)
        for name, value in (
            ("thickness_mm", 20),
            ("diameter_mm", 19),
            ("bevel_mm", 0.7),
            ("pitch_mm", 74),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == [], (name, value, edit)
            values[name] = value
            _verify_worktop(forge, backend, native_query, values)
        forge.save(output / "edited.sc")


def _verify_worktop(forge, backend, query, values):
    h = values["thickness_mm"]
    p = values["pitch_mm"]
    r = values["diameter_mm"] / 2
    c = values["bevel_mm"]
    centers = {
        (i * p, j * p)
        for i in range(-4, 5)
        for j in range(-3, 4)
        if not (1 <= abs(i) == abs(j) <= 3)
    }
    assert len(centers) == 51
    (body,) = forge.measure()
    assert body.closed and body.name == "Board"
    assert body.minimum == pytest.approx((-402.5, -277.5, 0))
    assert body.maximum == pytest.approx((402.5, 277.5, h))
    area = 805 * 555 - 4 * 20**2 / 2 - 8 * (24 * 80 + math.pi * 12**2)
    removed = 51 * (math.pi * r**2 * h + math.pi * c**2 * (r + c / 3))
    assert body.volume_mm3 == pytest.approx(area * h - removed, abs=1e-3, rel=0)
    faces = query(backend, "model.faces", {"body": body.name})["faces"]
    cylinders = [f for f in faces if f.get("cylinder")]
    bores = [f for f in cylinders if f["cylinder"]["radius"] == pytest.approx(r)]
    caps = [f for f in cylinders if f["cylinder"]["radius"] == pytest.approx(12)]
    assert len(cylinders) == 67
    assert len(bores) == 51
    assert len(caps) == 16
    assert {
        tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in bores
    } == centers
    for bore in bores:
        assert bore["area"] == pytest.approx(2 * math.pi * r * (h - c))
        assert bore["centroid"][2] == pytest.approx((h - c) / 2)
    offset = 80 / math.sqrt(2)
    cap_centers = {
        (round(sx * d, 6), round(sy * d, 6))
        for sx in (-1, 1)
        for sy in (-1, 1)
        for d in (p, p + offset, 3 * p - offset, 3 * p)
    }
    assert {
        tuple(round(v, 6) for v in f["cylinder"]["origin"][:2]) for f in caps
    } == cap_centers
    for cap in caps:
        assert cap["area"] == pytest.approx(math.pi * 12 * h, abs=0.05, rel=0)
        assert cap["centroid"][2] == pytest.approx(h / 2)
    cones = [f for f in faces if f.get("cone")]
    assert len(cones) == 51
    assert {
        tuple(round(v, 6) for v in f["cone"]["apex"][:2]) for f in cones
    } == centers
    for cone in cones:
        assert cone["cone"]["apex"][2] == pytest.approx(h - r - c)
        assert cone["area"] == pytest.approx(math.pi * (2 * r + c) * c * math.sqrt(2))
