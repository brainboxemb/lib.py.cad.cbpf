"""Actual HUB75 guide source parameter graph using qualified unitless cadmath."""

import json
import math
from pathlib import Path

import pytest
from test_closed_hub75_guide_native import _area, _verify
from test_parameters_native import _query, _runtime, _table

from forge import (
    ArcTo,
    Axis,
    Box,
    Circle2D,
    Close,
    Faces,
    LineTo,
    Parameter,
    Path2D,
    Sketch,
    Start,
    Vector,
    cadmath,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

FIXTURE = Path(__file__).parent / "fixtures" / "hub75_symbolic_guide.json"


def test_retained_guide_three_size_wall_edits():
    output, command = _runtime("native_symbolic_source_guide")
    data = json.loads(FIXTURE.read_text())
    assert data["source_blob"] == "a33efc1531e6e14116bd667f584ff9bb5659c0a7"
    cases = {case["size"]: case for case in data["cases"]}
    size = _length("mid_size_mm", 80)
    wall = _length("mid_wall_mm", 4)
    guide = _length("mid_guide_mm", 6)
    base = Box(120, 4, 120, name="Base")
    with Sketch("Retained guide quadrants", plane=base.face(Faces.FRONT)) as sketch:
        seed = _guide(size, wall)
        left = sketch.mirror(seed, Axis.Y)
        sketch.mirror(seed, Axis.X)
        sketch.mirror(left, Axis.X)
    model = ModelIR(((base + sketch.extrude(guide)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            (sketch_id,) = result.created_sketches
            identities = _verify_case(forge, backend, sketch_id, cases[80])
            commands = [c.to_dict() for c in backend.last_commands]
            (extrude,) = [c for c in commands if c["command"] == "solid.extrude"]
            assert extrude["params"]["operation"] == "join"
            assert not any(c["command"] == "solid.combine" for c in commands)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _verify_case(fresh, reopened, sketch_id, cases[80]) == identities
            for size in (60, 100, 80):
                case = cases[size]
                changed = _query(
                    reopened,
                    "parameters.change",
                    {
                        "changes": {
                            "mid_size_mm": size,
                            "mid_wall_mm": case["wall"],
                            "mid_guide_mm": case["guide"],
                        }
                    },
                )
                assert changed["errors"] == []
                assert _verify_case(fresh, reopened, sketch_id, case) == identities
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


@pytest.mark.parametrize("initial_size", [60, 100])
@pytest.mark.parametrize("mirrored", [False, True])
def test_reference_pattern_count_round_trip(initial_size, mirrored):
    """Probe original-inclusive count 1 and live dependent mirror membership."""
    name = f"reference_count_{initial_size}_{mirrored}"
    output, command = _runtime(name)
    size = _length("reference_size_mm", initial_size)
    margin = _length("reference_margin_mm", 4)
    diameter = _length("reference_d_mm", 3)
    pitch = _length("reference_pitch_mm", 10)
    # Retained Center source: k=2 through min(4, floor(limit/pitch)).
    count = (
        cadmath.min(4, cadmath.floor((size / 2 - margin - diameter / 2) / pitch)) - 1
    )
    base = Box(120, 120, 10)
    with Sketch("Reference rows", plane=base.face(Faces.TOP)) as sketch:
        if mirrored:
            seed = Circle2D(d=diameter).move(x=2 * pitch, y=8)
            row = sketch.linear_pattern(
                seed,
                count=count,
                spacing=pitch,
                direction=Axis.X,
                alignment="start",
            )
            left = sketch.mirror(row, Axis.Y)
            sketch.mirror(row, Axis.X)
            sketch.mirror(left, Axis.X)
        else:
            # Eight independent signed rows, no assumption that a native
            # mirror dynamically adopts new members from another pattern.
            for sx in (-1, 1):
                for sy in (-1, 1):
                    seed = Circle2D(d=diameter).move(x=sx * 2 * pitch, y=sy * 8)
                    sketch.linear_pattern(
                        seed,
                        count=count,
                        spacing=pitch,
                        direction=Vector(sx, 0, 0),
                        alignment="start",
                    )
                    seed = Circle2D(d=diameter).move(x=sx * 8, y=sy * 2 * pitch)
                    sketch.linear_pattern(
                        seed,
                        count=count,
                        spacing=pitch,
                        direction=Vector(0, sy, 0),
                        alignment="start",
                    )
    model = ModelIR(((base - sketch.extrude(through_all=True)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            (sketch_id,) = result.created_sketches
            original = _verify_reference_rows(
                forge, backend, sketch_id, initial_size, mirrored
            )
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert (
                _verify_reference_rows(
                    fresh, reopened, sketch_id, initial_size, mirrored
                )
                == original
            )
            # Exercise both growth and shrinkage without regenerating Forge IR.
            for target_size in (60, 80, 100, 60, initial_size):
                changed = _query(
                    reopened,
                    "parameters.change",
                    {"name": "reference_size_mm", "expression": target_size},
                )
                assert changed["errors"] == []
                _verify_reference_rows(
                    fresh, reopened, sketch_id, target_size, mirrored
                )
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _length(name, value):
    return Parameter(name, value, unit="mm")


def _guide(size, wall):
    # Source feature 67; keep actual source dependencies rather than scale
    # a resolved Medium contour. All names below are explicit length values.
    fit = _length("mid_fit_mm", 0.25)
    rib_x = _length("mid_rib_x_mm", 12.6265625)
    rib_z = _length("mid_rib_z_mm", 9.9909375)
    bay_r = _length("mid_bay_r_mm", 4.990625)
    ro = _length("mid_ro_mm", 6)
    ri = _length("mid_ri_mm", 10)
    rounding = _length("mid_round_mm", 1.5)
    x = _length("mid_x_mm", rib_x + fit + wall)
    z = _length("mid_z_mm", rib_z + fit + wall)
    outer = _length("mid_outer_r_mm", cadmath.min(ro, cadmath.min(x, z) - 0.01))
    inner = _length(
        "mid_inner_r_mm", cadmath.min(ri, size / 2 - cadmath.max(x, z) - 0.01)
    )
    ix = _length("mid_ix_mm", rib_x + fit)
    iz = _length("mid_iz_mm", rib_z + fit)
    jx = _length("mid_jx_mm", rib_x + bay_r)
    jz = _length("mid_jz_mm", rib_z + bay_r)
    ir = _length("mid_ir_mm", bay_r - fit)
    g = _length("mid_g_mm", cadmath.min(rounding, wall / 2 - 0.05))
    oe = _length("mid_oe_mm", size / 2 - outer)
    oz = _length("mid_oz_mm", z - outer)
    ox = _length("mid_ox_mm", x - outer)
    gz = _length("mid_gz_mm", iz + g)
    gx = _length("mid_gx_mm", ix + g)
    # Exact dimensional normalization of source sqrt(a*a-b*b).
    a = (outer - g) / outer
    b = (outer - wall + g) / outer
    tip = _length("mid_tip_mm", outer * cadmath.sqrt(a * a - b * b))
    cx = _length("mid_cx_mm", oe + tip)
    cz = _length("mid_cz_mm", oe + tip)
    ratio = outer / (outer - g)
    tx = _length("mid_tx_mm", oe + tip * ratio)
    tz = _length("mid_tz_mm", oz + (gz - oz) * ratio)
    ux = _length("mid_ux_mm", ox + (gx - ox) * ratio)
    uz = tx
    p0, p1, p2 = (-cx, -iz), (-tx, -tz), (-oe, -z)
    p3, p4, p5 = (-(x + inner), -z), (-x, -(z + inner)), (-x, -oe)
    p6, p7, p8, p9 = (-ux, -uz), (-ix, -cz), (-ix, -jz), (-jx, -iz)
    return Path2D(
        [
            Start(*p0),
            _arc(p0, p1, (-cx, -gz), g, "outer_end"),
            _arc(p1, p2, (-oe, -oz), outer, "outer_round"),
            LineTo(*p3, name="outer_straight"),
            _arc(p3, p4, (-(x + inner), -(z + inner)), inner, "inner_round"),
            LineTo(*p5, name="upright"),
            _arc(p5, p6, (-ox, -oe), outer, "upright_round"),
            _arc(p6, p7, (-gx, -cz), g, "upright_end"),
            LineTo(*p8, name="inner_straight"),
            _arc(p8, p9, (-jx, -jz), ir, "bay_round"),
            Close(name="close"),
        ]
    )


def _arc(start, end, center, radius, name):
    # Normalize by the actual positive radius, so the existing unitless
    # sqrt contract suffices without freezing a length-squared expression.
    dx = (start[0] + end[0] - 2 * center[0]) / radius
    dy = (start[1] + end[1] - 2 * center[1]) / radius
    norm = cadmath.sqrt(dx * dx + dy * dy)
    through = (center[0] + radius * (dx / norm), center[1] + radius * (dy / norm))
    return ArcTo(through=through, end=end, name=name)


def _verify_case(forge, backend, sketch_id, case):
    ids = _verify(backend, sketch_id, case["edges"], 1)
    (body,) = forge.measure()
    assert body.closed and body.name == "Base"
    assert body.volume_mm3 == pytest.approx(
        120 * 4 * 120 + 4 * _area(case["edges"]) * case["guide"], abs=1e-4, rel=0
    )
    table = _table(backend)
    assert table["mid_tip_mm"]["value"] == pytest.approx(case["tip"])
    assert table["mid_tip_mm"]["unit"] == "mm"
    return ids


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))


def _verify_reference_rows(forge, backend, sketch_id, size, mirrored):
    # Independent explicit expectations; no use of Forge count expressions.
    counts = {60: 1, 80: 2, 100: 3}
    positions = range(20, 20 + 10 * counts[size], 10)
    expected = {(sx * x, sy * 8) for x in positions for sx in (-1, 1) for sy in (-1, 1)}
    if not mirrored:
        expected |= {(y, x) for x, y in expected}
    observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})
    circles = [curve for curve in observed["curves"] if curve["type"] == "circle"]
    assert len(circles) == len(expected)
    assert len(observed["profiles"]) == len(expected)
    actual = {
        tuple(round(value, 6) for value in curve["center_at"]): curve["id"]
        for curve in circles
    }
    assert set(actual) == expected
    assert all(curve["radius"] == pytest.approx(1.5) for curve in circles)
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        120 * 120 * 10 - len(expected) * math.pi * 1.5**2 * 10,
        abs=1e-4,
        rel=0,
    )
    return actual
