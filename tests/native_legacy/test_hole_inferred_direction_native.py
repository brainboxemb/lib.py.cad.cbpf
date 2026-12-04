"""Native omitted-direction drilling: actual receiver, not nominal bounds."""

import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Box, ForgeError, Hole, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("rotation", "entry"),
    [(0, (0, 0, 5)), (0, (0, 0, -5)), (90, (5, 0, 0)), (90, (-5, 0, 0))],
)
def test_inward_native_normal(rotation, entry):
    output, command = _runtime(f"inferred_hole_{rotation}_{entry}")
    body = Box(60, 40, 10, name="Plate")
    if rotation:
        body = body.rotate(y=rotation)
    model = body + Hole(d=6, through_all=True).at(*entry)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx(24000 - math.pi * 9 * 10)
        params = backend.last_commands[-1].to_dict()["params"]
        assert "direction" not in params
        assert "depth" not in params
        assert params["targets"] == ["Plate"]


@pytest.mark.parametrize("entry", [(0, 0, 20), (30, 0, 5), (30, 20, 5)])
def test_undefined_or_ambiguous_native_normal_fails_closed(entry):
    output, command = _runtime(f"inferred_hole_invalid_{entry}")
    body = Box(60, 40, 10, name="Plate")
    model = body + Hole(d=6, through_all=True).at(*entry)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge, pytest.raises(ForgeError) as caught:
        forge.execute(ModelIR((model.to_ir(),)))
    assert caught.value.phase == "backend_execution"


def test_symbolic_absolute_entry_keeps_native_expression_after_reopen():
    output, command = _runtime("native_inferred_symbolic_entry")
    height = Parameter("height_mm", 10)
    x = Parameter("entry_x_mm", 5)
    plate = Box(60, 40, height, anchor=Anchor.BOTTOM, name="Plate")
    model = plate + Hole(r=3, through_all=True).at(x, 0, height)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        params = backend.last_commands[-1].to_dict()["params"]
        assert params["position"] == ["entry_x_mm", 0, "height_mm"]
        assert "direction" not in params
        forge.save(design)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design.resolve())})
        for name, value in (("height_mm", 12), ("entry_x_mm", 10)):
            response = _query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        (body,) = fresh.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx((60 * 40 - math.pi * 9) * 12)
        faces = _query(reopened, "model.faces", {"body": body.name})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(3)
        }
        assert centers == {(10, 0)}
