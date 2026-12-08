"""Native retained Center Coupler revolve feature patterns on isolated support."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from cbpf import Axis, AxisLine, Box, Parameter, Polygon2D, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["mount", "locator"])
@pytest.mark.verifies(
    "VER-SC-REVOLVE-HUB75-PATTERN", id="TEST-SC-REVOLVE-HUB75-PATTERN"
)
def test_hub75_exact_stepped_revolve_pattern(kind):
    """Use one real retained profile and a native feature pattern, not cutters."""
    output, command = _runtime("native_hub75_revolve_pattern_" + kind)
    depth = Parameter("mid_base_mm", 3)
    support = Box(80, depth, 80, name="Base").move(y=-depth / 2)
    screw_x = Parameter("mid_screw_x_mm", 8)
    bore = Parameter("mid_screw_d_mm", 3.4)
    relief_r = Parameter("mid_screw_relief_r_mm", 0.4)
    relief_d = Parameter("mid_screw_relief_d_mm", 0.2)
    tube_r = Parameter("mid_tube_r_mm", 4.25)
    gap = Parameter("mid_tube_gap_mm", 0.45)
    pocket = Parameter("mid_tube_depth_mm", 0.9)
    z = Parameter("mid_bushing_z_mm", 11)
    pad_r = Parameter("mid_pad_r_mm", 4.7)
    pad_h = Parameter("mid_pad_h_mm", 2.4)
    pin_r = Parameter("mid_pin_r_mm", 1.05)
    pin_h = Parameter("mid_pin_h_mm", 2)
    x = -screw_x
    if kind == "mount":
        z = 0
        points = [
            (x, -depth - 0.1),
            (x + bore / 2 + relief_r, -depth - 0.1),
            (x + bore / 2 + relief_r, -depth + relief_d),
            (x + bore / 2, -depth + relief_d),
            (x + bore / 2, -pocket),
            (x + tube_r + gap, -pocket),
            (x + tube_r + gap, 0.025),
            (x, 0.025),
        ]
    else:
        points = [
            (x, -0.05),
            (x + pad_r, -0.05),
            (x + pad_r, pad_h),
            (x + pin_r, pad_h),
            (x + pin_r, pad_h + pin_h),
            (x, pad_h + pin_h),
        ]
    with Sketch("Retained radial profile", offset=z) as profile:
        Polygon2D(points)
    tool = profile.revolve(axis=AxisLine(Axis.Y, origin=(x, 0, z)))
    if kind == "mount":
        model = (support - tool).linear_pattern(
            count=2, spacing=2 * screw_x, direction=Axis.X, source=tool
        )
    else:
        model = (support + tool).circular_pattern(count=2, axis=Axis.Y, source=tool)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((model.to_ir(),)))
            assert result.created_bodies == ("Base",)
            commands = [c.to_dict() for c in backend.last_commands]
            revolutions = [
                c["params"] for c in commands if c["command"] == "solid.revolve"
            ]
            assert len(revolutions) == 1
            assert revolutions[0]["targets"] == ["Base"]
            assert revolutions[0]["operation"] == ("cut" if kind == "mount" else "join")
            assert not any(c["command"] == "solid.combine" for c in commands)
            assert not any(
                row.get("request", {})
                .get("params", {})
                .get("arguments", {})
                .get("command")
                == "timeline.inspect"
                for row in backend.trace
            )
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
