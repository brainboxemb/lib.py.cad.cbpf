"""Consumer probe: flat mounting rail, exact slots, length-driven counts."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import ArcTo, Axis, Circle2D, Close, LineTo, Path2D, Rectangle2D, Sketch, Start
from forge import cadmath
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


# Catalog mounting_rail_m8: Y=0 start; round, longitudinal slot, round,
# transverse slot at 25 mm spacing in a 100 mm repeating unit.
# This test deliberately keeps every complete opening that fits the length.
# No sheet-metal folds, no approximate slots, no Python loop generating copies.
MODEL = """from forge import ArcTo, Axis, Circle2D, Close, LineTo, Path2D, Rectangle2D, Sketch, Start, cadmath

length_mm = 250
ROUND_PITCH_MM = 50
REPEAT_PITCH_MM = 100
round_count = cadmath.floor((length_mm - 18.75) / ROUND_PITCH_MM) + 1
longitudinal_count = cadmath.floor((length_mm - 42.5) / REPEAT_PITCH_MM) + 1
transverse_count = cadmath.floor((length_mm - 91.7) / REPEAT_PITCH_MM) + 1

with Sketch("Flat mounting rail") as sketch:
    Rectangle2D(27, length_mm).move(y=length_mm / 2)
    round_hole = Circle2D(d=12.5).move(y=12.5)
    longitudinal_slot = Path2D([
        Start(3.2, -1.8),
        LineTo(3.2, 1.8),
        ArcTo(through=(0, 5), end=(-3.2, 1.8)),
        LineTo(-3.2, -1.8),
        ArcTo(through=(0, -5), end=(3.2, -1.8)),
        Close(),
    ]).move(y=37.5)
    transverse_slot = Path2D([
        Start(-3.3, -4.2),
        LineTo(3.3, -4.2),
        ArcTo(through=(7.5, 0), end=(3.3, 4.2)),
        LineTo(-3.3, 4.2),
        ArcTo(through=(-7.5, 0), end=(-3.3, -4.2)),
        Close(),
    ]).move(y=87.5)
    sketch.linear_pattern(round_hole, count=round_count, spacing=ROUND_PITCH_MM, direction=Axis.Y)
    sketch.linear_pattern(longitudinal_slot, count=longitudinal_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y)
    sketch.linear_pattern(transverse_slot, count=transverse_count, spacing=REPEAT_PITCH_MM, direction=Axis.Y)

model = sketch.extrude(1.25)
"""


def test_mounting_rail_length_drives_all_openings():
    """Grow and shrink the actual saved native design, not just Python IR."""
    output, command = _runtime("mounting_rail_m8_flat_probe")
    script = output / "model.py"
    script.write_text(MODEL)
    forge = Forge()
    ir = forge.load_model(script)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            result = forge.execute(ir)
            (sketch,) = result.created_sketches
            evidence["250"] = _verify(forge, backend, sketch, 250, (5, 3, 2))
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify(fresh, reopened, sketch, 250, (5, 3, 2))
            for length, counts in ((350, (7, 4, 3)), (150, (3, 2, 1)), (1000, (20, 10, 10))):
                changed = _query(reopened, "parameters.change", {
                    "name": "length_mm", "expression": length,
                })
                assert changed["errors"] == []
                evidence[str(length)] = _verify(fresh, reopened, sketch, length, counts)
                fresh.save(output / f"length-{length}.sc")
                fresh.screenshot(output / f"length-{length}.png")
        finally:
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
            (output / "verification.json").write_text(json.dumps(evidence, indent=2))
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))


def _verify(forge, backend, sketch, length, counts):
    nr, nl, nt = counts
    table = _table(backend)
    assert [table[name]["value"] for name in (
        "round_count", "longitudinal_count", "transverse_count",
    )] == list(counts)
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-13.5, 0, 0), abs=1e-6)
    assert body.maximum == pytest.approx((13.5, length, 1.25), abs=1e-6)
    round_area = math.pi * 6.25**2
    long_area = 6.4 * 3.6 + math.pi * 3.2**2
    transverse_area = 8.4 * 6.6 + math.pi * 4.2**2
    assert body.volume_mm3 == pytest.approx(
        (27 * length - nr * round_area - nl * long_area - nt * transverse_area) * 1.25,
        abs=1e-4,
    )
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    circles = [c for c in observed["curves"] if c["type"] == "circle"]
    assert sorted(tuple(round(v, 6) for v in c["center_at"]) for c in circles) == [
        (0, 12.5 + i * 50) for i in range(nr)
    ]
    arcs = [c for c in observed["curves"] if c["type"] == "arc"]
    for radius, expected in ((3.2, 2 * nl), (4.2, 2 * nt)):
        assert sum(math.isclose(c["radius"], radius, abs_tol=1e-6) for c in arcs) == expected
    assert len(arcs) == 2 * (nl + nt)
    # Arc centres pin the location and orientation, not merely hole area.
    for radius, expected in (
        (3.2, [(0, 37.5 + i * 100 + d) for i in range(nl) for d in (-1.8, 1.8)]),
        (4.2, [(x, 87.5 + i * 100) for i in range(nt) for x in (-3.3, 3.3)]),
    ):
        selected = [c for c in arcs if math.isclose(c["radius"], radius, abs_tol=1e-6)]
        assert sorted(tuple(round(v, 6) for v in c["center_at"]) for c in selected) == sorted(
            tuple(round(v, 6) for v in p) for p in expected
        )
    return {"body": asdict(body), "counts": counts, "sketch": observed, "parameters": table}
