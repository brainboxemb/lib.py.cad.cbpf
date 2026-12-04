"""Direct native probe for stable sharp-corner constraints under a radius edit."""

import json
import math

import pytest


def test_native_fixed_vertex_fillet_probe(native_case, native_session, native_query):
    """Verify native fixed sharp corners remain stable under a radius edit.

    Given: A fixed 60 x 20 mm rectangle, parameter radius 5 mm.
    When: The adapter issues the native fillet/extrude and edits radius to 8.
    Then: The measured volumes equal the rectangle minus one independent
          quarter-circle corner loss at each radius.
    """
    output, command = native_case("parameter_radius_fixed_vertex_probe")
    with native_session(output, command) as backend:
        native_query(
            backend,
            "parameters.add",
            {"name": "radius_mm", "expression": 5, "unit": "mm"},
        )
        sketch = native_query(
            backend, "sketch.create", {"name": "Fixed corners", "plane": "XY"}
        )["sketch"]
        lines = native_query(
            backend,
            "sketch.line",
            {"points": [[0, 0], [60, 0], [60, 20], [0, 20]], "closed": True},
        )
        points = [f"{curve}.start" for curve in lines["curves"]]
        assert points
        fixed = native_query(
            backend, "sketch.constraint.fix", {"entities": points, "fixed": True}
        )
        print("fixed:", json.dumps(fixed))
        a, b = lines["curves"][:2]
        fillet = native_query(
            backend, "sketch.fillet", {"a": a, "b": b, "radius": "radius_mm"}
        )
        print("fillet:", json.dumps(fillet))
        native_query(backend, "sketch.finish", {})
        native_query(backend, "solid.extrude", {"sketch": sketch, "distance": 10})
        (before,) = backend.measure()
        assert before.volume_mm3 == pytest.approx(
            (1200 - (1 - math.pi / 4) * 25) * 10
        )
        changed = native_query(
            backend, "parameters.change", {"name": "radius_mm", "expression": 8}
        )
        assert changed["errors"] == []
        (after,) = backend.measure()
        inspected = native_query(backend, "sketch.inspect", {"sketch": sketch})
        (output / "edited-sketch.json").write_text(json.dumps(inspected, indent=2))
        print("edited sketch:", json.dumps(inspected))
        assert after.volume_mm3 == pytest.approx(
            (1200 - (1 - math.pi / 4) * 64) * 10
        )
