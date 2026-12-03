"""Consumer native feasibility probes; no new public composition API."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    Box,
    CountersinkHole,
    Direction,
    Hole,
    Parameter,
    Plane,
    Polygon2D,
    Sketch,
    Vector,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_local_seat_expansion_on_orthogonal_arms():
    """Probe the exact four-step seat on both arms before the public API review."""
    output, command = _runtime("native_composed_seat_probe")
    wall = Parameter("wall_mm", 12)
    recess = Parameter("recess_mm", 1)
    head = Parameter("head_d_mm", 10.4)
    bore = Parameter("bore_d_mm", 5.4)
    relief = Parameter("relief_mm", 0.2)
    spacing = Parameter("spacing_mm", 18)
    first = Parameter("first_bolt_mm", 24)
    bolt_y = Parameter("bolt_y_mm", 0)
    with Sketch("L support", plane=Plane.XZ) as sketch:
        Polygon2D(
            [(-wall, -70), (0, -70), (0, 0), (70, 0), (70, wall), (-wall, wall)]
        )
    body = sketch.extrude(30, dir=Direction.BOTH, name="Support")
    # This local tuple is strictly a test fixture, not a modeling API.
    # It expands the four relative entries independently of the future frontend.
    seat = (
        (Hole, {"d": head, "depth": recess}, 0, -1),
        (
            CountersinkHole,
            {"d": bore, "countersink_d": head, "depth": wall - recess},
            -recess,
            -1,
        ),
        (Hole, {"d": head + 2 * relief, "depth": relief}, 0, -1),
        (Hole, {"d": bore + 2 * relief, "depth": relief}, -wall, 1),
    )
    for bolt in (first, first + spacing):
        for rotated in (False, True):
            for constructor, options, dz, sign in seat:
                # Right-handed -90 degrees about Y: local Z maps to -X.
                if rotated:
                    entry = (-wall - dz, bolt_y, -bolt)
                    direction = Vector(-sign, 0, 0)
                else:
                    entry = (bolt, bolt_y, wall + dz)
                    direction = Vector(0, 0, sign)
                body = body + constructor(**options, direction=direction).at(*entry)

    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((body.to_ir(),)))
            assert result.created_bodies == ("Support",)
            commands = [c.to_dict() for c in backend.last_commands]
            holes = [c["params"] for c in commands if c["command"] == "solid.hole"]
            assert len(holes) == 16
            assert not any(c["command"] == "solid.combine" for c in commands)
            assert all(c["targets"] == ["Support"] for c in holes)
            directions = [[0, 0, -1]] * 3 + [[0, 0, 1]]
            rotated_directions = [[1, 0, 0]] * 3 + [[-1, 0, 0]]
            assert [h["direction"] for h in holes] == (
                directions + rotated_directions
            ) * 2
            _verify_seats(forge, backend, 12, 1, 10.4, 5.4, 0.2, 24, 18, 0)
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
            values = [12, 1, 10.4, 5.4, 0.2, 24, 18, 0]
            _verify_seats(fresh, reopened, *values)
            edits = (
                ("wall_mm", 14),
                ("recess_mm", 1.2),
                ("head_d_mm", 11),
                ("bore_d_mm", 6),
                ("relief_mm", 0.3),
                ("first_bolt_mm", 25),
                ("spacing_mm", 20),
                ("bolt_y_mm", 2),
            )
            for index, (name, value) in enumerate(edits):
                _edit(reopened, name, value)
                values[index] = value
                _verify_seats(fresh, reopened, *values)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def test_native_hub75_reference_flat_taper_from_one_sketch():
    """Use source features 153–155, not a pointed native drill substitute."""
    output, command = _runtime("native_hub75_reference_flat_taper")
    base = Box(80, Parameter("mid_base_mm", 3), 80, name="Base")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            forge.execute(ModelIR((base.to_ir(),)))
            for name, value, unit in (
                ("ref_d_mm", 3, "mm"),
                ("ref_tip_d_mm", 2, "mm"),
                ("ref_depth_mm", 2, "mm"),
                ("ref_tip_depth_mm", 0.5, "mm"),
                ("ref_floor_mm", 0.7, "mm"),
                ("ref_pitch_mm", 10, "mm"),
                ("ref_lane_mm", 7.5, "mm"),
                ("ref_cut_mm", "min(ref_depth_mm,mid_base_mm-ref_floor_mm)", "mm"),
                ("ref_tip_h_mm", "min(ref_tip_depth_mm,ref_cut_mm)", "mm"),
                ("ref_straight_mm", "ref_cut_mm-ref_tip_h_mm", "mm"),
                (
                    "ref_angle_deg",
                    "-atan((ref_d_mm-ref_tip_d_mm)/(2*ref_tip_h_mm))",
                    "deg",
                ),
            ):
                _query(
                    backend,
                    "parameters.add",
                    {"name": name, "expression": value, "unit": unit},
                )
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Reference pair",
                    "plane": {
                        "origin": [0, "-mid_base_mm/2-0.05 mm", 0],
                        "x_dir": [1, 0, 0],
                        "y_dir": [0, 0, -1],
                    },
                    "frame": "component",
                },
            )["sketch"]
            for x in ("-2*ref_pitch_mm", "2*ref_pitch_mm"):
                _query(
                    backend,
                    "sketch.circle.center",
                    {"center": [x, "-ref_lane_mm"], "diameter": "ref_d_mm"},
                )
            assert _query(backend, "sketch.finish", {})["profiles"] == 2
            first = _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "distance": "ref_straight_mm+0.05 mm",
                    "operation": "cut",
                    "targets": ["Base"],
                    "name": "Reference straight",
                },
            )
            second = _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "distance": "ref_tip_h_mm",
                    "start_offset": "ref_straight_mm+0.05 mm",
                    "taper": "ref_angle_deg",
                    "operation": "cut",
                    "targets": ["Base"],
                    "name": "Reference tapered floor",
                },
            )
            assert first["changed_bodies"] == second["changed_bodies"] == ["Base"]
            assert first["feature"] != second["feature"]
            _verify_reference(forge, backend, sketch, 3, 3, 2, 10, 7.5)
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
            values = [3, 3, 2, 10, 7.5]
            _verify_reference(fresh, reopened, sketch, *values)
            for index, (name, value) in enumerate(
                (
                    ("mid_base_mm", 2),
                    ("ref_d_mm", 3.2),
                    ("ref_tip_d_mm", 2.2),
                    ("ref_pitch_mm", 11),
                    ("ref_lane_mm", 8),
                )
            ):
                _edit(reopened, name, value)
                values[index] = value
                _verify_reference(fresh, reopened, sketch, *values)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _verify_seats(forge, backend, wall, recess, head, bore, relief, first, spacing, y):
    (body,) = forge.measure()
    assert body.name == "Support" and body.closed
    assert body.minimum == pytest.approx((-wall, -15, -70))
    assert body.maximum == pytest.approx((70, 15, wall))
    r, b = head / 2, bore / 2
    cone_h = r - b
    removed = math.pi * (
        r**2 * recess
        + cone_h * (r**2 + r * b + b**2) / 3
        + b**2 * (wall - recess - cone_h)
        + relief * ((r + relief) ** 2 - r**2 + (b + relief) ** 2 - b**2)
    )
    assert body.volume_mm3 == pytest.approx(
        30 * (140 * wall + wall**2) - 4 * removed, abs=1e-4, rel=0
    )
    faces = _query(backend, "model.faces", {"body": "Support"})["faces"]
    cylinders = [
        f["cylinder"]
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(b)
    ]
    assert len(cylinders) == 4
    for bolt in (first, first + spacing):
        assert any(c["origin"][:2] == pytest.approx((bolt, y)) for c in cylinders)
        assert any(c["origin"][1:] == pytest.approx((y, -bolt)) for c in cylinders)


def _verify_reference(forge, backend, sketch, base, diameter, tip_d, pitch, lane):
    (body,) = forge.measure()
    assert body.name == "Base" and body.closed
    assert body.minimum == pytest.approx((-40, -base / 2, -40))
    assert body.maximum == pytest.approx((40, base / 2, 40))
    cut = min(2, base - 0.7)
    tip_h = min(0.5, cut)
    straight = cut - tip_h
    r, t = diameter / 2, tip_d / 2
    removed = math.pi * (r**2 * straight + tip_h * (r**2 + r * t + t**2) / 3)
    assert body.volume_mm3 == pytest.approx(80 * 80 * base - 2 * removed, abs=1e-4)
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    assert observed["world_plane"]["origin"] == pytest.approx((0, -base / 2 - 0.05, 0))
    assert len(observed["profiles"]) == 2
    faces = _query(backend, "model.faces", {"body": "Base"})["faces"]
    cylinders = [
        f["cylinder"]
        for f in faces
        if f.get("cylinder") and f["cylinder"]["radius"] == pytest.approx(r)
    ]
    assert len(cylinders) == 2
    for x in (-2 * pitch, 2 * pitch):
        assert any(
            (c["origin"][0], c["origin"][2]) == pytest.approx((x, lane))
            for c in cylinders
        )


def _edit(backend, name, value):
    changed = _query(backend, "parameters.change", {"name": name, "expression": value})
    assert changed["errors"] == []


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))
