"""Qualify the retained closed HUB75 guide using existing exact ArcTo and mirror."""

import json
import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    ArcTo,
    Axis,
    Box,
    Close,
    Faces,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Sketch,
    Start,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

FIXTURE = Path(__file__).parent / "fixtures" / "hub75_closed_guide.json"


@pytest.mark.parametrize("symbolic", [False, True])
def test_existing_closed_guide_and_mirror_of_mirror(symbolic):
    """Test the existing exact closed-curve mirror contract before extending it."""
    output, command = _runtime(f"hub75_closed_guide_{symbolic}")
    data = json.loads(FIXTURE.read_text())
    assert data["source_blob"] == "a33efc1531e6e14116bd667f584ff9bb5659c0a7"
    edges = data["edges"]
    scale = Parameter("scale_ratio", 1, unit="") if symbolic else 1
    with Sketch("Guide quadrants", plane=Plane.XZ) as sketch:
        seed = _guide(edges, scale)
        left = sketch.mirror(seed, Axis.Y)
        sketch.mirror(seed, Axis.X)
        sketch.mirror(left, Axis.X)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((sketch.to_ir(),)))
            (sketch_id,) = result.created_sketches
            identities = _verify(backend, sketch_id, edges, 1)
            assert not forge.measure()
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _verify(reopened, sketch_id, edges, 1) == identities
            if symbolic:
                for scale in (0.9, 1.1):
                    change = _query(
                        reopened,
                        "parameters.change",
                        {"name": "scale_ratio", "expression": scale},
                    )
                    assert change["errors"] == []
                    assert _verify(reopened, sketch_id, edges, scale) == identities
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


@pytest.mark.parametrize("independent", [False, True])
def test_closed_guide_native_join_and_saved_edits(independent):
    """Join all four curved regions to one base in one native feature."""
    output, command = _runtime(f"hub75_closed_guide_join_{independent}")
    edges = json.loads(FIXTURE.read_text())["edges"]
    scale = Parameter("scale_ratio", 1, unit="")
    height = Parameter("guide_height_mm", 3)
    base = Box(100, 4, 100, name="Base")
    with Sketch("Guide quadrants", plane=base.face(Faces.FRONT)) as sketch:
        seed = _guide(edges, scale)
        if independent:
            left = seed.copy().mirror(Axis.Y)
            seed.copy().mirror(Axis.X)
            left.copy().mirror(Axis.X)
        else:
            left = sketch.mirror(seed, Axis.Y)
            sketch.mirror(seed, Axis.X)
            sketch.mirror(left, Axis.X)
    picks = [(sx * 25, sy * 12) for sx in (-1, 1) for sy in (-1, 1)]
    extrusion = sketch.extrude(height, profiles=picks if independent else None)
    model = ModelIR(((base + extrusion).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            (sketch_id,) = result.created_sketches
            identities = _verify(backend, sketch_id, edges, 1)
            _verify_join(forge, edges, 1, 3)
            commands = [c.to_dict() for c in backend.last_commands]
            (extrude,) = [c for c in commands if c["command"] == "solid.extrude"]
            assert extrude["params"]["operation"] == "join"
            assert len(extrude["params"]["targets"]) == 1
            assert not any(c["command"] == "solid.combine" for c in commands)
            if independent:
                assert not sketch.to_ir().patterns
                assert len(sketch.to_ir().entities) == 4
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _verify(reopened, sketch_id, edges, 1) == identities
            _verify_join(fresh, edges, 1, 3)
            for name, value in (("scale_ratio", 1.1), ("guide_height_mm", 5)):
                change = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
            assert _verify(reopened, sketch_id, edges, 1.1) == identities
            _verify_join(fresh, edges, 1.1, 5)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify_join(forge, edges, scale, height):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        100 * 4 * 100 + 4 * _area(edges) * scale**2 * height, abs=1e-4, rel=0
    )


def _guide(edges, scale):
    def point(p):
        return tuple(v * scale for v in p)

    elements = [Start(*point(edges[0]["start"]))]
    for i, edge in enumerate(edges[:-1], 1):
        if "through" in edge:
            elements.append(
                ArcTo(
                    through=point(edge["through"]),
                    end=point(edge["end"]),
                    name=f"arc{i}",
                )
            )
        else:
            elements.append(LineTo(*point(edge["end"]), name=f"line{i}"))
    elements.append(Close(name="close"))
    return Path2D(elements)


def _verify(backend, sketch, edges, scale):
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    frame = observed["world_plane"]
    assert frame["x_dir"] == pytest.approx((1, 0, 0))
    assert frame["y_dir"] == pytest.approx((0, 0, 1))
    normal = [c for c in observed["curves"] if not c.get("construction")]
    assert len(normal) == 40
    assert sum(c["type"] == "arc" for c in normal) == 24
    assert sum(c["type"] == "line" for c in normal) == 16
    assert len(observed["profiles"]) == 4
    area = _area(edges) * scale**2
    for profile in observed["profiles"]:
        assert profile["area_mm2"] == pytest.approx(area, abs=1e-5, rel=0)
        assert not profile["holes"]
        assert len(profile["curves"]) == 10
    remaining = list(normal)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for edge in edges:

                def transform(p):
                    return (sx * scale * p[0], sy * scale * p[1])

                a, b = transform(edge["start"]), transform(edge["end"])
                matches = [
                    c
                    for c in remaining
                    if c["type"] == ("arc" if "center" in edge else "line")
                    and _same_endpoints(c, a, b)
                ]
                (curve,) = matches
                remaining.remove(curve)
                if "center" in edge:
                    center = transform(edge["center"])
                    assert curve["center_at"] == pytest.approx(center, abs=1e-5)
                    assert curve["radius"] == pytest.approx(math.dist(a, center))
    assert not remaining
    return {curve["id"] for curve in normal}


def _same_endpoints(curve, a, b):
    start, end = curve["start_at"], curve["end_at"]
    return (math.dist(start, a) < 1e-5 and math.dist(end, b) < 1e-5) or (
        math.dist(start, b) < 1e-5 and math.dist(end, a) < 1e-5
    )


def _area(edges):
    """Independent Green's theorem integral from retained centers and sweep."""
    total = 0.0
    for edge in edges:
        a, b = edge["start"], edge["end"]
        cross = a[0] * b[1] - a[1] * b[0]
        if "center" not in edge:
            total += cross / 2
            continue
        cx, cy = edge["center"]
        angles = [math.atan2(p[1] - cy, p[0] - cx) for p in (a, edge["through"], b)]
        start, middle, end = angles
        sweep = (end - start) % math.tau
        if (middle - start) % math.tau > sweep:
            sweep -= math.tau
        radius = math.dist(a, (cx, cy))
        total += (cross + radius**2 * (sweep - math.sin(sweep))) / 2
    return abs(total)
