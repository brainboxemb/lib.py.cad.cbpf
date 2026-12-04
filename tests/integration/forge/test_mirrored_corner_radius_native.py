"""Saved-edit regression for the actual HUB75 rounded cross (issue #369)."""

import json
import math

import pytest

from forge import (
    ArcTo,
    Axis,
    Close,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Sketch,
    Start,
    cadmath,
)
from forge.ir.model import ModelIR

_ROWS = ((80, 4, 3), (60, 2, 2), (100, 6, 4), (80, 4, 3))


def _quadrant(h, a, b, ro, ri, explicit):
    if not explicit:
        return Path2D(
            [
                Start(0, 0),
                LineTo(0, h),
                LineTo(a, h),
                LineTo(a, b, radius=ro),
                LineTo(h, b, radius=ri),
                LineTo(h, 0, radius=ro),
                Close(),
            ]
        )
    s = math.sqrt(0.5)
    return Path2D(
        [
            Start(0, 0),
            LineTo(0, h),
            LineTo(a - ro, h),
            ArcTo(through=(a - ro + ro * s, h - ro + ro * s), end=(a, h - ro)),
            LineTo(a, b + ri),
            ArcTo(through=(a + ri - ri * s, b + ri - ri * s), end=(a + ri, b)),
            LineTo(h - ro, b),
            ArcTo(through=(h - ro + ro * s, b - ro + ro * s), end=(h, b - ro)),
            LineTo(h, 0),
            Close(),
        ]
    )


def _expected(row, count):
    size, wall, depth = row
    h = size / 2
    a = 12.6265625 + 0.25 + wall
    b = 9.9909375 + 0.25 + wall
    ro = min(6, min(a, b) - 0.01)
    ri = min(10, h - max(a, b) - 0.01)
    area = h * (a + b) - a * b + (1 - math.pi / 4) * (ri**2 - 2 * ro**2)
    return (
        area * count * depth,
        (-h if count >= 2 else 0, -depth, -h if count == 4 else 0),
        (h, 0, h),
    )


def _verify(backend, query, sketch_id, output, label, row, count):
    inspected = query(backend, "sketch.inspect", {"sketch": sketch_id})
    (output / f"sketch-{label}.json").write_text(json.dumps(inspected, indent=2))
    (body,) = backend.measure()
    volume, minimum, maximum = _expected(row, count)
    assert body.closed
    assert body.minimum == pytest.approx(minimum, abs=1e-5)
    assert body.maximum == pytest.approx(maximum, abs=1e-5)
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
    arcs = [
        curve
        for curve in inspected["curves"]
        if curve["type"] == "arc" and not curve.get("construction")
    ]
    assert sorted(curve["radius"] for curve in arcs) == pytest.approx(
        sorted([6, 6, 10] * count)
    )


@pytest.mark.parametrize(
    ("count", "explicit"), [(1, False), (2, False), (4, False), (4, True)]
)
def test_rounded_cross_saved_edits(
    count, explicit, native_case, forge_session, native_session, native_query
):
    """Given: The retained exact cross dimensions and native sketch mirrors.
    When: Save/reopen and atomically edit size, wall and extrusion depth.
    Then: Every row is closed and matches independent analytic cross geometry.
    """
    case = f"rounded_cross_{count}_{'arcs' if explicit else 'radii'}"
    output, command = native_case(case)
    size = Parameter("size_mm", 80)
    wall = Parameter("wall_mm", 4)
    depth = Parameter("base_depth_mm", 3)
    fit = Parameter("fit_mm", 0.25)
    h = size / 2
    a = 12.6265625 + fit + wall
    b = 9.9909375 + fit + wall
    ro = cadmath.min(6, cadmath.min(a, b) - 0.01)
    ri = cadmath.min(10, h - cadmath.max(a, b) - 0.01)
    with Sketch("Rounded cross base", plane=Plane.XZ) as sketch:
        seed = _quadrant(h, a, b, ro, ri, explicit)
        if count >= 2:
            left = sketch.mirror(seed, Axis.Y)
            if count == 4:
                sketch.mirror(seed, Axis.X)
                sketch.mirror(left, Axis.X)
    model = ModelIR((sketch.extrude(depth, name="Center").to_ir(),))
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        commands = [c.to_dict() for c in backend.last_commands]
        (output / "commands.json").write_text(json.dumps(commands, indent=2))
        assert sum(c["command"] == "sketch.mirror" for c in commands) == count - 1
        _verify(backend, native_query, sketch_id, output, "initial", _ROWS[0], count)
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(backend, native_query, sketch_id, output, "reopen", _ROWS[0], count)
        for index, row in enumerate(_ROWS[1:], 1):
            changes = dict(
                zip(("size_mm", "wall_mm", "base_depth_mm"), row, strict=True)
            )
            response = native_query(backend, "parameters.change", {"changes": changes})
            (output / f"edit-{index}.json").write_text(json.dumps(response, indent=2))
            assert response["errors"] == [], response
            _verify(backend, native_query, sketch_id, output, str(index), row, count)
        backend.save(output / "restored.sc")
