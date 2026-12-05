"""Native full and partial revolution, and saved symbolic angle edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Axis, AxisLine, Parameter, Plane, Rectangle2D, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-REVOLVE-EXAMPLE", id="TEST-SC-REVOLVE-EXAMPLE")
def test_revolve_documented_example():
    output, command = _runtime("revolve_cylinder")
    folder = Path(__file__).resolve().parents[2] / "examples" / "revolve_cylinder"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Turned" and body.closed
        assert body.minimum == pytest.approx((0, -4, -4))
        assert body.maximum == pytest.approx((10, 4, 4))
        assert body.volume_mm3 == pytest.approx(math.pi * 160)
        assert len(result.created_sketches) == 1
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _write(output, "ir", model.to_dict())
    _write(output, "execution", {**asdict(result), "status": "passed"})
    _write(
        output,
        "verification",
        {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    )
    _write(output, "session", backend.trace)


@pytest.mark.parametrize("sym", [False, True])
@pytest.mark.verifies("VER-SC-REVOLVE-SAVED-EDIT", id="TEST-SC-REVOLVE-SAVED-EDIT")
def test_shifted_revolve_saved_angle(sym):
    output, command = _runtime(f"revolve_partial_{sym}")
    offset = Parameter("offset_mm", 5)
    radius = Parameter("radius_mm", 4)
    angle = Parameter("sweep_deg", 120)
    with Sketch("Radial", plane=Plane.XY, offset=offset) as profile:
        Rectangle2D(10, radius).move(x=5, y=radius / 2)
    body = profile.revolve(
        axis=AxisLine(Axis.X, origin=(0, 0, offset)),
        angle=angle,
        sym=sym,
        name="Turned",
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((body.to_ir(),)))
        (sketch_id,) = result.created_sketches
        _verify(forge, backend, sketch_id, 5, 4, 120)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(fresh, reopened, sketch_id, 5, 4, 120)
        for name, value, expected in (
            ("offset_mm", 7, (7, 4, 120)),
            ("radius_mm", 5, (7, 5, 120)),
            ("sweep_deg", 180, (7, 5, 180)),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            _verify(fresh, reopened, sketch_id, *expected)
        fresh.save(output / "edited.sc")
    _write(output, "session", backend.trace)
    _write(output, "reopen-session", reopened.trace)


def _verify(forge, backend, sketch_id, offset, radius, angle):
    (body,) = forge.measure()
    assert body.closed and body.name == "Turned"
    assert body.volume_mm3 == pytest.approx(math.pi * radius**2 * 10 * angle / 360)
    plane = _query(backend, "sketch.inspect", {"sketch": sketch_id})["world_plane"]
    assert plane["origin"] == pytest.approx((0, 0, offset))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
