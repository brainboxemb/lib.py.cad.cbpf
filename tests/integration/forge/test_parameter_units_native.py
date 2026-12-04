"""Native display units and canonical geometry values."""

import math

import pytest

from forge import Box, Parameter
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("unit", "value", "canonical", "edited", "edited_canonical"),
    [
        ("cm", 6, 60, 8, 80),
        ("m", 0.06, 60, 0.08, 80),
        ("in", 2, 50.8, 3, 76.2),
        ("ft", 1, 304.8, 2, 609.6),
    ],
)
def test_native_display_length_unit(
    unit,
    value,
    canonical,
    edited,
    edited_canonical,
    native_case,
    native_query,
    forge_session,
):
    """Given: A width parameter authored in a non-millimeter display unit.
    When: Execute the model and edit that parameter using the same display unit.
    Then: Canonical values, display values and measured volume agree.
    """
    output, command = native_case(f"parameter_unit_{unit}")
    width = Parameter(f"width_{unit}", value)
    inner = Parameter(f"inner_{unit}", width - 2)
    model = ModelIR((Box(inner, 20, 10).to_ir(),))
    with forge_session(output, command) as (forge, backend):
        forge.execute(model)
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        rows = {item["name"]: item for item in table["parameters"]}
        row = rows[f"width_{unit}"]
        assert row["unit"] == unit
        assert row["value"] == pytest.approx(canonical)
        assert row["display_value"] == pytest.approx(value)
        (before,) = forge.measure()
        assert before.volume_mm3 == pytest.approx((canonical - 2) * 200)
        result = native_query(
            backend,
            "parameters.change",
            {"name": f"width_{unit}", "expression": f"{edited} {unit}"},
        )
        assert result["errors"] == []
        (after,) = forge.measure()
        assert after.volume_mm3 == pytest.approx((edited_canonical - 2) * 200)


def test_native_rad_unit(native_case, native_query, forge_session):
    """Given: A box rotated by a symbolic angle expressed in radians.
    When: Execute and change the angle to a quarter turn.
    Then: Canonical degrees, displayed radians and exact edited bounds agree.
    """
    output, command = native_case("parameter_unit_rad")
    angle = Parameter("angle_rad", math.pi / 6)
    model = ModelIR((Box(20, 10, 4).rotate(z=angle).to_ir(),))
    with forge_session(output, command) as (forge, backend):
        forge.execute(model)
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert table["cycles"] == []
        rows = {item["name"]: item for item in table["parameters"]}
        row = rows["angle_rad"]
        assert row["value"] == pytest.approx(30)
        assert row["display_value"] == pytest.approx(math.pi / 6)
        result = native_query(
            backend,
            "parameters.change",
            {"name": "angle_rad", "expression": f"{math.pi / 2} rad"},
        )
        assert result["errors"] == []
        (after,) = forge.measure()
        assert after.minimum == pytest.approx((-5, -10, -2), abs=1e-6)
        assert after.maximum == pytest.approx((5, 10, 2), abs=1e-6)
