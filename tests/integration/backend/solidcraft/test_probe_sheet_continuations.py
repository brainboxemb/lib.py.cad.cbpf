"""Exploratory native sheet observations; not an accepted Forge contract.

This temporary branch tests raw SolidCraft 0.54.1 continuation semantics
without implementing the next dependent Forge milestone.
"""

import math

import pytest

from forge.ir import ModelIR, ShapeIR
from forge.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from forge.ir.sketch import Rectangle2DIR, SketchIR
from forge.shared.geometry import Plane


@pytest.mark.parametrize("operation", ["hem", "path_flange", "perforate"])
def test_observe_native_sheet_continuation(
    operation, native_case, native_session, native_query
):
    """Given: The pinned production rectangular sheet fixture.
    When: Apply one raw native continuation with explicit receiver and picks.
    Then: Retain the native transition, formed geometry and flat manufacturing data.
    """
    output, command = native_case(f"probe_sheet_{operation}")
    width = 60 if operation == "perforate" else 80
    model = ModelIR(
        (
            ShapeIR(
                SheetBaseIR(
                    SketchIR("Blank", Plane.XY, (Rectangle2DIR(width, 40),)),
                    SheetRuleIR("Probe Rule", 2, 2),
                ),
                name="Sheet",
            ),
        )
    )
    with native_session(output, command) as backend:
        backend.execute(model)
        (before,) = backend.measure()
        assert before.closed and before.name == "Sheet"
        assert before.volume_mm3 == pytest.approx(width * 40 * 2)
        if operation == "hem":
            params = {"edges": [[40, 0, 2]], "length": 12, "gap": 4}
        elif operation == "path_flange":
            sketch = native_query(
                backend, "sketch.create", {"name": "Path", "plane": "XZ"}
            )["sketch"]
            native_query(
                backend,
                "sketch.line",
                {"points": [[40, 2], [40, 14]], "closed": False, "connect": True},
            )
            native_query(backend, "sketch.finish", {})
            observed = native_query(backend, "sketch.inspect", {"sketch": sketch})
            curves = [c["id"] for c in observed["curves"] if not c["construction"]]
            assert len(curves) == 1
            params = {"edge": [40, 0, 2], "sketch": sketch, "curves": curves, "radius": 3}
        else:
            params = {"diameter": 5, "pitch": 10, "margin": 5, "pattern": "square"}
        result = native_query(backend, f"sheet.{operation}", {**params, "body": "Sheet"})
        (body,) = backend.measure()
        measured = native_query(backend, "sheet.measure_body", {"body": "Sheet"})
        flat = native_query(backend, "sheet.flat_pattern", {"body": "Sheet"})
        backend.save(output / "model.sc")
        # Observe rather than presume changed_bodies for annotation-only perforation.
        assert type(result["feature"]) is int and result["feature"] >= 0
        assert result["bodies"] == ["Sheet"]
        assert result["created_bodies"] == result["removed_bodies"] == []
        assert body.name == "Sheet" and body.closed
        assert measured["thickness_mm"] == pytest.approx(2)
        assert flat["rule"] == "Probe Rule"
        assert flat["k_factor"] == pytest.approx(0.5)
        if operation == "perforate":
            (field,) = flat["perforations"]
            assert field["count"] == 15
            assert field["open_area_mm2"] == pytest.approx(15 * math.pi * 2.5**2)
        else:
            (bend,) = flat["bends"]
            radius = 2 if operation == "hem" else 3
            angle = 180 if operation == "hem" else 90
            assert bend["radius"] == pytest.approx(radius)
            assert abs(bend["angle_deg"]) == pytest.approx(angle)
            assert bend["allowance"] == pytest.approx(math.radians(angle) * (radius + 1))
