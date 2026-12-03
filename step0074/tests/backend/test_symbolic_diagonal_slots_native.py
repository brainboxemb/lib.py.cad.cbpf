"""Verify native fixed-diagonal slots and associative consumer copies."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Axis, Box, Faces, Parameter, Sketch, SlotCenterToCenter2D, Vector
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
            seed, count=2, spacing=2 * math.sqrt(2) * pitch - 80,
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
            (output / "session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _verify(fresh, reopened, sketch_id, 96) == original_ids
            for value in (105, 118):
                change = _query(
                    reopened, "parameters.change",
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
            math.dist(c["start_at"], c["end_at"]) == pytest.approx(80)
            for c in lines
        )
        pair = sorted(tuple(c["center_at"]) for c in caps)
        match = next(
            (
                item for item in expected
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
