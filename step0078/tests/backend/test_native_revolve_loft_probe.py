"""Exploratory native capability probes, not a Forge public API contract."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_shifted_revolve_cut_and_saved_edits():
    output, command = _runtime("native_shifted_revolve_probe")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            base = Box(80, 60, 10, anchor=Anchor.BOTTOM, name="Base")
            result = forge.execute(ModelIR((base.to_ir(),)))
            assert result.created_bodies == ("Base",)
            for name, value in (
                ("axis_x_mm", 12),
                ("plane_offset_mm", 7),
                ("bore_radius_mm", 4),
            ):
                _parameter(backend, name, value)
            origin = ["axis_x_mm", "-plane_offset_mm", 0]
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Radial bore",
                    "plane": {
                        "origin": origin,
                        "x_dir": [1, 0, 0],
                        "y_dir": [0, 0, 1],
                    },
                    "frame": "component",
                },
            )["sketch"]
            _query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [0, 0], "p1": ["bore_radius_mm", 10]},
            )
            assert _query(backend, "sketch.finish", {})["profiles"] == 1
            feature = _query(
                backend,
                "solid.revolve",
                {
                    "sketch": sketch,
                    "axis": {"origin": origin, "dir": [0, 0, 1]},
                    "angle": 360,
                    "operation": "cut",
                    "targets": ["Base"],
                    "name": "Shifted bore",
                },
            )
            assert type(feature["feature"]) is int
            assert feature["changed_bodies"] == ["Base"]
            _verify_bore(forge, backend, sketch, 12, 7, 4)
            forge.save(output / "model.sc")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify_bore(fresh, reopened, sketch, 12, 7, 4)
            for name, value, expected in (
                ("axis_x_mm", 17, (17, 7, 4)),
                ("plane_offset_mm", 9, (17, 9, 4)),
                ("bore_radius_mm", 5, (17, 9, 5)),
            ):
                _edit(reopened, name, value)
                _verify_bore(fresh, reopened, sketch, *expected)
            _write(
                output,
                "revolve-history",
                _query(reopened, "timeline.inspect", {"feature": feature["feature"]}),
            )
            fresh.save(output / "edited.sc")
            fresh.screenshot(output / "preview.png")
        finally:
            _write(output, "reopen-session", reopened.trace)


def test_native_two_section_loft_join_and_saved_edits():
    output, command = _runtime("native_two_section_loft_probe")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            base = Box(40, 40, 10, anchor=Anchor.BOTTOM, name="Base")
            forge.execute(ModelIR((base.to_ir(),)))
            _parameter(backend, "loft_height_mm", 12)
            _parameter(backend, "tip_radius_mm", 4)
            foot = _circle(backend, "Foot", 10, 8)
            tip = _circle(backend, "Tip", "10 mm + loft_height_mm", "tip_radius_mm")
            feature = _query(
                backend,
                "solid.loft",
                {
                    "sections": [{"sketch": foot}, {"sketch": tip}],
                    "operation": "join",
                    "targets": ["Base"],
                    "name": "Exact tapered join",
                },
            )
            assert type(feature["feature"]) is int
            assert feature["changed_bodies"] == ["Base"]
            _verify_loft(forge, backend, tip, 12, 4)
            forge.save(output / "model.sc")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify_loft(fresh, reopened, tip, 12, 4)
            _edit(reopened, "loft_height_mm", 16)
            _verify_loft(fresh, reopened, tip, 16, 4)
            _edit(reopened, "tip_radius_mm", 5)
            _verify_loft(fresh, reopened, tip, 16, 5)
            _write(
                output,
                "loft-history",
                _query(reopened, "timeline.inspect", {"feature": feature["feature"]}),
            )
            fresh.save(output / "edited.sc")
            fresh.screenshot(output / "preview.png")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _parameter(backend, name, value):
    _query(backend, "parameters.add", {"name": name, "expression": value, "unit": "mm"})


def _edit(backend, name, value):
    changed = _query(backend, "parameters.change", {"name": name, "expression": value})
    assert changed["errors"] == []


def _circle(backend, name, z, radius):
    sketch = _query(
        backend,
        "sketch.create",
        {
            "name": name,
            "plane": {"origin": [0, 0, z], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]},
            "frame": "component",
        },
    )["sketch"]
    _query(backend, "sketch.circle.center", {"center": [0, 0], "radius": radius})
    assert _query(backend, "sketch.finish", {})["profiles"] == 1
    return sketch


def _verify_bore(forge, backend, sketch, x, offset, radius):
    (body,) = forge.measure()
    assert body.name == "Base" and body.closed
    assert body.minimum == pytest.approx((-40, -30, 0))
    assert body.maximum == pytest.approx((40, 30, 10))
    assert body.volume_mm3 == pytest.approx(48000 - math.pi * radius**2 * 10)
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["world_plane"]["origin"] == pytest.approx((x, -offset, 0))
    faces = _query(backend, "model.faces", {"body": "Base"})["faces"]
    cylinders = [face["cylinder"] for face in faces if face.get("cylinder")]
    assert cylinders
    assert all(c["radius"] == pytest.approx(radius) for c in cylinders)
    assert all(c["origin"][:2] == pytest.approx((x, -offset)) for c in cylinders)


def _verify_loft(forge, backend, tip, height, radius):
    (body,) = forge.measure()
    assert body.name == "Base" and body.closed
    assert body.minimum == pytest.approx((-20, -20, 0))
    assert body.maximum == pytest.approx((20, 20, 10 + height))
    assert body.volume_mm3 == pytest.approx(
        16000 + math.pi * height * (64 + 8 * radius + radius**2) / 3
    )
    observed = _query(backend, "sketch.inspect", {"sketch": tip})
    assert observed["world_plane"]["origin"] == pytest.approx((0, 0, 10 + height))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
