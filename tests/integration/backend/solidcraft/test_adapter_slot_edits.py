"""Measure editable slot geometry at the SolidCraft adapter boundary."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import BinaryIR, LiteralIR
from cbpf.ir.sketch import CurvedSlot2DIR, StraightSlot2DIR


@pytest.mark.verifies("VER-SC-SLOT-CURVED-WIDTH", id="TEST-SC-SLOT-CURVED-WIDTH")
def test_curved_slot_literal_width_after_reopen(
    native_case, native_session, native_query
):
    """Measure a fixed-width arc slot before and after a radius edit.

    Given: A 270-degree arc, derived radius 5.8 mm, width 2 mm, depth 12 mm.
    When: Save, reopen and change the interference from 0.4 to 0.3 mm.
    Then: Radius becomes 5.85 mm; width, sweep, cap radii and orientation
          remain unchanged and the closed body's analytic volume agrees.
    """
    output, command = native_case("curved_slot_literal_width")
    tube = ParameterIR("tube_d_mm", LiteralIR(10), "mm")
    interference = ParameterIR("interference_mm", LiteralIR(0.4), "mm")
    radius = BinaryIR(
        "/",
        BinaryIR("+", BinaryIR("-", tube, interference), LiteralIR(2)),
        LiteralIR(2),
    )
    slot = CurvedSlot2DIR("arc_center", (radius, 0), 2, center=(0, 0), sweep=270)
    model = ModelIR((ShapeIR(ExtrudeIR(slot, 12)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (sketch,) = executed.created_sketches
        _assert_curved_geometry(backend, native_query, sketch, 5.8)
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        _assert_curved_geometry(backend, native_query, sketch, 5.8)
        result = native_query(
            backend,
            "parameters.change",
            {"name": "interference_mm", "expression": "0.3 mm"},
        )
        assert result["errors"] == []
        _assert_curved_geometry(backend, native_query, sketch, 5.85)
        backend.save(output / "edited.sc")


@pytest.mark.verifies("VER-SC-SLOT-DIRECT-EDIT", id="TEST-SC-SLOT-DIRECT-EDIT")
@pytest.mark.parametrize("kind", ["center_to_center", "overall", "center_point"])
@pytest.mark.parametrize("symbolic_width", [False, True])
@pytest.mark.parametrize("placement", ["both", "first", "second"])
def test_direct_slot_points_after_reopen(
    kind, symbolic_width, placement, native_case, native_session, native_query
):
    """Measure independently editable endpoints for all three slot conventions.

    Given: Points (-12, -6) and (18, 14), width 4 mm, extrusion 5 mm.
    When: Save, reopen, edit the first X to 5 and second Y to -12 mm,
          and increase a parameter-driven width to 6 mm.
    Then: Both cap centers, radius, body volume and curve identities follow
          the authored convention; only a wholly fixed point needs a fix.
    """
    output, command = native_case(
        f"direct_slot_{kind}_{symbolic_width}_{placement}"
    )
    x = (
        ParameterIR("start_x_mm", LiteralIR(-12), "mm")
        if placement in ("both", "first")
        else -12
    )
    y = (
        ParameterIR("end_y_mm", LiteralIR(14), "mm")
        if placement in ("both", "second")
        else 14
    )
    width = ParameterIR("width_mm", LiteralIR(4), "mm") if symbolic_width else 4
    slot = StraightSlot2DIR(kind, (x, -6), (18, y), width)
    model = ModelIR((ShapeIR(ExtrudeIR(slot, 5)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (sketch,) = executed.created_sketches
        names = [item.to_dict()["command"] for item in backend.last_commands]
        assert names.count("sketch.draw.dimensioned") == 1
        assert "sketch.dimension" not in names
        assert "sketch.constraint.horizontal_vertical" not in names
        assert names.count("sketch.constraint.fix") == (
            1 if placement != "both" and kind != "overall" else 0
        )
        identities = _assert_straight_geometry(
            backend, native_query, sketch, kind, (-12, -6), (18, 14), 4
        )
        backend.save(path)
    edits = []
    p0, p1 = (-12, -6), (18, 14)
    expected = set()
    if isinstance(x, ParameterIR):
        p0 = (5, -6)
        edits.append((x.name, 5, p0, p1, 4))
        expected.add(x.name)
    if isinstance(y, ParameterIR):
        p1 = (18, -12)
        edits.append((y.name, -12, p0, p1, 4))
        expected.add(y.name)
    if symbolic_width:
        edits.append(("width_mm", 6, p0, p1, 6))
        expected.add("width_mm")
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        assert (
            _assert_straight_geometry(
                backend, native_query, sketch, kind, (-12, -6), (18, 14), 4
            )
            == identities
        )
        for name, value, p0, p1, w in edits:
            result = native_query(
                backend,
                "parameters.change",
                {"name": name, "expression": f"{value} mm"},
            )
            assert result["errors"] == []
            assert (
                _assert_straight_geometry(
                    backend, native_query, sketch, kind, p0, p1, w
                )
                == identities
            )
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        assert {row["name"] for row in table["parameters"]} == expected
        backend.save(output / "edited.sc")


def _assert_straight_geometry(backend, query, sketch, kind, p0, p1, width):
    distance = math.dist(p0, p1)
    if kind == "overall":
        direction = tuple((b - a) / distance for a, b in zip(p0, p1, strict=True))
        centers = (
            tuple(a + d * width / 2 for a, d in zip(p0, direction, strict=True)),
            tuple(b - d * width / 2 for b, d in zip(p1, direction, strict=True)),
        )
        distance -= width
    elif kind == "center_point":
        centers = (tuple(2 * a - b for a, b in zip(p0, p1, strict=True)), p1)
        distance *= 2
    else:
        centers = (p0, p1)
    observed = query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["dof"] == 0
    assert observed["failing"] == []
    boundary = [curve for curve in observed["curves"] if not curve["construction"]]
    caps = [curve for curve in boundary if curve["type"] == "arc"]
    lines = [curve for curve in boundary if curve["type"] == "line"]
    assert len(caps) == len(lines) == 2
    assert all(cap["radius"] == pytest.approx(width / 2) for cap in caps)
    assert all(
        math.dist(line["start_at"], line["end_at"]) == pytest.approx(distance)
        for line in lines
    )
    actual = sorted(tuple(cap["center_at"]) for cap in caps)
    for center, expected in zip(actual, sorted(centers), strict=True):
        assert center == pytest.approx(expected, abs=1e-8)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        5 * (distance * width + math.pi * width**2 / 4)
    )
    return {curve["id"] for curve in boundary}


def _assert_curved_geometry(backend, query, sketch, radius):
    observed = query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["fully_constrained"]
    assert observed["dof"] == 0
    assert observed["failing"] == []
    arcs = [curve for curve in observed["curves"] if curve["type"] == "arc"]
    (centerline,) = [curve for curve in arcs if curve["construction"]]
    boundary = [curve for curve in arcs if not curve["construction"]]
    assert centerline["radius"] == pytest.approx(radius)
    assert centerline["center_at"] == pytest.approx((0, 0))
    assert centerline["start_at"] == pytest.approx((radius, 0), abs=1e-8)
    assert centerline["end_at"] == pytest.approx((0, -radius), abs=1e-8)
    assert sorted(curve["radius"] for curve in boundary) == pytest.approx(
        [1, 1, radius - 1, radius + 1]
    )
    caps = sorted(
        tuple(curve["center_at"]) for curve in boundary if curve["radius"] < 2
    )
    assert len(caps) == 2
    assert caps[0] == pytest.approx((0, -radius), abs=1e-8)
    assert caps[1] == pytest.approx((radius, 0), abs=1e-8)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(12 * math.pi * (3 * radius + 1))
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    assert {row["name"] for row in table["parameters"]} == {
        "tube_d_mm",
        "interference_mm",
    }
