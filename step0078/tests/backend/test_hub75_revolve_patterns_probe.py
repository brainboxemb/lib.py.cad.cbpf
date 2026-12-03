"""Native retained Center Coupler revolve feature patterns on isolated support."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Box, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["mount", "locator"])
def test_hub75_exact_stepped_revolve_pattern(kind):
    """Use one real retained profile and a native feature pattern, not cutters."""
    output, command = _runtime("native_hub75_revolve_pattern_" + kind)
    depth = Parameter("mid_base_mm", 3)
    support = Box(80, depth, 80, name="Base").move(y=-depth / 2)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            forge.execute(ModelIR((support.to_ir(),)))
            parameters = (
                ("mid_screw_x_mm", 8),
                ("mid_screw_d_mm", 3.4),
                ("mid_screw_relief_r_mm", 0.4),
                ("mid_screw_relief_d_mm", 0.2),
                ("mid_tube_r_mm", 4.25),
                ("mid_tube_gap_mm", 0.45),
                ("mid_tube_depth_mm", 0.9),
                ("mid_bushing_z_mm", 11),
                ("mid_pad_r_mm", 4.7),
                ("mid_pad_h_mm", 2.4),
                ("mid_pin_r_mm", 1.05),
                ("mid_pin_h_mm", 2),
            )
            for name, value in parameters:
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": "mm"},
                )
            sketch = _profile(backend, kind)
            if kind == "mount":
                axis_z = 0
                operation = "cut"
            else:
                axis_z = "mid_bushing_z_mm"
                operation = "join"
            result = _query(
                backend,
                "solid.revolve",
                {
                    "sketch": sketch,
                    "axis": {
                        "origin": ["-mid_screw_x_mm", 0, axis_z],
                        "dir": [0, 1, 0],
                    },
                    "angle": 360,
                    "operation": operation,
                    "targets": ["Base"],
                    "name": "Source revolve",
                },
            )
            assert result["changed_bodies"] == ["Base"]
            assert type(result["feature"]) is int
            if kind == "mount":
                patterned = _query(
                    backend,
                    "solid.pattern.rectangular",
                    {
                        "features": ["Source revolve"],
                        "dir1": [1, 0, 0],
                        "count1": 2,
                        "spacing1": "2*mid_screw_x_mm",
                    },
                )
            else:
                patterned = _query(
                    backend,
                    "solid.pattern.circular",
                    {
                        "features": ["Source revolve"],
                        "axis": "Y",
                        "count": 2,
                        "angle": 360,
                    },
                )
            _write(output, "pattern-result", patterned)
            _verify(forge, backend, kind, 3, 8, 3.4, 0.9, 11, 2.4, 1.05)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            values = [3, 8, 3.4, 0.9, 11, 2.4, 1.05]
            _verify(fresh, reopened, kind, *values)
            edits = (
                (0, "mid_base_mm", 4),
                (1, "mid_screw_x_mm", 10),
                (2, "mid_screw_d_mm", 4),
                (3, "mid_tube_depth_mm", 1.2),
            )
            if kind == "locator":
                edits = (
                    (0, "mid_base_mm", 4),
                    (1, "mid_screw_x_mm", 10),
                    (4, "mid_bushing_z_mm", 13),
                    (5, "mid_pad_h_mm", 3),
                    (6, "mid_pin_r_mm", 1.25),
                )
            for index, name, value in edits:
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                values[index] = value
                _verify(fresh, reopened, kind, *values)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _profile(backend, kind):
    # Exact retained source 71/75 radial half sections in normalized
    # component-local coordinates: mid_datum and mid_row translate to zero.
    x = "-mid_screw_x_mm"
    if kind == "mount":
        z = 0
        points = [
            [x, "-mid_base_mm-0.1 mm"],
            [x + "+mid_screw_d_mm/2+mid_screw_relief_r_mm", "-mid_base_mm-0.1 mm"],
            [
                x + "+mid_screw_d_mm/2+mid_screw_relief_r_mm",
                "-mid_base_mm+mid_screw_relief_d_mm",
            ],
            [x + "+mid_screw_d_mm/2", "-mid_base_mm+mid_screw_relief_d_mm"],
            [x + "+mid_screw_d_mm/2", "-mid_tube_depth_mm"],
            [x + "+mid_tube_r_mm+mid_tube_gap_mm", "-mid_tube_depth_mm"],
            [x + "+mid_tube_r_mm+mid_tube_gap_mm", 0.025],
            [x, 0.025],
        ]
    else:
        z = "mid_bushing_z_mm"
        points = [
            [x, -0.05],
            [x + "+mid_pad_r_mm", -0.05],
            [x + "+mid_pad_r_mm", "mid_pad_h_mm"],
            [x + "+mid_pin_r_mm", "mid_pad_h_mm"],
            [x + "+mid_pin_r_mm", "mid_pad_h_mm+mid_pin_h_mm"],
            [x, "mid_pad_h_mm+mid_pin_h_mm"],
        ]
    sketch = _query(
        backend,
        "sketch.create",
        {
            "name": "Retained radial profile",
            "plane": {
                "origin": [0, 0, z],
                "x_dir": [1, 0, 0],
                "y_dir": [0, 1, 0],
            },
            "frame": "component",
        },
    )["sketch"]
    _query(backend, "sketch.line", {"points": points, "closed": True})
    assert _query(backend, "sketch.finish", {})["profiles"] == 1
    return sketch


def _verify(forge, backend, kind, depth, x, bore, pocket, z, pad_h, pin_r):
    (body,) = forge.measure()
    assert body.name == "Base" and body.closed
    assert body.minimum == pytest.approx((-40, -depth, -40))
    expected = 80 * 80 * depth
    if kind == "mount":
        r = bore / 2
        expected -= (
            2
            * math.pi
            * ((r + 0.4) ** 2 * 0.2 + r**2 * (depth - 0.2 - pocket) + 4.7**2 * pocket)
        )
        assert body.maximum == pytest.approx((40, 0, 40))
        centers = {(-x, 0), (x, 0)}
    else:
        expected += 2 * math.pi * (4.7**2 * pad_h + pin_r**2 * 2)
        assert body.maximum == pytest.approx((40, pad_h + 2, 40))
        r = pin_r
        centers = {(-x, z), (x, -z)}
    assert body.volume_mm3 == pytest.approx(expected, abs=1e-4, rel=0)
    faces = _query(backend, "model.faces", {"body": "Base"})["faces"]
    observed = {
        (round(f["cylinder"]["origin"][0], 6), round(f["cylinder"]["origin"][2], 6))
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(r)
    }
    assert observed == centers


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
