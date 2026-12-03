"""Native feasibility for prioritized text and shell; no public API changes."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Box, Cylinder, ForgeError, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("operation", ["join", "cut"])
def test_native_text_attached_edit(operation):
    output, command = _runtime("native_text_probe_" + operation)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            plate = Box(60, 40, 5, anchor=Anchor.BOTTOM, name="Plate")
            forge.execute(ModelIR((plate.to_ir(),)))
            _parameter(backend, "text_height_mm", 6)
            _parameter(backend, "text_x_mm", -10)
            top = _face(backend, "Plate", (0, 0, 1))
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Label",
                    "plane": {
                        "face": [0, 0, 5],
                        "body": "Plate",
                        "index": top["index"],
                    },
                    "project_edges": False,
                },
            )["sketch"]
            text = _query(
                backend,
                "sketch.text",
                {
                    "text": "IO",
                    "font": "DejaVu Sans Bold",
                    "height": "text_height_mm",
                    "at": ["text_x_mm", -3],
                },
            )
            print("native text:", json.dumps(text))
            _query(backend, "sketch.finish", {})
            inspected = _query(backend, "sketch.inspect", {"sketch": sketch})
            regions = _regions(inspected)
            area = sum(region["area_mm2"] for region in regions)
            direction = "positive" if operation == "join" else "negative"
            result = _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "profiles": [
                        {"curves": region["curves"]} for region in regions
                    ],
                    "distance": 1,
                    "direction": direction,
                    "operation": operation,
                    "targets": ["Plate"],
                },
            )
            print("native text extrude:", json.dumps(result))
            _text_body(forge, area, operation)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "initial", backend.trace)

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            _text_body(fresh, area, operation)
            _edit(reopened, "text_height_mm", 8)
            edited = _query(reopened, "sketch.inspect", {"sketch": sketch})
            updated = _regions(edited)
            larger = sum(region["area_mm2"] for region in updated)
            assert larger == pytest.approx(area * (8 / 6) ** 2, rel=1e-4)
            _text_body(fresh, larger, operation)
            _edit(reopened, "text_x_mm", -5)
            moved = _regions(
                _query(reopened, "sketch.inspect", {"sketch": sketch})
            )
            assert sum(r["area_mm2"] for r in moved) == pytest.approx(larger)
            before_centers = sorted(tuple(r["centroid_sketch"]) for r in updated)
            after_centers = sorted(tuple(r["centroid_sketch"]) for r in moved)
            for before, after in zip(before_centers, after_centers, strict=True):
                assert after == pytest.approx((before[0] + 5, before[1]), abs=1e-6)
            _text_body(fresh, larger, operation)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen", reopened.trace)


@pytest.mark.parametrize("kind", ["box_open", "box_tube", "round_tube"])
def test_native_shell_wall_edit(kind):
    output, command = _runtime("native_shell_probe_" + kind)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            if kind == "round_tube":
                body = Cylinder(
                    d=Parameter("diameter_mm", 30),
                    h=Parameter("height_mm", 50),
                    anchor=Anchor.BOTTOM,
                    name="Shell",
                )
            else:
                body = Box(
                    80, 50, Parameter("height_mm", 30),
                    anchor=Anchor.BOTTOM, name="Shell"
                )
            forge.execute(ModelIR((body.to_ir(),)))
            _parameter(backend, "wall_mm", 2)
            normals = [(0, 0, 1)]
            if kind != "box_open":
                normals.append((0, 0, -1))
            names = [_face(backend, "Shell", normal)["name"] for normal in normals]
            response = _query(
                backend,
                "solid.shell",
                {
                    "body": "Shell",
                    "faces": names,
                    "thickness": "wall_mm",
                    "direction": "inside",
                    "tangent_chain": False,
                },
            )
            print("native shell:", json.dumps(response))
            _shell_body(forge, kind, 2, 50 if kind == "round_tube" else 30)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            _write(output, "initial", backend.trace)

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            _edit(reopened, "wall_mm", 3)
            _shell_body(fresh, kind, 3, 50 if kind == "round_tube" else 30)
            _edit(reopened, "height_mm", 60)
            _shell_body(fresh, kind, 3, 60)
            if kind == "round_tube":
                _edit(reopened, "diameter_mm", 36)
                _shell_body(fresh, kind, 3, 60, diameter=36)
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen", reopened.trace)


def _regions(sketch):
    profiles = sketch["profiles"]
    holes = {
        frozenset(hole) for profile in profiles for hole in profile["holes"]
    }
    regions = [
        profile for profile in profiles
        if frozenset(profile["curves"]) not in holes
    ]
    assert len(regions) == 2, profiles
    assert sum(len(region["holes"]) for region in regions) == 1
    assert all(region["area_mm2"] > 0 for region in regions)
    return regions


def _text_body(forge, area, operation):
    (body,) = forge.measure()
    assert body.name == "Plate" and body.closed
    assert body.minimum == pytest.approx((-30, -20, 0))
    assert body.maximum == pytest.approx((30, 20, 6 if operation == "join" else 5))
    delta = area if operation == "join" else -area
    assert body.volume_mm3 == pytest.approx(12000 + delta, rel=1e-5)


def _shell_body(forge, kind, wall, height, diameter=30):
    (body,) = forge.measure()
    assert body.closed
    if kind == "round_tube":
        radius = diameter / 2
        expected = math.pi * (radius**2 - (radius - wall) ** 2) * height
        half = (radius, radius)
    else:
        cavity_height = height - wall if kind == "box_open" else height
        expected = 80 * 50 * height - (80 - 2 * wall) * (50 - 2 * wall) * cavity_height
        half = (40, 25)
    assert body.minimum == pytest.approx((-half[0], -half[1], 0))
    assert body.maximum == pytest.approx((half[0], half[1], height))
    assert body.volume_mm3 == pytest.approx(expected, rel=1e-6)


def _face(backend, body, normal):
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    matches = [
        face for face in faces if face["plane_normal"] == pytest.approx(normal)
    ]
    assert len(matches) == 1 and matches[0]["exact"]
    assert matches[0]["name"]
    return matches[0]


def _parameter(backend, name, value):
    _query(
        backend, "parameters.add", {"name": name, "expression": value, "unit": "mm"}
    )


def _edit(backend, name, value):
    result = _query(
        backend, "parameters.change", {"name": name, "expression": value}
    )
    assert result["errors"] == []


def _write(output, label, trace):
    (output / (label + "-session.json")).write_text(json.dumps(trace, indent=2))


def test_native_impossible_shell_rejected():
    output, command = _runtime("native_shell_invalid_thickness")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            body = Box(80, 50, 30, anchor=Anchor.BOTTOM, name="Shell")
            forge.execute(ModelIR((body.to_ir(),)))
            top = _face(backend, "Shell", (0, 0, 1))
            with pytest.raises(ForgeError):
                _query(
                    backend,
                    "solid.shell",
                    {
                        "body": "Shell",
                        "faces": [top["name"]],
                        "thickness": 30,
                        "direction": "inside",
                        "tangent_chain": False,
                    },
                )
            (actual,) = forge.measure()
            assert actual.closed and actual.volume_mm3 == pytest.approx(120000)
        finally:
            _write(output, "invalid", backend.trace)
