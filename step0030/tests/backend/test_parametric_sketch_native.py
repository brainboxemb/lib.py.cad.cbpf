"""Native parameter edits of sketch geometry and extrusion history."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import (
    Circle2D,
    Close,
    Left,
    Parameter,
    Path2D,
    Polygon2D,
    Rectangle2D,
    Right,
    Sketch,
    Start,
    Up,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_parametric_plate():
    output, command = _runtime("parameter_plate")
    width = Parameter("width_mm", 60)
    depth = Parameter("depth_mm", 40)
    hole = Parameter("hole_mm", 8)
    height = Parameter("height_mm", 10)
    with Sketch("Plate") as sketch:
        Rectangle2D(width, depth)
        Circle2D(d=hole)
    model = ModelIR((sketch.extrude(height).to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        before = forge.measure()
        _verify_plate(before, 60, 40, 8, 10)
        assert set(_table(backend)) == {
            "width_mm",
            "depth_mm",
            "hole_mm",
            "height_mm",
        }
        forge.save(design)
        forge.screenshot(output / "preview.png")
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design)})
        _verify_plate(fresh.measure(), 60, 40, 8, 10)
        _query(
            reopened,
            "parameters.change",
            {"changes": {"width_mm": 80, "hole_mm": 12, "height_mm": 15}},
        )
        after = fresh.measure()
        _verify_plate(after, 80, 40, 12, 15)
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "execution_id": result.execution_id,
                "result": "passed",
                "bodies": [asdict(body) for body in before],
                "edited": [asdict(body) for body in after],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("kind", ["polygon", "path"])
@pytest.mark.parametrize("symbolic_width", [False, True])
def test_parametric_corner_radius(kind, symbolic_width):
    output, command = _runtime(f"parameter_{kind}_radius_{symbolic_width}")
    radius = Parameter("radius_mm", 5)
    width = Parameter("width_mm", 60) if symbolic_width else 60
    if kind == "polygon":
        profile = Polygon2D([(0, 0), (width, 0, radius), (width, 20), (0, 20)])
    else:
        profile = Path2D(
            [Start(0, 0), Right(width), Up(20, radius=radius), Left(width), Close()]
        )
    model = ModelIR((profile.extrude(10).to_ir(),))
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        (before,) = forge.measure()
        assert before.volume_mm3 == pytest.approx((1200 - (1 - math.pi / 4) * 25) * 10)
        changed = _query(
            backend, "parameters.change", {"name": "radius_mm", "expression": 8}
        )
        assert changed["errors"] == []
        (after,) = forge.measure()
        inspected = _query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
        )
        (output / "edited-sketch.json").write_text(json.dumps(inspected, indent=2))
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
        print(json.dumps({"edited_body": asdict(after), "sketch": inspected}))
        assert after.closed
        assert after.minimum == pytest.approx((0, 0, 0), abs=1e-6)
        assert after.maximum == pytest.approx((60, 20, 10), abs=1e-6)
        assert after.volume_mm3 == pytest.approx((1200 - (1 - math.pi / 4) * 64) * 10)
        if symbolic_width:
            changed = _query(
                backend, "parameters.change", {"name": "width_mm", "expression": 80}
            )
            assert changed["errors"] == []
            (wider,) = forge.measure()
            assert wider.maximum == pytest.approx((80, 20, 10), abs=1e-6)
            assert wider.volume_mm3 == pytest.approx(
                (1600 - (1 - math.pi / 4) * 64) * 10
            )
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _verify_plate(bodies, width, depth, hole, height):
    (body,) = bodies
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        (width * depth - math.pi * hole**2 / 4) * height
    )
    assert body.minimum == pytest.approx((-width / 2, -depth / 2, 0))
    assert body.maximum == pytest.approx((width / 2, depth / 2, height))
