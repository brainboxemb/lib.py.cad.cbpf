"""Public Forge full and partial revolution and saved angle edits."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import Axis, AxisLine, Parameter, Plane, Rectangle2D, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-REVOLVE-EXAMPLE", id="TEST-SC-REVOLVE-EXAMPLE")
def test_revolve_documented_example(native_case, snapshot_examples):
    """Given: The documented full cylinder revolution and expected representation.
    When: Execute the example and save the model, preview and execution evidence.
    Then: The exact closed body, bounds, volume and sketch count agree.
    """
    output, command = native_case("revolve_cylinder")
    folder = snapshot_examples / "revolve_cylinder"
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
def test_shifted_revolve_saved_angle(sym, native_case, native_query):
    """Given: A shifted profile and partial revolution with each symmetry mode.
    When: Execute, reopen and change offset, radius and angle in sequence.
    Then: Every measured volume and sketch-plane origin matches the expected values.
    """
    output, command = native_case(f"revolve_partial_{sym}")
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
        _verify(native_query, forge, backend, sketch_id, 5, 4, 120)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(native_query, fresh, reopened, sketch_id, 5, 4, 120)
        for name, value, expected in (
            ("offset_mm", 7, (7, 4, 120)),
            ("radius_mm", 5, (7, 5, 120)),
            ("sweep_deg", 180, (7, 5, 180)),
        ):
            changed = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            _verify(native_query, fresh, reopened, sketch_id, *expected)
        fresh.save(output / "edited.sc")
    _write(output, "session", backend.trace)
    _write(output, "reopen-session", reopened.trace)


def _verify(query, forge, backend, sketch_id, offset, radius, angle):
    (body,) = forge.measure()
    assert body.closed and body.name == "Turned"
    assert body.volume_mm3 == pytest.approx(math.pi * radius**2 * 10 * angle / 360)
    plane = query(backend, "sketch.inspect", {"sketch": sketch_id})["world_plane"]
    assert plane["origin"] == pytest.approx((0, 0, offset))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
