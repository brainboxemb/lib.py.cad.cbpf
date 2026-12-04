"""Native circular frustum and saved parameter edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import Circle2D, Loft, Parameter, Sketch
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-LOFT-EXAMPLE", id="TEST-SC-LOFT-EXAMPLE")
def test_loft_documented_example():
    output, command = _runtime("loft_frustum")
    folder = Path(__file__).resolve().parents[2] / "examples" / "loft_frustum"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Frustum" and body.closed
        assert body.minimum == pytest.approx((-8, -8, 0))
        assert body.maximum == pytest.approx((8, 8, 12))
        assert body.volume_mm3 == pytest.approx(math.pi * 12 * (64 + 32 + 16) / 3)
        assert len(result.created_sketches) == 2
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


@pytest.mark.verifies("VER-SC-LOFT-SAVED-EDIT", id="TEST-SC-LOFT-SAVED-EDIT")
def test_loft_saved_height_and_radius():
    output, command = _runtime("loft_saved_edits")
    height = Parameter("loft_height_mm", 12)
    radius = Parameter("tip_radius_mm", 4)
    with Sketch("Foot") as foot:
        Circle2D(r=8)
    with Sketch("Tip", offset=height) as tip:
        Circle2D(r=radius)
    model = Loft([foot, tip], name="Frustum")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((model.to_ir(),)))
        _, tip_id = result.created_sketches
        _verify(forge, backend, tip_id, 12, 4)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(fresh, reopened, tip_id, 12, 4)
        for name, value, expected in (
            ("loft_height_mm", 16, (16, 4)),
            ("tip_radius_mm", 5, (16, 5)),
        ):
            changed = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            _verify(fresh, reopened, tip_id, *expected)
        fresh.save(output / "edited.sc")
    _write(output, "session", backend.trace)
    _write(output, "reopen-session", reopened.trace)


def _verify(forge, backend, tip_id, height, radius):
    (body,) = forge.measure()
    assert body.closed and body.name == "Frustum"
    assert body.maximum == pytest.approx((8, 8, height))
    assert body.volume_mm3 == pytest.approx(
        math.pi * height * (64 + 8 * radius + radius**2) / 3
    )
    plane = _query(backend, "sketch.inspect", {"sketch": tip_id})["world_plane"]
    assert plane["origin"] == pytest.approx((0, 0, height))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
