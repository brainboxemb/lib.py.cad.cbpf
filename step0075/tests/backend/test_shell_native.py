"""Public native inward shell geometry and persistence."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Cylinder, Ellipse2D, Faces, ForgeError, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("round_body", [False, True])
def test_public_shell_saved_edits(round_body):
    output, command = _runtime("shell_round" if round_body else "shell_rect")
    height = Parameter("height_mm", 30)
    thickness = Parameter("wall_mm", 2)
    source = (
        Cylinder(d=40, h=height, name="Tube")
        if round_body
        else Box(80, 50, height, name="Tube")
    )
    body = source.shell(thickness, open=(Faces.TOP, Faces.BOTTOM))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((body.to_ir(),)))
        _verify(forge, 30, 2, round_body)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(fresh, 30, 2, round_body)
        for name, value in (("height_mm", 36), ("wall_mm", 3)):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        _verify(fresh, 36, 3, round_body)
        fresh.save(output / "edited.sc")


def test_documented_shell_box():
    output, command = _runtime("shell_box")
    folder = Path(__file__).resolve().parents[2] / "examples/shell_box"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed and body.name == "Tray"
        assert body.volume_mm3 == pytest.approx(22112)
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


def test_public_ellipse_shell_true_offset_and_saved_edits():
    output, command = _runtime("shell_ellipse")
    source = Ellipse2D(Parameter("major_mm", 60), 40).extrude(
        Parameter("height_mm", 30), name="Oval"
    )
    body = source.shell(Parameter("wall_mm", 2), open=(Faces.TOP, Faces.BOTTOM))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((body.to_ir(),)))
        _oval_geometry(forge, backend, 30, 20, 30, 2)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _oval_geometry(fresh, reopened, 30, 20, 30, 2)
        for name, value in (("wall_mm", 3), ("major_mm", 64), ("height_mm", 36)):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        _oval_geometry(fresh, reopened, 32, 20, 36, 3)
        fresh.save(output / "edited.sc")


def test_public_shell_impossible_thickness():
    output, command = _runtime("shell_impossible")
    body = Box(80, 50, 30, name="Tray").shell(40)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        with pytest.raises(ForgeError):
            forge.execute(ModelIR((body.to_ir(),)))
        assert not any(
            item.to_dict()["command"] == "solid.shell"
            for item in backend.last_commands[:-1]
        )


def _verify(forge, height, thickness, round_body):
    (body,) = forge.measure()
    assert body.closed and body.name == "Tube"
    area = (
        math.pi * (20**2 - (20 - thickness) ** 2)
        if round_body
        else 80 * 50 - (80 - 2 * thickness) * (50 - 2 * thickness)
    )
    assert body.volume_mm3 == pytest.approx(area * height)


def _oval_geometry(forge, backend, a, b, height, wall):
    (body,) = forge.measure()
    assert body.closed and body.name == "Oval"
    assert body.minimum == pytest.approx((-a, -b, 0), abs=1e-4)
    assert body.maximum == pytest.approx((a, b, height), abs=1e-4)
    # Independent Simpson quadrature of the ellipse perimeter. For wall below
    # min curvature radius, the inner parallel area is A - P*t + pi*t^2.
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
    expected = (perimeter * wall - math.pi * wall**2) * height
    assert body.volume_mm3 == pytest.approx(expected, rel=1e-5, abs=0.01)
    root = math.sqrt(0.5)
    outer = (a * root, b * root)
    scale = math.hypot(root / a, root / b)
    normal = (root / a / scale, root / b / scale)
    inner = tuple(p - wall * n for p, n in zip(outer, normal, strict=True))
    start = tuple(p - n for p, n in zip(inner, normal, strict=True))
    result = _query(
        backend,
        "view.pick",
        {
            "bodies": ["Oval"],
            "clouds": False,
            "rays": [
                {"origin": [*start, height / 2], "dir": [*normal, 0]},
                {"origin": [0, 0, -1], "dir": [0, 0, 1]},
            ],
        },
    )
    assert not result.get("warnings")
    assert result["hits"][0]["point"] == pytest.approx((*inner, height / 2), abs=0.01)
    assert result["hits"][1] is None
