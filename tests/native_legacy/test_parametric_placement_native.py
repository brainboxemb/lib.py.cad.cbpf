"""Independent consumer and native edit tests for parametric placement."""

import ast
import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import Anchor, Axis, Box, Cylinder, Hole, Parameter, Sphere, Vector
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-BOX-ANCHOR-EDIT", id="TEST-SC-BOX-ANCHOR-EDIT")
def test_unmodified_consumer_bottom_box():
    output, command = _runtime("parametric_bottom_box")
    folder = Path(__file__).resolve().parents[2] / "examples/parametric_bottom_box"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        result = forge.execute(model)
        (before,) = forge.measure()
        _verify(before, (-20, -15, 0), (20, 15, 10), 12000)
        assert set(_table(backend)) == {"length_mm", "width_mm", "height_mm"}
        (box_command,) = [
            command.to_dict()
            for command in backend.last_commands
            if command.to_dict()["command"] == "solid.box"
        ]
        params = box_command["params"]
        assert [params[key] for key in ("length", "width", "height")] == [
            "length_mm",
            "width_mm",
            "height_mm",
        ]
        x, y, z = params["center"]
        assert (x, y) == (0, 0)
        assert isinstance(z, str)
        dependencies = {
            node.id
            for node in ast.walk(ast.parse(z, mode="eval"))
            if isinstance(node, ast.Name)
        }
        assert dependencies == {"height_mm"}
        forge.save(design)
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design)})
        _verify(fresh.measure()[0], (-20, -15, 0), (20, 15, 10), 12000)
        for name, value, low, high, volume in (
            ("length_mm", 50, (-25, -15, 0), (25, 15, 10), 15000),
            ("width_mm", 36, (-25, -18, 0), (25, 18, 10), 18000),
            ("height_mm", 14, (-25, -18, 0), (25, 18, 14), 25200),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            assert changed["recomputed"] >= 1
            _verify(fresh.measure()[0], low, high, volume)
        assert set(_table(reopened)) == {"length_mm", "width_mm", "height_mm"}
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(before)],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("kind", ["box", "sphere", "cylinder_x", "cylinder_diag"])
def test_symbolic_primitive_anchor_edit(kind):
    output, command = _runtime("anchor_edit_" + kind)
    size = Parameter("size_mm", 10)
    if kind == "box":
        shape = Box(size, 30, 20, anchor=Anchor.FRONT_TOP_RIGHT)
        low, high = (-14, 0, -20), (0, 30, 0)
        volume = 14 * 30 * 20
    elif kind == "sphere":
        shape = Sphere(size, anchor=Anchor.BACK_BOTTOM_LEFT)
        low, high = (0, -28, 0), (28, 0, 28)
        volume = 4 * math.pi * 14**3 / 3
    elif kind == "cylinder_x":
        shape = Cylinder(d=size, h=20, axis=Axis.X, anchor=Anchor.BOTTOM)
        low, high = (-10, -7, 0), (10, 7, 14)
        volume = math.pi * 7**2 * 20
    else:
        shape = Cylinder(d=10, h=size, axis=Vector(1, 0, 1), anchor=Anchor.TOP)
        extent = (7 + 5) / math.sqrt(2)
        low, high = (-extent, -5, -2 * extent), (extent, 5, 0)
        volume = math.pi * 25 * 14
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        changed = _query(
            backend, "parameters.change", {"name": "size_mm", "expression": 14}
        )
        assert changed["errors"] == []
        _verify(forge.measure()[0], low, high, volume)
        assert set(_table(backend)) == {"size_mm"}
        forge.save(output / "model.sc")


@pytest.mark.parametrize("kind", ["alternate_anchor", "chained_at", "moved_rotate"])
def test_parametric_transform_combinations(kind):
    output, command = _runtime("placement_" + kind)
    size = Parameter("size_mm", 10)
    shift = Parameter("shift_mm", 20)
    plate = Box(20, 10, size, anchor=Anchor.BOTTOM)
    if kind == "alternate_anchor":
        shape = plate.at(z=shift, anchor=Anchor.TOP)
        low, high = (-10, -5, 16), (10, 5, 30)
    elif kind == "chained_at":
        shape = plate.move(z=shift).at(z=5)
        low, high = (-10, -5, 5), (10, 5, 19)
    else:
        shape = plate.move(x=shift).rotate(z=90)
        low, high = (25, -10, 0), (35, 10, 14)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        for name, value in (("size_mm", 14), ("shift_mm", 30)):
            changed = _query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
        _verify(forge.measure()[0], low, high, 2800)
        forge.save(output / "model.sc")


def _verify(body, low, high, volume):
    assert body.closed
    assert body.minimum == pytest.approx(low, abs=1e-6)
    assert body.maximum == pytest.approx(high, abs=1e-6)
    assert body.volume_mm3 == pytest.approx(volume)


def test_face_hole_on_parametric_bottom_anchored_box():
    output, command = _runtime("anchor_edit_hole")
    plate = Box(40, 30, Parameter("height_mm", 10), anchor=Anchor.BOTTOM)
    drilled = plate + Hole(d=6).on(plate.top)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((drilled.to_ir(),)))
        for height in (10, 14):
            changed = _query(
                backend,
                "parameters.change",
                {"name": "height_mm", "expression": height},
            )
            assert changed["errors"] == []
            _verify(
                forge.measure()[0],
                (-20, -15, 0),
                (20, 15, height),
                (1200 - math.pi * 9) * height,
            )
