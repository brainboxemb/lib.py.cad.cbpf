"""Verify native fixed-diagonal slots and associative consumer copies."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    Axis,
    Box,
    Faces,
    Parameter,
    Sketch,
    SlotCenterPoint2D,
    SlotCenterToCenter2D,
    SlotOverall2D,
    Vector,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_mft_diagonal_slots_follow_saved_pitch():
    """Exercise the exact consumer seed, linear row and three mirrors."""
    output, command = _runtime("mft_symbolic_diagonal_slots")
    pitch = Parameter("pitch_mm", 96)
    board = Box(800, 800, 18)
    with Sketch("Clamp slots", plane=board.face(Faces.TOP)) as slots:
        seed = SlotCenterToCenter2D(
            (0, 0), (80 / math.sqrt(2), 80 / math.sqrt(2)), 24
        ).move(x=pitch, y=pitch)
        row = slots.linear_pattern(
            seed,
            count=2,
            spacing=2 * math.sqrt(2) * pitch - 80,
            direction=Vector(1, 1, 0),
        )
        left = slots.mirror(row, Axis.Y)
        slots.mirror(row, Axis.X)
        slots.mirror(left, Axis.X)
    model = ModelIR(((board - slots.extrude(through_all=True)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            (sketch_id,) = result.created_sketches
            original_ids = _verify(forge, backend, sketch_id, 96)
            extrusions = [
                item.to_dict()["params"]
                for item in backend.last_commands
                if item.to_dict()["command"] == "solid.extrude"
            ]
            assert len(extrusions) == 1
            assert extrusions[0]["through_all"] is True
            assert extrusions[0]["operation"] == "cut"
            assert "distance" not in extrusions[0]
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _verify(fresh, reopened, sketch_id, 96) == original_ids
            for value in (105, 118):
                change = _query(
                    reopened,
                    "parameters.change",
                    {"name": "pitch_mm", "expression": value},
                )
                assert change["errors"] == []
                assert _verify(fresh, reopened, sketch_id, value) == original_ids
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify(forge, backend, sketch_id, pitch):
    """Check all eight independent expected cap pairs and the final cut."""
    observed = _query(backend, "sketch.inspect", {"sketch": sketch_id})
    boundary = [c for c in observed["curves"] if not c.get("construction")]
    curves = {c["id"]: c for c in boundary}
    assert len(curves) == 32
    assert len(observed["profiles"]) == 8
    area = 80 * 24 + math.pi * 12**2
    delta = 80 / math.sqrt(2)
    expected = [
        ((sx * a, sy * a), (sx * b, sy * b))
        for sx in (-1, 1)
        for sy in (-1, 1)
        for a, b in ((pitch, pitch + delta), (3 * pitch - delta, 3 * pitch))
    ]
    for profile in observed["profiles"]:
        assert profile["area_mm2"] == pytest.approx(area)
        assert not profile["holes"]
        edges = [curves[key] for key in profile["curves"]]
        caps = [c for c in edges if c["type"] == "arc"]
        lines = [c for c in edges if c["type"] == "line"]
        assert len(caps) == len(lines) == 2
        assert all(c["radius"] == pytest.approx(12) for c in caps)
        assert all(
            math.dist(c["start_at"], c["end_at"]) == pytest.approx(80) for c in lines
        )
        pair = sorted(tuple(c["center_at"]) for c in caps)
        match = next(
            (
                item
                for item in expected
                if all(
                    math.dist(a, b) < 1e-5
                    for a, b in zip(pair, sorted(item), strict=True)
                )
            ),
            None,
        )
        assert match is not None, (pair, expected)
        expected.remove(match)
    assert not expected
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx((800 * 800 - 8 * area) * 18)
    return set(curves)


@pytest.mark.parametrize(
    "kind,angle,symbolic_width",
    [
        ("center_to_center", 30, False),
        ("center_to_center", 0, False),
        ("overall", -30, True),
        ("center_point", 135, True),
    ],
)
def test_rigid_slot_translation_constructor_and_orientation(
    kind, angle, symbolic_width
):
    """Keep local endpoint geometry, including negative slopes and width edits."""
    output, command = _runtime(f"rigid_slot_{kind}_{angle}")
    x = Parameter("x_mm", 100)
    y = Parameter("y_mm", 120)
    width = Parameter("width_mm", 24) if symbolic_width else 24
    direction = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    dx, dy = direction
    if kind == "overall":
        profile = SlotOverall2D((0, 0), (104 * dx, 104 * dy), width)
    elif kind == "center_point":
        profile = SlotCenterPoint2D((0, 0), (40 * dx, 40 * dy), width)
    else:
        profile = SlotCenterToCenter2D((0, 0), (80 * dx, 80 * dy), width)
    model = ModelIR((profile.move(x=x, y=y).extrude(5).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        identities = _verify_single(
            forge, backend, sketch_id, kind, direction, 100, 120, 24
        )
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        edits = [("x_mm", 145), ("y_mm", 170)]
        if symbolic_width:
            edits.append(("width_mm", 20))
        for name, value in edits:
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
        assert (
            _verify_single(
                fresh,
                reopened,
                sketch_id,
                kind,
                direction,
                145,
                170,
                20 if symbolic_width else 24,
            )
            == identities
        )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _verify_single(forge, backend, sketch, kind, direction, x, y, width):
    radius = width / 2
    if kind == "overall":
        distances = (radius, 104 - radius)
    elif kind == "center_point":
        distances = (-40, 40)
    else:
        distances = (0, 80)
    dx, dy = direction
    expected = sorted((x + t * dx, y + t * dy) for t in distances)
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["dof"] == 0
    boundary = [c for c in observed["curves"] if not c.get("construction")]
    assert len(boundary) == 4
    arcs = [c for c in boundary if c["type"] == "arc"]
    assert len(arcs) == 2
    assert all(c["radius"] == pytest.approx(radius) for c in arcs)
    actual = sorted(tuple(c["center_at"]) for c in arcs)
    for center, wanted in zip(actual, expected, strict=True):
        assert center == pytest.approx(wanted, abs=1e-6)
    area = (distances[1] - distances[0]) * width + math.pi * radius**2
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(area * 5)
    return {c["id"] for c in boundary}
