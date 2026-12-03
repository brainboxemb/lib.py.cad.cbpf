"""Actual HUB75 guide source parameter graph using qualified unitless cadmath."""

import json
from pathlib import Path

import pytest
from test_closed_hub75_guide_native import _area, _verify
from test_parameters_native import _query, _runtime, _table

from forge import (
    ArcTo,
    Axis,
    Box,
    Close,
    Faces,
    LineTo,
    Parameter,
    Path2D,
    Sketch,
    Start,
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
