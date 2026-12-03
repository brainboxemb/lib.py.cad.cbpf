"""Native tube family examples and dimension/anchor qualification."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Axis, OvalTube, Parameter, RectTube, Tube
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("case", ["tube_round", "tube_rect", "tube_oval"])
def test_documented_tube_family(case):
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        width, depth = {
            "tube_round": (40, 40),
            "tube_rect": (80, 50),
            "tube_oval": (60, 40),
        }[case]
        assert body.minimum == pytest.approx((-width / 2, -depth / 2, -15))
        assert body.maximum == pytest.approx((width / 2, depth / 2, 15))
        assert body.volume_mm3 == pytest.approx(_volume(case, width, depth, 2, 30))
        commands = [item.to_dict()["command"] for item in backend.last_commands]
        assert commands.count("solid.shell") == 1
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body)],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize("axis", [Axis.X, Axis.Y, Axis.Z])
def test_native_round_tube_axis_anchor_and_saved_edits(axis):
    output, command = _runtime("tube_axis_" + axis.value)
    shape = Tube(
        d=Parameter("diameter_mm", 40),
        wall=Parameter("wall_mm", 2),
        h=Parameter("height_mm", 30),
        axis=axis,
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        _round_bounds(forge, axis, 40, 30, 2)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value in (("diameter_mm", 44), ("height_mm", 36), ("wall_mm", 3)):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        _round_bounds(fresh, axis, 44, 36, 3)
        fresh.save(output / "edited.sc")


@pytest.mark.parametrize("case", ["tube_rect", "tube_oval"])
def test_native_tube_noncentral_anchor_and_saved_edits(case):
    output, command = _runtime(case + "_anchor")
    factory = RectTube if case == "tube_rect" else OvalTube
    shape = factory(
        Parameter("width_mm", 60),
        Parameter("depth_mm", 40),
        Parameter("wall_mm", 2),
        Parameter("height_mm", 30),
        anchor=Anchor.FRONT_TOP_RIGHT,
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        _noncentral_bounds(forge, case, 60, 40, 2, 30)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value in (
            ("width_mm", 64),
            ("depth_mm", 42),
            ("height_mm", 36),
            ("wall_mm", 3),
        ):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        _noncentral_bounds(fresh, case, 64, 42, 3, 36)
        fresh.save(output / "edited.sc")


def _round_bounds(forge, axis, diameter, height, wall):
    (body,) = forge.measure()
    sizes = [diameter] * 3
    sizes["XYZ".index(axis.value)] = height
    assert body.closed
    assert body.minimum == pytest.approx((-sizes[0], 0, -sizes[2]))
    assert body.maximum == pytest.approx((0, sizes[1], 0))
    assert body.volume_mm3 == pytest.approx(
        _volume("tube_round", diameter, diameter, wall, height)
    )


def _noncentral_bounds(forge, case, width, depth, wall, height):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-width, 0, -height), abs=1e-4)
    assert body.maximum == pytest.approx((0, depth, 0), abs=1e-4)
    assert body.volume_mm3 == pytest.approx(_volume(case, width, depth, wall, height))


def _volume(case, width, depth, wall, height):
    if case == "tube_rect":
        return (width * depth - (width - 2 * wall) * (depth - 2 * wall)) * height
    # Independent Simpson quadrature of the ellipse circumference. Its inward
    # parallel area follows A - P*t + pi*t^2 below the min curvature radius.
    a, b = width / 2, depth / 2
    count = 4096
    step = (math.pi / 2) / count
    values = [
        math.hypot(a * math.sin(i * step), b * math.cos(i * step))
        for i in range(count + 1)
    ]
    perimeter = (
        4
        * step
        / 3
        * (values[0] + values[-1] + 4 * sum(values[1:-1:2]) + 2 * sum(values[2:-1:2]))
    )
    return (perimeter * wall - math.pi * wall**2) * height
