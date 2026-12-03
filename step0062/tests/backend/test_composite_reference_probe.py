"""Exploratory native composition; not a public composite-reference proof."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.commands.hole import HoleCommand
from forge.backend.solidcraft.faces import NativeFace
from forge.forge import Forge

_SOURCE = """
from forge import Anchor, Axis, Cylinder, Hole, half

flange_diameter_mm = 100
flange_thickness_mm = 10
hub_diameter_mm = 44
hub_height_mm = 16
bolt_diameter_mm = 9
bolt_circle_mm = 70
bolt_count = 6

flange = Cylinder(
    d=flange_diameter_mm, h=flange_thickness_mm,
    anchor=Anchor.BOTTOM, name="Flange"
)
bolt_hole = Hole(d=bolt_diameter_mm, through_all=True).on(
    flange.top, x=half(bolt_circle_mm)
)
flange = flange + bolt_hole
flange = flange.circular_pattern(bolt_hole, count=bolt_count, axis=Axis.Z)
hub = Cylinder(
    d=hub_diameter_mm, h=hub_height_mm, anchor=Anchor.BOTTOM, name="Hub"
).move(z=40)
"""


def test_native_pattern_align_union_bore_reopen():
    output, command = _runtime("composite_native_probe")
    forge = Forge()
    model = forge.load_model(_SOURCE, filename="composite_probe.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    dimensions = {
        "flange_diameter_mm": 100,
        "flange_thickness_mm": 10,
        "hub_diameter_mm": 44,
        "hub_height_mm": 16,
        "bore_diameter_mm": 24,
        "bolt_diameter_mm": 9,
        "bolt_circle_mm": 70,
        "bolt_count": 6,
    }
    with forge:
        try:
            forge.execute(model)
            assert {body.name for body in forge.measure()} == {"Flange", "Hub"}
            top = _planar(backend, "Flange", (0, 0, 1))
            bottom = _planar(backend, "Hub", (0, 0, -1))
            assert len(top) == len(bottom) == 1
            assert top[0]["point"][2] == pytest.approx(10)
            assert top[0]["exact"] and bottom[0]["exact"]
            assert top[0]["name"] and bottom[0]["name"]
            _query(
                backend,
                "solid.align",
                {
                    "bodies": ["Hub"],
                    "from_frame": {"body": "Hub", "face": bottom[0]["name"]},
                    "to_frame": {"body": "Flange", "face": top[0]["name"]},
                },
            )
            bodies = {body.name: body for body in forge.measure()}
            assert bodies["Hub"].minimum == pytest.approx((-22, -22, 10))
            assert bodies["Hub"].maximum == pytest.approx((22, 22, 26))
            _query(
                backend,
                "solid.combine",
                {
                    "operation": "join",
                    "target": "Flange",
                    "tools": ["Hub"],
                    "keep_tools": False,
                },
            )
            (joined,) = forge.measure()
            assert joined.name == "Flange" and joined.closed
            assert joined.maximum == pytest.approx((50, 50, 26))
            tops = _planar(backend, joined.name, (0, 0, 1))
            assert sorted(face["point"][2] for face in tops) == pytest.approx(
                [10, 26]
            )
            # Diagnostic selection only: production policy belongs in backend.
            selected = max(tops, key=lambda face: face["point"][2])
            assert selected["exact"] and selected["name"]
            face = NativeFace(
                joined.name,
                selected["index"],
                tuple(selected["point"]),
                tuple(selected["plane_normal"]),
                selected["exact"],
                selected["name"],
            )
            _query(
                backend,
                "parameters.add",
                {"name": "bore_diameter_mm", "expression": 24, "unit": "mm"},
            )
            hole = HoleCommand((0, 0, 0), None, "bore_diameter_mm")
            sketch, point = backend._create_hole_point(face, hole, "CentralBore")
            frame = _query(backend, "sketch.inspect", {"sketch": sketch})["plane"]
            assert frame["origin"] == pytest.approx((0, 0, 26))
            native = hole.bind(joined.name, None).bind_point(sketch, point).to_dict()
            _query(backend, native["command"], native["params"])
            _verify(forge, backend, dimensions)
            forge.save(design)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design)})
            _verify(fresh, reopened, dimensions)
            for name, value in (
                ("flange_thickness_mm", 12),
                ("hub_height_mm", 20),
                ("bolt_circle_mm", 76),
                ("bolt_count", 8),
                ("bore_diameter_mm", 26),
                ("bolt_diameter_mm", 10),
                ("hub_diameter_mm", 46),
                ("flange_diameter_mm", 110),
            ):
                change = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
                dimensions[name] = value
                _verify(fresh, reopened, dimensions)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _planar(backend, body, normal):
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    return [face for face in faces if face["plane_normal"] == pytest.approx(normal)]


def _verify(forge, backend, dims):
    flange_r = dims["flange_diameter_mm"] / 2
    hub_r = dims["hub_diameter_mm"] / 2
    bore_r = dims["bore_diameter_mm"] / 2
    bolt_r = dims["bolt_diameter_mm"] / 2
    pcd_r = dims["bolt_circle_mm"] / 2
    thickness = dims["flange_thickness_mm"]
    height = dims["hub_height_mm"]
    count = dims["bolt_count"]
    (body,) = forge.measure()
    assert body.closed and body.name == "Flange"
    assert body.minimum == pytest.approx((-flange_r, -flange_r, 0))
    assert body.maximum == pytest.approx((flange_r, flange_r, thickness + height))
    expected = math.pi * (
        (flange_r**2 - count * bolt_r**2 - bore_r**2) * thickness
        + (hub_r**2 - bore_r**2) * height
    )
    assert body.volume_mm3 == pytest.approx(expected, abs=0.01, rel=0)
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    centers = {
        tuple(round(v, 5) for v in face["cylinder"]["origin"][:2])
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(bolt_r)
    }
    expected_centers = {
        (
            round(pcd_r * math.cos(2 * math.pi * i / count), 5),
            round(pcd_r * math.sin(2 * math.pi * i / count), 5),
        )
        for i in range(count)
    }
    assert centers == expected_centers
    bore_area = sum(
        face["area"]
        for face in faces
        if face.get("cylinder")
        and face["cylinder"]["radius"] == pytest.approx(bore_r)
        and face["cylinder"]["origin"][:2] == pytest.approx((0, 0))
    )
    assert bore_area == pytest.approx(2 * math.pi * bore_r * (thickness + height))
