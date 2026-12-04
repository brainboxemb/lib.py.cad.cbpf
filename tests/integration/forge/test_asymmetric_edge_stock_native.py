"""Valid asymmetric Edge stock native saved-edit investigation (#403)."""

import json
import math

import pytest

from forge import (
    Axis,
    Close,
    Direction,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Sketch,
    Start,
    cadmath,
)
from forge.ir.model import ModelIR
from forge.shared.diagnostics import ForgeError

_ROWS = ((80, 4, 3, 6), (60, 2, 2, 4), (100, 6, 4, 10))
_KEYS = ("size_mm", "wall_mm", "base_depth_mm", "guide_depth_mm")


def _half(h, a, top, bottom, ro, ri):
    return Path2D(
        [
            Start(0, h),
            LineTo(a, h),
            LineTo(a, top, radius=ro),
            LineTo(h, top, radius=ri),
            LineTo(h, bottom, radius=ro),
            LineTo(a, bottom, radius=ro),
            LineTo(a, -h, radius=ri),
            LineTo(0, -h, radius=ro),
            Close(),
        ]
    )


def _reordered_half(h, a, top, bottom, ro, ri):
    """Same half contour, only the starting vertex/fillet order changes."""
    return Path2D(
        [
            Start(a, top, radius=ri),
            LineTo(h, top),
            LineTo(h, bottom, radius=ro),
            LineTo(a, bottom, radius=ro),
            LineTo(a, -h, radius=ri),
            LineTo(0, -h, radius=ro),
            LineTo(0, h),
            LineTo(a, h),
            Close(radius=ro),
        ]
    )


def _full(h, a, top, bottom, ro, ri):
    return Path2D(
        [
            Start(-a, h, radius=ro),
            LineTo(a, h),
            LineTo(a, top, radius=ro),
            LineTo(h, top, radius=ri),
            LineTo(h, bottom, radius=ro),
            LineTo(a, bottom, radius=ro),
            LineTo(a, -h, radius=ri),
            LineTo(-a, -h, radius=ro),
            LineTo(-a, bottom, radius=ro),
            LineTo(-h, bottom, radius=ri),
            LineTo(-h, top, radius=ro),
            LineTo(-a, top, radius=ro),
            Close(radius=ri),
        ]
    )


def _inner_cap(variant):
    if variant.endswith("-fixed"):
        return 8
    if variant.endswith("-same-small"):
        return 8.8734375
    return 10


def _model(variant, row):
    size, wall, base, guide = (
        Parameter(name, value) for name, value in zip(_KEYS, row, strict=True)
    )
    fit = Parameter("fit_mm", 0.25)
    h = size / 2
    a = 12.6265625 + fit + wall
    top = fit - 1.395 + wall
    bottom = -10.8852578125 - fit - wall
    ro = cadmath.min(6, (10.8852578125 - 1.395) / 2 + fit + wall - 0.01)
    ri = cadmath.min(
        _inner_cap(variant),
        cadmath.min(h - a, h - cadmath.max(cadmath.abs(top), cadmath.abs(bottom)))
        - ro
        - 0.25,
    )
    with Sketch("Rounded stock", plane=Plane.XZ, offset=base) as stock:
        if variant == "full":
            _full(h, a, top, bottom, ro, ri)
        else:
            profile = _reordered_half if variant.endswith("-reordered") else _half
            right = profile(h, a, top, bottom, ro, ri)
            if variant.startswith("mirror"):
                stock.mirror(right, Axis.Y)
    return ModelIR(
        (stock.extrude(base + guide, dir=Direction.NEGATIVE, name="Edge").to_ir(),)
    )


def _expected(row, variant):
    size, wall, base, guide = row
    h = size / 2
    a = 12.6265625 + 0.25 + wall
    top = 0.25 - 1.395 + wall
    bottom = -10.8852578125 - 0.25 - wall
    ro = min(6, (10.8852578125 - 1.395) / 2 + 0.25 + wall - 0.01)
    ri = min(
        _inner_cap(variant), min(h - a, h - max(abs(top), abs(bottom))) - ro - 0.25
    )
    assert (
        min(
            h - a - ro - ri,
            h - top - ro - ri,
            h + bottom - ro - ri,
            top - bottom - 2 * ro,
            a - ro,
        )
        > 0
    )
    area = 4 * h * a + 2 * (h - a) * (top - bottom)
    area += (1 - math.pi / 4) * (4 * ri**2 - 8 * ro**2)
    half = variant.startswith("half")
    return (
        area * (base + guide) / (2 if half else 1),
        (0 if half else -h, -base, -h),
        (h, guide, h),
        sorted([ro] * (4 if half else 8) + [ri] * (2 if half else 4)),
    )


def _verify(backend, query, sketch, output, label, row, variant):
    inspected = query(backend, "sketch.inspect", {"sketch": sketch})
    (output / f"sketch-{label}.json").write_text(json.dumps(inspected, indent=2))
    (body,) = backend.measure()
    volume, minimum, maximum, radii = _expected(row, variant)
    assert body.closed
    assert body.minimum == pytest.approx(minimum, abs=1e-5)
    assert body.maximum == pytest.approx(maximum, abs=1e-5)
    assert body.volume_mm3 == pytest.approx(volume, abs=1e-4, rel=0)
    arcs = [
        curve["radius"]
        for curve in inspected["curves"]
        if curve["type"] == "arc" and not curve.get("construction")
    ]
    assert sorted(arcs) == pytest.approx(radii, abs=1e-5)
    return inspected


def _edit(backend, query, sketch, output, variant, initial, edits):
    query(backend, "doc.open", {"path": str(output / "model.sc")})
    last = _verify(backend, query, sketch, output, "reopen", _ROWS[initial], variant)
    for index, row in enumerate(edits):
        changes = dict(zip(_KEYS, _ROWS[row], strict=True))
        try:
            response = query(backend, "parameters.change", {"changes": changes})
        except ForgeError:
            print("Failed target row:", changes)
            print("Last successful constraints:", json.dumps(last.get("constraints")))
            print("Native stream:", (output / "commands.json").read_text())
            raise
        (output / f"edit-{index}.json").write_text(json.dumps(response, indent=2))
        if response["errors"]:
            print("Last successful constraints:", json.dumps(last.get("constraints")))
            print("Native stream:", (output / "commands.json").read_text())
        assert response["errors"] == [], response
        last = _verify(backend, query, sketch, output, str(index), _ROWS[row], variant)
    backend.save(output / "restored.sc")


@pytest.mark.parametrize(
    ("variant", "initial", "edits"),
    [
        ("half", 0, (1, 2, 0)),
        ("mirror", 0, (1, 2, 0)),
        ("full", 0, (1, 2, 0)),
        ("mirror", 0, (2, 0)),
        ("mirror", 2, (1, 2)),
        ("mirror", 1, (2, 0, 1)),
        ("half", 0, (1, 0, 2, 0)),
        ("mirror", 0, (1, 0, 2, 0)),
        ("half-fixed", 0, (1, 2, 0)),
        ("mirror-fixed", 0, (1, 2, 0)),
        ("half-reordered", 0, (1, 2, 0)),
        ("mirror-reordered", 0, (1, 2, 0)),
        ("half-same-small", 0, (1, 2, 0)),
        ("mirror-same-small", 0, (1, 2, 0)),
    ],
)
def test_asymmetric_edge_stock_saved_round_trip(
    variant, initial, edits, native_case, forge_session, native_session, native_query
):
    """Given: The original valid asymmetric stock with all positive tangent gaps.
    When: Save/reopen and edit the actual size, wall, base and guide rows.
    Then: Every row retains exact geometry and native sketch fillets.
    """
    name = f"edge_stock_{variant}_{initial}_{'_'.join(map(str, edits))}"
    output, command = native_case(name)
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(_model(variant, _ROWS[initial]))
        (sketch,) = result.created_sketches
        commands = [c.to_dict() for c in backend.last_commands]
        (output / "commands.json").write_text(json.dumps(commands, indent=2))
        assert sum(c["command"] == "sketch.mirror" for c in commands) == (
            variant.startswith("mirror")
        )
        assert sum(c["command"] == "sketch.fillet" for c in commands) == (
            12 if variant == "full" else 6
        )
        _verify(
            backend, native_query, sketch, output, "initial", _ROWS[initial], variant
        )
        forge.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        _edit(backend, native_query, sketch, output, variant, initial, edits)


def test_asymmetric_edge_stock_raw_native_replay(
    native_case, forge_session, native_session, native_query
):
    """Given: The exact native stream for the mirrored asymmetric stock.
    When: Replay without Forge execution, then save/reopen and edit.
    Then: The valid stock remains editable through every original row.
    """
    source, command = native_case("edge_stock_replay_source")
    with forge_session(source, command) as (forge, backend):
        forge.execute(_model("mirror", _ROWS[0]))
        commands = [c.to_dict() for c in backend.last_commands]
    output, command = native_case("edge_stock_raw_native_replay")
    (output / "commands.json").write_text(json.dumps(commands, indent=2))
    with native_session(output, command) as backend:
        sketch = None
        for index, item in enumerate(commands):
            name, params = item["command"], item["params"]
            response = native_query(backend, name, params)
            if name == "sketch.create":
                sketch = response["sketch"]
            if name in ("sketch.line", "sketch.fillet", "sketch.mirror"):
                inspected = native_query(backend, "sketch.inspect", {"sketch": sketch})
                (output / f"stage-{index}.json").write_text(
                    json.dumps({"response": response, "inspect": inspected}, indent=2)
                )
                print(name, json.dumps(response))
                print("Stage constraints:", json.dumps(inspected.get("constraints")))
        assert sketch is not None
        _verify(backend, native_query, sketch, output, "initial", _ROWS[0], "mirror")
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        _edit(backend, native_query, sketch, output, "mirror", 0, (1, 2, 0))


@pytest.mark.parametrize("inner_first", [False, True])
def test_asymmetric_edge_stock_batched_native_fillets(
    inner_first, native_case, forge_session, native_session, native_query
):
    """Given: The exact half contour and its two repeated radius expressions.
    When: Apply native multi-corner fillets, then the original saved edits.
    Then: Preserve the exact geometry and determine whether grouping helps.
    """
    order = "inner_first" if inner_first else "outer_first"
    source, command = native_case(f"edge_stock_batch_source_{order}")
    with forge_session(source, command) as (forge, backend):
        forge.execute(_model("half", _ROWS[0]))
        original = [c.to_dict() for c in backend.last_commands]
    groups = {}
    for item in original:
        if item["command"] == "sketch.fillet":
            params = item["params"]
            groups.setdefault(params["radius"], []).append(
                {"a": params["a"], "b": params["b"]}
            )
    assert [len(points) for points in groups.values()] == [4, 2]
    items = list(groups.items())
    if inner_first:
        items.reverse()
    commands = []
    emitted = False
    for item in original:
        if item["command"] != "sketch.fillet":
            commands.append(item)
        elif not emitted:
            commands.extend(
                {
                    "command": "sketch.fillet",
                    "params": {"radius": radius, "points": points},
                }
                for radius, points in items
            )
            emitted = True
    output, command = native_case(f"edge_stock_batch_{order}")
    (output / "commands.json").write_text(json.dumps(commands, indent=2))
    with native_session(output, command) as backend:
        sketch = None
        for item in commands:
            name, params = item["command"], item["params"]
            response = native_query(backend, name, params)
            if name == "sketch.create":
                sketch = response["sketch"]
            if name == "sketch.fillet":
                print("Grouped native fillet:", json.dumps(response))
        assert sketch is not None
        _verify(backend, native_query, sketch, output, "initial", _ROWS[0], "half")
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        _edit(backend, native_query, sketch, output, "half", 0, (1, 2, 0))
