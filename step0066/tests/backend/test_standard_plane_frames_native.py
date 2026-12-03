"""Independent native geometry and standard sketch frame qualification."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    ArcTo,
    Axis,
    Circle2D,
    Close,
    Direction,
    Down,
    Edges,
    Left,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Right,
    Sketch,
    Start,
    Up,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("plane", list(Plane))
@pytest.mark.parametrize("direction", list(Direction))
def test_standard_plane_direction_and_native_vertices(plane, direction):
    output, command = _runtime(f"standard_plane_{plane.value}_{direction.value}")
    height = Parameter("depth_mm", 10)
    with Sketch("Asymmetric profile", plane=plane) as sketch:
        _profile()
    model = sketch.extrude(height, dir=direction)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        (sketch_id,) = result.created_sketches
        (body,) = forge.measure()
        _verify_axes(backend, sketch_id, plane)
        _verify_prism(backend, body, plane, direction, 10)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "depth_mm", "expression": 16}
        )
        assert changed["errors"] == []
        (edited,) = fresh.measure()
        _verify_axes(reopened, sketch_id, plane)
        _verify_prism(reopened, edited, plane, direction, 16)
        fresh.save(output / "edited.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("plane", list(Plane))
def test_profile_pick_stays_local(plane):
    output, command = _runtime(f"standard_plane_profile_pick_{plane.value}")
    with Sketch(plane=plane) as sketch:
        _profile()
        Circle2D(d=4).move(40, 30)
    model = sketch.extrude(10, profiles=[(4, 4)])
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        (body,) = forge.measure()
        _verify_axes(backend, result.created_sketches[0], plane)
        _verify_prism(backend, body, plane, Direction.POSITIVE, 10)


@pytest.mark.parametrize("plane", list(Plane))
def test_named_endpoint_on_new_standard_frames(plane):
    output, command = _runtime(f"standard_plane_named_{plane.value}")
    with Sketch(plane=plane) as sketch:
        _profile()
    model = sketch.extrude(10, dir=Direction.BOTH)
    model = model.chamfer(1, edges=Edges.at_end("bottom"))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        _verify_axes(backend, result.created_sketches[0], plane)
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx((172 - 0.5) * 10)


def test_xz_arc_keeps_local_geometry():
    output, command = _runtime("standard_plane_xz_arc")
    with Sketch(plane=Plane.XZ) as sketch:
        Path2D(
            [
                Start(0, 0),
                LineTo(20, 0),
                ArcTo(through=(10, 10), end=(0, 0)),
                Close(),
            ]
        )
    model = sketch.extrude(5)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        _verify_axes(backend, result.created_sketches[0], Plane.XZ)
        (body,) = forge.measure()
        assert body.closed
        assert body.minimum == pytest.approx((0, -5, 0), abs=1e-6)
        assert body.maximum == pytest.approx((20, 0, 10), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(250 * math.pi)



@pytest.mark.parametrize("kind", ["linear", "mirror"])
def test_xz_sketch_patterns_use_local_directions(kind):
    output, command = _runtime("standard_plane_xz_pattern_" + kind)
    with Sketch(plane=Plane.XZ) as sketch:
        seed = Circle2D(d=4).move(5, 6)
        if kind == "linear":
            sketch.linear_pattern(seed, count=3, spacing=10, direction=Axis.Y)
            expected = {(5, 6), (5, 16), (5, 26)}
        else:
            sketch.mirror(seed, Axis.X)
            expected = {(5, 6), (5, -6)}
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((sketch.to_ir(),)))
        (sketch_id,) = result.created_sketches
        _verify_axes(backend, sketch_id, Plane.XZ)
        observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})
        centers = {
            tuple(round(v, 6) for v in curve["center_at"])
            for curve in observed["curves"]
            if curve["type"] == "circle"
        }
        assert centers == expected
        assert forge.measure() == ()
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _profile():
    return Path2D(
        [
            Start(0, 0),
            Right(20, name="bottom"),
            Up(5),
            Left(12),
            Up(9),
            Left(8),
            Down(14),
            Close(),
        ]
    )


def _verify_axes(backend, sketch_id, plane):
    observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})["world_plane"]
    u, v = {
        Plane.XY: ((1, 0, 0), (0, 1, 0)),
        Plane.XZ: ((1, 0, 0), (0, 0, 1)),
        Plane.YZ: ((0, 1, 0), (0, 0, 1)),
    }[plane]
    assert observed["origin"] == pytest.approx((0, 0, 0))
    assert observed["x_dir"] == pytest.approx(u)
    assert observed["y_dir"] == pytest.approx(v)


def _verify_prism(backend, body, plane, direction, height):
    lo, hi = {
        Direction.POSITIVE: (0, height),
        Direction.NEGATIVE: (-height, 0),
        Direction.BOTH: (-height / 2, height / 2),
    }[direction]
    local = ((0, 0), (20, 0), (20, 5), (8, 5), (8, 14), (0, 14))
    expected = set()
    for u, v in local:
        for w in (lo, hi):
            expected.add(
                {
                    Plane.XY: (u, v, w),
                    Plane.XZ: (u, -w, v),
                    Plane.YZ: (w, u, v),
                }[plane]
            )
    assert body.closed
    assert body.volume_mm3 == pytest.approx(172 * height)
    assert body.minimum == pytest.approx(
        tuple(min(p[i] for p in expected) for i in range(3))
    )
    assert body.maximum == pytest.approx(
        tuple(max(p[i] for p in expected) for i in range(3))
    )
    edges = _query(backend, "model.edges", {"body": body.name})["edges"]
    observed = {
        tuple(round(v, 6) for v in edge[key])
        for edge in edges
        for key in ("start", "end")
        if edge[key] is not None
    }
    assert observed == expected
