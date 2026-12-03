"""Non-merge native boundary probes for consumer issues #307 and #310."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Circle2D, Faces, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("side", ["top", "bottom"])
@pytest.mark.parametrize("moved", [False, True])
def test_probe_cardinal_datum_face_frame(side, moved):
    """Compare actual native support frame against the authored datum."""
    output, command = _runtime(f"probe_datum_{side}_{moved}")
    plate = Box(100, 80, 18)
    if moved:
        plate = plate.move(x=13, y=7, z=11)
    datum = getattr(plate, side)
    frame = datum.frame()
    with Sketch("Probe", plane=plate.face(Faces[side.upper()])) as sketch:
        Circle2D(d=8).move(x=12, y=9)
    model = ModelIR(((plate - sketch.extrude(through_all=True)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        observed = _query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[-1]}
        )
        expected = {"origin": frame.point, "x_dir": frame.x, "y_dir": frame.y}
        plane = observed["plane"]
        (output / "frame-comparison.json").write_text(
            json.dumps({"expected": expected, "observed": plane}, indent=2)
        )
        print(json.dumps({"expected": expected, "observed": plane}))
        for key in ("x_dir", "y_dir"):
            assert plane[key] == pytest.approx(expected[key], abs=1e-6)
        if moved:
            assert plane["origin"] == pytest.approx((0, 0, frame.point[2]))
            assert plane["origin"] != pytest.approx(frame.point)
        else:
            assert plane["origin"] == pytest.approx(frame.point, abs=1e-6)


@pytest.mark.parametrize("angle", [30, 45])
def test_probe_symbolic_diagonal_slot_rigid_translation(angle):
    """Prove native angular and midpoint dimensions before changing Forge."""
    output, command = _runtime(f"probe_diagonal_slot_{angle}")
    length, width = 80, 24
    dx = length * math.cos(math.radians(angle))
    dy = length * math.sin(math.radians(angle))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            for name, value in (("x_mm", 100), ("y_mm", 120)):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": "mm"},
                )
            sketch = _query(
                backend, "sketch.create", {"name": "Diagonal", "plane": "XY"}
            )["sketch"]
            drawn = _query(
                backend, "sketch.draw.dimensioned",
                {
                    "command": "sketch.slot.center_to_center",
                    "params": {
                        "p0": [100, 120],
                        "p1": [100 + dx, 120 + dy],
                        "width": width,
                        "connect": False,
                    },
                    "dimensions": {"length": length, "width": width},
                    "locate": False,
                },
            )
            centre = drawn["centre_line"]
            middle = drawn["middle"]
            angular = _query(
                backend, "sketch.dimension",
                {
                    "entities": [centre, "x"],
                    "type": "angle",
                    "value": angle,
                    "scale_sketch": False,
                },
            )
            assert angular["unit"] == "deg"
            assert angular["measured"] == pytest.approx(angle)
            for direction, parameter, half in (
                ("horizontal", "x_mm", dx / 2),
                ("vertical", "y_mm", dy / 2),
            ):
                _query(
                    backend,
                    "sketch.dimension",
                    {
                        "entities": ["origin", middle],
                        "type": direction,
                        "value": f"{parameter} + {half:.15g} mm",
                        "scale_sketch": False,
                    },
                )
            before = _query(backend, "sketch.inspect", {"sketch": sketch})
            print(
                json.dumps({"drawn": drawn, "angular": angular, "inspected": before})
            )
            assert before["dof"] == 0
            assert (
                sum(not curve.get("construction") for curve in before["curves"]) == 4
            )
            _query(backend, "sketch.finish", {})
            _query(backend, "solid.extrude", {"sketch": sketch, "distance": 5})
            forge.save(output / "model.sc")
        finally:
            (output / "initial-session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            for x, y in ((100, 120), (145, 120), (145, 170)):
                for name, value in (("x_mm", x), ("y_mm", y)):
                    changed = _query(
                        reopened,
                        "parameters.change",
                        {"name": name, "expression": value},
                    )
                    assert changed["errors"] == []
                (body,) = fresh.measure()
                assert body.closed
                assert body.volume_mm3 == pytest.approx(
                    (length * width + math.pi * (width / 2) ** 2) * 5
                )
                assert body.minimum == pytest.approx(
                    (x - width / 2, y - width / 2, 0), abs=1e-6
                )
                assert body.maximum == pytest.approx(
                    (x + dx + width / 2, y + dy + width / 2, 5), abs=1e-6
                )
                after = _query(reopened, "sketch.inspect", {"sketch": sketch})
                assert after["dof"] == 0
                assert [c["id"] for c in after["curves"]] == [
                    c["id"] for c in before["curves"]
                ]
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


@pytest.mark.parametrize("side", ["top", "bottom"])
def test_probe_symbolic_explicit_datum_through_all(side):
    """Prove native same-owner cut with the authored associative frame."""
    output, command = _runtime(f"probe_explicit_datum_{side}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    sign = 1 if side == "top" else -1
    with forge:
        try:
            for name, value in (("height_mm", 18), ("x_mm", 13)):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": "mm"},
                )
            _query(
                backend,
                "solid.box",
                {
                    "length": 100,
                    "width": 80,
                    "height": "height_mm",
                    "center": ["x_mm", 7, 0],
                    "body_name": "Plate",
                    "operation": "new",
                },
            )
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Datum holes",
                    "frame": "component",
                    "plane": {
                        "origin": ["x_mm", 7, f"{sign} * height_mm / 2"],
                        "x_dir": [1, 0, 0],
                        "y_dir": [0, sign, 0],
                    },
                },
            )["sketch"]
            _query(
                backend,
                "sketch.circle.center",
                {"center": [12, 9], "diameter": 8},
            )
            _query(backend, "sketch.finish", {})
            _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "through_all": True,
                    "direction": "negative",
                    "operation": "cut",
                    "targets": ["Plate"],
                },
            )
            _verify_datum_cut(forge, backend, sketch, sign, 13, 18)
            forge.save(output / "datum.sc")
        finally:
            (output / "datum-session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "datum.sc")})
            for x, height in ((13, 18), (13, 24), (25, 24)):
                for name, value in (("height_mm", height), ("x_mm", x)):
                    changed = _query(
                        reopened,
                        "parameters.change",
                        {"name": name, "expression": value},
                    )
                    assert changed["errors"] == []
                _verify_datum_cut(fresh, reopened, sketch, sign, x, height)
        finally:
            (output / "datum-reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify_datum_cut(forge, backend, sketch, sign, x, height):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx((100 * 80 - math.pi * 16) * height)
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    plane = observed["plane"]
    assert plane["origin"] == pytest.approx((x, 7, sign * height / 2))
    assert plane["x_dir"] == pytest.approx((1, 0, 0))
    assert plane["y_dir"] == pytest.approx((0, sign, 0))
    (profile,) = observed["profiles"]
    assert profile["centroid_sketch"] == pytest.approx((12, 9))
