"""Measure editable slot geometry at the SolidCraft adapter boundary."""

import math

import pytest

from cbpf.ir import ExtrudeIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import BinaryIR, LiteralIR
from cbpf.ir.sketch import CurvedSlot2DIR


@pytest.mark.verifies("VER-SC-SLOT-CURVED-WIDTH", id="TEST-SC-SLOT-CURVED-WIDTH")
def test_curved_slot_literal_width_after_reopen(
    native_case, native_session, native_query
):
    """Measure a fixed-width arc slot before and after a radius edit.

    Given: A 270-degree arc, derived radius 5.8 mm, width 2 mm, depth 12 mm.
    When: Save, reopen and change the interference from 0.4 to 0.3 mm.
    Then: Radius becomes 5.85 mm; width, sweep, cap radii and orientation
          remain unchanged and the closed body's analytic volume agrees.
    """
    output, command = native_case("curved_slot_literal_width")
    tube = ParameterIR("tube_d_mm", LiteralIR(10), "mm")
    interference = ParameterIR("interference_mm", LiteralIR(0.4), "mm")
    radius = BinaryIR(
        "/",
        BinaryIR("+", BinaryIR("-", tube, interference), LiteralIR(2)),
        LiteralIR(2),
    )
    slot = CurvedSlot2DIR("arc_center", (radius, 0), 2, center=(0, 0), sweep=270)
    model = ModelIR((ShapeIR(ExtrudeIR(slot, 12)),))
    path = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (sketch,) = executed.created_sketches
        _assert_curved_geometry(backend, native_query, sketch, 5.8)
        backend.save(path)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(path)})
        _assert_curved_geometry(backend, native_query, sketch, 5.8)
        result = native_query(
            backend,
            "parameters.change",
            {"name": "interference_mm", "expression": "0.3 mm"},
        )
        assert result["errors"] == []
        _assert_curved_geometry(backend, native_query, sketch, 5.85)
        backend.save(output / "edited.sc")


def _assert_curved_geometry(backend, query, sketch, radius):
    observed = query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["fully_constrained"]
    assert observed["dof"] == 0
    assert observed["failing"] == []
    arcs = [curve for curve in observed["curves"] if curve["type"] == "arc"]
    (centerline,) = [curve for curve in arcs if curve["construction"]]
    boundary = [curve for curve in arcs if not curve["construction"]]
    assert centerline["radius"] == pytest.approx(radius)
    assert centerline["center_at"] == pytest.approx((0, 0))
    assert centerline["start_at"] == pytest.approx((radius, 0), abs=1e-8)
    assert centerline["end_at"] == pytest.approx((0, -radius), abs=1e-8)
    assert sorted(curve["radius"] for curve in boundary) == pytest.approx(
        [1, 1, radius - 1, radius + 1]
    )
    caps = sorted(
        tuple(curve["center_at"]) for curve in boundary if curve["radius"] < 2
    )
    assert len(caps) == 2
    assert caps[0] == pytest.approx((0, -radius), abs=1e-8)
    assert caps[1] == pytest.approx((radius, 0), abs=1e-8)
    (body,) = backend.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(12 * math.pi * (3 * radius + 1))
    table = query(backend, "parameters.list", {"filter": "user"})
    assert table["cycles"] == []
    assert {row["name"] for row in table["parameters"]} == {
        "tube_d_mm",
        "interference_mm",
    }
