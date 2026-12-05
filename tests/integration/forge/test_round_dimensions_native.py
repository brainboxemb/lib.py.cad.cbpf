"""Radius/diameter aliases must retain native editability and bounds."""

import math

import pytest

from forge import BOTTOM, Circle2D, Cone, Cylinder, Parameter, Sphere
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    "kind", ["circle_r", "cylinder_r", "sphere_d", "cone_r", "cone_top_r"]
)
@pytest.mark.verifies("VER-SC-ROUND-SAVED-EDIT", id="TEST-SC-ROUND-SAVED-EDIT")
def test_round_size_saved_parameter_edit(
    kind, native_case, native_query, forge_session
):
    """Given: A round primitive authored through an alternate size convention.
    When: Save, reopen and edit the single driving size parameter.
    Then: The closed solid retains the bottom datum and analytic geometry.
    """
    output, command = native_case("round_size_" + kind)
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
    with forge_session(output, command) as (forge, backend):
        forge.execute(ModelIR((shape.to_ir(),)))
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        assert {row["name"] for row in table["parameters"]} == {"size_mm"}
        forge.save(output / "model.sc")
    with forge_session(output, command, "reopen-session.json") as (fresh, reopened):
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for value in (10, 14):
            changed = native_query(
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
            table = native_query(reopened, "parameters.list", {"filter": "user"})
            assert table["cycles"] == []
            assert {row["name"] for row in table["parameters"]} == {"size_mm"}
        fresh.save(output / "edited.sc")
