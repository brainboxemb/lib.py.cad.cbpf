"""Radius/diameter aliases must retain native editability and bounds."""

import math

import pytest
from test_parameters_native import _query, _runtime, _table

from forge import BOTTOM, Circle2D, Cone, Cylinder, Parameter, Sphere
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    "kind", ["circle_r", "cylinder_r", "sphere_d", "cone_r", "cone_top_r"]
)
def test_round_size_saved_parameter_edit(kind):
    output, command = _runtime("round_size_" + kind)
    size = Parameter("size_mm", 10)
    if kind == "circle_r":
        shape = Circle2D(r=size).extrude(20)
    elif kind == "cylinder_r":
        shape = Cylinder(r=size, h=20, anchor=BOTTOM)
    elif kind == "sphere_d":
        shape = Sphere(d=size, anchor=BOTTOM)
    elif kind == "cone_r":
        shape = Cone(r=size, top_d=10, h=20, anchor=BOTTOM)
    else:
        shape = Cone(d=40, top_r=size, h=20, anchor=BOTTOM)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((shape.to_ir(),)))
        assert set(_table(backend)) == {"size_mm"}
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for value in (10, 14):
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "size_mm", "expression": value},
            )
            assert changed["errors"] == []
            (body,) = fresh.measure()
            if kind in ("circle_r", "cylinder_r"):
                radius, height = value, 20
                volume = math.pi * radius**2 * height
            elif kind == "sphere_d":
                radius, height = value / 2, value
                volume = 4 * math.pi * radius**3 / 3
            else:
                base, top = (value, 5) if kind == "cone_r" else (20, value)
                radius, height = max(base, top), 20
                volume = math.pi * height * (base**2 + base * top + top**2) / 3
            assert body.closed
            assert body.volume_mm3 == pytest.approx(volume)
            assert body.minimum == pytest.approx((-radius, -radius, 0), abs=1e-6)
            assert body.maximum == pytest.approx((radius, radius, height), abs=1e-6)
            assert set(_table(reopened)) == {"size_mm"}
        fresh.save(output / "edited.sc")
