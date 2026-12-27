"""Saved-edit regression for the actual HUB75 rounded cross (issue #369)."""

import json
import math

import pytest

from cbpf import (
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
from cbpf.ir.model import ModelIR
from cbpf.shared.diagnostics import ForgeError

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


def _full_cross(h, a, b, ro, ri):
    """Author all twelve corners of the final cross, without quadrant seams."""
    return Path2D(
        [
            Start(-a, h, radius=ro),
            LineTo(a, h),
            LineTo(a, b, radius=ro),
            LineTo(h, b, radius=ri),
            LineTo(h, -b, radius=ro),
            LineTo(a, -b, radius=ro),
            LineTo(a, -h, radius=ri),
            LineTo(-a, -h, radius=ro),
            LineTo(-a, -b, radius=ro),
            LineTo(-h, -b, radius=ri),
            LineTo(-h, b, radius=ro),
            LineTo(-a, b, radius=ro),
            Close(radius=ri),
        ]
    )


def _expected(row, count, regular=False):
    size, wall, depth = row
    h = size / 2
    a = 12.6265625 + 0.25 + wall
    b = 9.9909375 + 0.25 + wall
    ro = min(6, min(a, b) - 0.01)
    if regular:
        ri = min(10, h - max(a, b) - ro - 0.25)
    else:
        ri = min(10, h - max(a, b) - 0.01)
    area = h * (a + b) - a * b + (1 - math.pi / 4) * (ri**2 - 2 * ro**2)
    return (
        area * count * depth,
        (-h if count >= 2 else 0, -depth, -h if count == 4 else 0),
        (h, 0, h),
        (ro, ri),
    )


def _verify(backend, query, sketch_id, output, label, row, count, regular=False):
    inspected = query(backend, "sketch.inspect", {"sketch": sketch_id})
    (output / f"sketch-{label}.json").write_text(json.dumps(inspected, indent=2))
    (body,) = backend.measure()
    volume, minimum, maximum, (ro, ri) = _expected(row, count, regular)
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
        sorted([ro, ro, ri] * count)
    )


@pytest.mark.parametrize(
    ("count", "explicit", "direct"),
    [
        (1, False, False),
        (2, False, False),
        (4, False, False),
        (4, True, False),
        (4, False, True),
    ],
)
def test_rounded_cross_saved_edits(
    count, explicit, direct, native_case, forge_session, native_session, native_query
):
    """Given: The retained exact cross dimensions and native sketch mirrors.
    When: Save/reopen and atomically edit size, wall and extrusion depth.
    Then: Native fillets reject the invalid Small tangent order; the explicit
    arc control retains legacy geometry without proving tangent continuity.
    """
    _run_cross(
        count,
        explicit,
        direct,
        False,
        native_case,
        forge_session,
        native_session,
        native_query,
    )


@pytest.mark.parametrize(("count", "direct"), [(1, False), (4, False), (4, True)])
def test_regular_cross_saved_edits(
    count, direct, native_case, forge_session, native_session, native_query
):
    """Given: Adjacent fillets sharing a straight segment with positive length.
    When: Apply the same saved Small/Large/Medium edits as the retained cross.
    Then: The exact native fillets retain their orientation and geometry.
    """
    _run_cross(
        count,
        False,
        direct,
        True,
        native_case,
        forge_session,
        native_session,
        native_query,
    )


def _run_cross(
    count,
    explicit,
    direct,
    regular,
    native_case,
    forge_session,
    native_session,
    native_query,
):
    case = f"rounded_cross_{count}_{'arcs' if explicit else 'radii'}"
    if direct:
        case += "_direct"
    if regular:
        case += "_regular"
    output, command = native_case(case)
    model = _model(count, explicit, direct=direct, regular=regular)
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        commands = [c.to_dict() for c in backend.last_commands]
        (output / "commands.json").write_text(json.dumps(commands, indent=2))
        mirrors = 0 if direct else count - 1
        assert sum(c["command"] == "sketch.mirror" for c in commands) == mirrors
        if direct:
            assert sum(c["command"] == "sketch.line" for c in commands) == 1
            assert sum(c["command"] == "sketch.fillet" for c in commands) == 12
        _verify(
            backend,
            native_query,
            sketch_id,
            output,
            "initial",
            _ROWS[0],
            count,
            regular,
        )
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        _edit_saved(
            backend,
            native_query,
            sketch_id,
            output,
            count,
            regular,
            reject_small=not regular and not explicit,
        )


def _model(count, explicit, *, direct=False, regular=False):
    size = Parameter("size_mm", 80)
    wall = Parameter("wall_mm", 4)
    depth = Parameter("base_depth_mm", 3)
    fit = Parameter("fit_mm", 0.25)
    h = size / 2
    a = 12.6265625 + fit + wall
    b = 9.9909375 + fit + wall
    ro = cadmath.min(6, cadmath.min(a, b) - 0.01)
    if regular:
        ri = cadmath.min(10, h - cadmath.max(a, b) - ro - 0.25)
    else:
        ri = cadmath.min(10, h - cadmath.max(a, b) - 0.01)
    with Sketch("Rounded cross base", plane=Plane.XZ) as sketch:
        if direct:
            _full_cross(h, a, b, ro, ri)
        else:
            seed = _quadrant(h, a, b, ro, ri, explicit)
            if count >= 2:
                left = sketch.mirror(seed, Axis.Y)
                if count == 4:
                    sketch.mirror(seed, Axis.X)
                    sketch.mirror(left, Axis.X)
    return ModelIR((sketch.extrude(depth, name="Center").to_ir(),))


def _edit_saved(
    backend, query, sketch_id, output, count, regular=False, *, reject_small=False
):
    query(backend, "doc.open", {"path": str(output / "model.sc")})
    _verify(backend, query, sketch_id, output, "reopen", _ROWS[0], count, regular)
    for index, row in enumerate(_ROWS[1:], 1):
        changes = dict(zip(("size_mm", "wall_mm", "base_depth_mm"), row, strict=True))
        try:
            response = query(backend, "parameters.change", {"changes": changes})
        except ForgeError as error:
            if not (reject_small and index == 1):
                raise
            assert error.code == "BACKEND_COMMAND_FAILED"
            assert "Rounded cross base" in str(error)
            assert "would flip the sketch over" in str(error)
            assert "would change orientation" in str(error)
            assert "the values were not changed" in str(error)
            assert _expected(row, count)[3] == (6, 10)
            assert row[0] / 2 - (12.6265625 + 0.25 + row[1]) - 6 - 10 < 0
            _verify(
                backend,
                query,
                sketch_id,
                output,
                "rejected",
                _ROWS[0],
                count,
                regular,
            )
            return
        (output / f"edit-{index}.json").write_text(json.dumps(response, indent=2))
        if response["errors"]:
            before = json.loads((output / "sketch-reopen.json").read_text())
            print("Saved constraints:", json.dumps(before.get("constraints")))
            print("Native commands:", (output / "commands.json").read_text())
            after = query(backend, "sketch.inspect", {"sketch": sketch_id})
            (output / f"failed-sketch-{index}.json").write_text(
                json.dumps(after, indent=2)
            )
        if reject_small and index == 1:
            (error,) = response["errors"]
            assert error["feature"] == "Rounded cross base"
            assert "would flip the sketch over" in error["error"]
            assert "would change orientation" in error["error"]
            assert _expected(row, count)[3] == (6, 10)
            assert row[0] / 2 - (12.6265625 + 0.25 + row[1]) - 6 - 10 < 0
            return
        assert response["errors"] == [], response
        _verify(backend, query, sketch_id, output, str(index), row, count, regular)
    backend.save(output / "restored.sc")


def test_direct_native_corner_replay(
    native_case, forge_session, native_session, native_query
):
    """Given: The exact one-quadrant command stream from the public regression.
    When: Replay it in a fresh native session without the Forge engine.
    Then: The same invalid Small edit is rejected without the Forge engine.
    """
    source, command = native_case("rounded_cross_replay_source")
    with forge_session(source, command) as (forge, backend):
        forge.execute(_model(1, False))
        commands = [c.to_dict() for c in backend.last_commands]
    output, command = native_case("rounded_cross_native_replay")
    (output / "commands.json").write_text(json.dumps(commands, indent=2))
    with native_session(output, command) as backend:
        sketch_id = None
        for index, item in enumerate(commands):
            name, params = item["command"], item["params"]
            result = native_query(backend, name, params)
            if name == "sketch.create":
                sketch_id = result["sketch"]
            if name in (
                "sketch.line",
                "sketch.constraint.fix",
                "sketch.fillet",
                "sketch.mirror",
            ):
                inspected = native_query(
                    backend, "sketch.inspect", {"sketch": sketch_id}
                )
                (output / f"stage-{index}.json").write_text(
                    json.dumps({"result": result, "inspect": inspected}, indent=2)
                )
                print(name, json.dumps(result))
                print("Stage constraints:", json.dumps(inspected.get("constraints")))
        assert sketch_id is not None
        _verify(backend, native_query, sketch_id, output, "initial", _ROWS[0], 1)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        _edit_saved(backend, native_query, sketch_id, output, 1, reject_small=True)
