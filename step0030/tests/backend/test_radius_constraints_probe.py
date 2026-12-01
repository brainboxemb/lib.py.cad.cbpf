"""Direct native probe for stable sharp-corner constraints under a radius edit."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_native_fixed_vertex_fillet_probe():
    output, command = _runtime("parameter_radius_fixed_vertex_probe")
    backend = SolidCraftBackend(command, workspace=output)
    forge = Forge()
    forge.configure_backend(backend)
    with forge:
        try:
            _query(
                backend,
                "parameters.add",
                {"name": "radius_mm", "expression": 5, "unit": "mm"},
            )
            sketch = _query(
                backend, "sketch.create", {"name": "Fixed corners", "plane": "XY"}
            )["sketch"]
            lines = _query(
                backend,
                "sketch.line",
                {"points": [[0, 0], [60, 0], [60, 20], [0, 20]], "closed": True},
            )
            points = [f"{curve}.start" for curve in lines["curves"]]
            assert points
            fixed = _query(
                backend, "sketch.constraint.fix", {"entities": points, "fixed": True}
            )
            print("fixed:", json.dumps(fixed))
            a, b = lines["curves"][:2]
            fillet = _query(
                backend, "sketch.fillet", {"a": a, "b": b, "radius": "radius_mm"}
            )
            print("fillet:", json.dumps(fillet))
            _query(backend, "sketch.finish", {})
            _query(backend, "solid.extrude", {"sketch": sketch, "distance": 10})
            (before,) = forge.measure()
            assert before.volume_mm3 == pytest.approx(
                (1200 - (1 - math.pi / 4) * 25) * 10
            )
            changed = _query(
                backend, "parameters.change", {"name": "radius_mm", "expression": 8}
            )
            assert changed["errors"] == []
            (after,) = forge.measure()
            inspected = _query(backend, "sketch.inspect", {"sketch": sketch})
            (output / "edited-sketch.json").write_text(json.dumps(inspected, indent=2))
            print("edited sketch:", json.dumps(inspected))
            assert after.volume_mm3 == pytest.approx(
                (1200 - (1 - math.pi / 4) * 64) * 10
            )
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
