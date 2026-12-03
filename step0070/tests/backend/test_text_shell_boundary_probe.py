"""Raw native Text2D and Shell boundary investigations; no public API changes."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import Anchor, Box, Ellipse2D, ForgeError, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


def test_native_text_missing_font_is_not_silently_substituted():
    output, command = _runtime("probe_text_missing_font")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            _query(backend, "sketch.create", {"name": "Text", "plane": "XY"})
            with pytest.raises(ForgeError, match="unknown font"):
                _query(
                    backend,
                    "sketch.text",
                    {
                        "text": "IO",
                        "font": "Forge definitely nonexistent font 20261203",
                        "height": 6,
                        "at": [0, 0],
                    },
                )
        finally:
            _trace(output, "initial", backend)


@pytest.mark.parametrize("operation", ["join", "cut"])
def test_native_text_counter_rays_and_editable_link(operation):
    output, command = _runtime("probe_text_counter_" + operation)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            plate = Box(60, 40, 5, anchor=Anchor.BOTTOM, name="Plate")
            forge.execute(ModelIR((plate.to_ir(),)))
            top = _cap(backend, "Plate", (0, 0, 1))
            sketch = _query(
                backend,
                "sketch.create",
                {
                    "name": "Label",
                    "plane": {
                        "face": top["point"],
                        "body": "Plate",
                        "index": top["index"],
                    },
                    "project_edges": False,
                },
            )["sketch"]
            text = _text(backend)
            _query(backend, "sketch.finish", {})
            inspected = _query(backend, "sketch.inspect", {"sketch": sketch})
            _verify_text_link(inspected, text["link"], 6)
            regions, counter = _regions(inspected, text["curves"])
            (output / "text-initial.json").write_text(
                json.dumps({"creation": text, "sketch": inspected}, indent=2)
            )
            _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "profiles": [{"curves": region["curves"]} for region in regions],
                    "distance": 1,
                    "direction": "positive" if operation == "join" else "negative",
                    "operation": operation,
                    "targets": ["Plate"],
                },
            )
            _letter_geometry(forge, backend, regions, counter, operation)
            forge.save(design)
        finally:
            _trace(output, "initial", backend)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design)})
            _query(reopened, "sketch.edit", {"sketch": sketch})
            edited = _query(
                reopened, "sketch.edit_text", {"link": text["link"], "height": 8}
            )
            _query(reopened, "sketch.finish", {})
            inspected = _query(reopened, "sketch.inspect", {"sketch": sketch})
            assert edited["link"] == text["link"]
            _verify_text_link(inspected, text["link"], 8)
            regions2, counter2 = _regions(inspected, edited["curves"])
            (output / "text-edited.json").write_text(
                json.dumps({"edit": edited, "sketch": inspected}, indent=2)
            )
            area = sum(region["area_mm2"] for region in regions)
            larger = sum(region["area_mm2"] for region in regions2)
            assert larger == pytest.approx(area * (8 / 6) ** 2, rel=1e-4)
            _letter_geometry(fresh, reopened, regions2, counter2, operation)
            fresh.save(output / "edited.sc")
        finally:
            _trace(output, "reopen", reopened)


def test_native_standalone_text_cardinality():
    output, command = _runtime("probe_text_standalone")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            sketch = _query(backend, "sketch.create", {"name": "Text", "plane": "XY"})[
                "sketch"
            ]
            text = _text(backend)
            _query(backend, "sketch.finish", {})
            regions, _ = _regions(
                _query(backend, "sketch.inspect", {"sketch": sketch}),
                text["curves"],
            )
            response = _query(
                backend,
                "solid.extrude",
                {
                    "sketch": sketch,
                    "profiles": [{"curves": region["curves"]} for region in regions],
                    "distance": 2,
                    "direction": "positive",
                    "operation": "new",
                },
            )
            bodies = forge.measure()
            assert len(bodies) == 2
            assert len(response["created_bodies"]) == len(bodies)
            assert all(body.closed for body in bodies)
            assert sum(body.volume_mm3 for body in bodies) == pytest.approx(
                2 * sum(region["area_mm2"] for region in regions), rel=1e-5
            )
            (output / "cardinality.json").write_text(
                json.dumps({"body_count": len(bodies), "response": response}, indent=2)
            )
            forge.save(output / "model.sc")
        finally:
            _trace(output, "initial", backend)


def test_native_ellipse_shell_true_offset_and_saved_edits():
    output, command = _runtime("probe_ellipse_shell")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        try:
            model = Ellipse2D(Parameter("major_mm", 60), 40).extrude(
                Parameter("height_mm", 30), name="Oval"
            )
            forge.execute(ModelIR((model.to_ir(),)))
            _query(
                backend,
                "parameters.add",
                {"name": "wall_mm", "expression": 2, "unit": "mm"},
            )
            names = [
                _cap(backend, "Oval", normal)["name"]
                for normal in ((0, 0, 1), (0, 0, -1))
            ]
            response = _query(
                backend,
                "solid.shell",
                {
                    "body": "Oval",
                    "faces": names,
                    "thickness": "wall_mm",
                    "direction": "inside",
                    "tangent_chain": False,
                },
            )
            assert response["changed_bodies"] == ["Oval"]
            assert not response["created_bodies"] and not response["removed_bodies"]
            _oval_geometry(forge, backend, 30, 20, 30, 2)
            forge.save(design)
            forge.screenshot(output / "preview.png")
        finally:
            _trace(output, "initial", backend)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(design)})
            _oval_geometry(fresh, reopened, 30, 20, 30, 2)
            for name, value in (("wall_mm", 3), ("major_mm", 64), ("height_mm", 36)):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
            _oval_geometry(fresh, reopened, 32, 20, 36, 3)
            fresh.save(output / "edited.sc")
        finally:
            _trace(output, "reopen", reopened)


def _text(backend):
    response = _query(
        backend,
        "sketch.text",
        {"text": "IO", "font": "DejaVu Sans Bold", "height": 6, "at": [-10, -3]},
    )
    assert isinstance(response["link"], str) and response["link"]
    assert response["curves"] and len(set(response["curves"])) == len(
        response["curves"]
    )
    return response


def _verify_text_link(sketch, identity, height):
    (link,) = [item for item in sketch["links"] if item.get("kind") == "text"]
    assert link["id"] == identity
    source = link["source"]
    assert source["type"] == "text"
    assert source["font"] == "DejaVu Sans Bold"
    assert source["text"] == "IO"
    assert source["height"] == pytest.approx(height)
    assert source["at"] == pytest.approx((-10, -3))


def _regions(sketch, curves):
    profiles = sketch["profiles"]
    holes = {frozenset(hole) for profile in profiles for hole in profile["holes"]}
    regions = [
        profile for profile in profiles if frozenset(profile["curves"]) not in holes
    ]
    counters = [
        profile for profile in profiles if frozenset(profile["curves"]) in holes
    ]
    assert len(regions) == 2 and len(counters) == 1
    assert all(region["area_mm2"] > 0 for region in regions)
    assert {curve for profile in profiles for curve in profile["curves"]} == set(curves)
    return regions, counters[0]


def _letter_geometry(forge, backend, regions, counter, operation):
    (body,) = forge.measure()
    area = sum(region["area_mm2"] for region in regions)
    delta = area if operation == "join" else -area
    assert body.closed and body.name == "Plate"
    assert body.volume_mm3 == pytest.approx(12000 + delta, rel=1e-5)
    (letter,) = [region for region in regions if not region["holes"]]
    points = [letter["centroid_sketch"], counter["centroid_sketch"]]
    result = _query(
        backend,
        "view.pick",
        {
            "bodies": ["Plate"],
            "clouds": False,
            "rays": [{"origin": [x, y, 10], "dir": [0, 0, -1]} for x, y in points],
        },
    )
    assert not result.get("warnings")
    first, second = result["hits"]
    assert first["point"][2] == pytest.approx(6 if operation == "join" else 4)
    assert second["point"][2] == pytest.approx(5)


def _cap(backend, body, normal):
    faces = _query(backend, "model.faces", {"body": body})["faces"]
    matches = [face for face in faces if face["plane_normal"] == pytest.approx(normal)]
    assert len(matches) == 1 and matches[0]["exact"] and matches[0]["name"]
    return matches[0]


def _oval_geometry(forge, backend, a, b, height, wall):
    (body,) = forge.measure()
    assert body.closed and body.name == "Oval"
    assert body.minimum == pytest.approx((-a, -b, 0), abs=1e-4)
    assert body.maximum == pytest.approx((a, b, height), abs=1e-4)
    # Independent Simpson quadrature of the ellipse perimeter. For wall below
    # min curvature radius, the inner parallel area is A - P*t + pi*t^2.
    count = 4096
    step = (math.pi / 2) / count
    values = [
        math.hypot(a * math.sin(i * step), b * math.cos(i * step))
        for i in range(count + 1)
    ]
    perimeter = (
        4
        * step
        / 3
        * (values[0] + values[-1] + 4 * sum(values[1:-1:2]) + 2 * sum(values[2:-1:2]))
    )
    expected = (perimeter * wall - math.pi * wall**2) * height
    assert body.volume_mm3 == pytest.approx(expected, rel=1e-5, abs=0.01)
    root = math.sqrt(0.5)
    outer = (a * root, b * root)
    scale = math.hypot(root / a, root / b)
    normal = (root / a / scale, root / b / scale)
    inner = tuple(p - wall * n for p, n in zip(outer, normal, strict=True))
    start = tuple(p - n for p, n in zip(inner, normal, strict=True))
    result = _query(
        backend,
        "view.pick",
        {
            "bodies": ["Oval"],
            "clouds": False,
            "rays": [
                {"origin": [*start, height / 2], "dir": [*normal, 0]},
                {"origin": [0, 0, -1], "dir": [0, 0, 1]},
            ],
        },
    )
    assert not result.get("warnings")
    assert result["hits"][0]["point"] == pytest.approx((*inner, height / 2), abs=0.01)
    assert result["hits"][1] is None


def _trace(output, stage, backend):
    (output / (stage + "-session.json")).write_text(json.dumps(backend.trace, indent=2))
