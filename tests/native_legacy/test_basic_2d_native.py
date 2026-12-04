"""Native geometry and parameter-edit evidence for basic 2D primitives."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import (
    Circle2D,
    Ellipse2D,
    Parameter,
    RegularPolygon2D,
    RoundedRectangle2D,
    Sketch,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize(
    ("case", "area", "curve_count", "construction_count"),
    [
        ("rounded_rectangle2d", 60 * 40 - (4 - math.pi) * 25, 8, 1),
        ("ellipse2d", math.pi * 30 * 15, 1, 0),
        ("regular_polygon2d", 6 * 6.5**2 * math.tan(math.pi / 6), 6, 2),
    ],
)
def test_native_basic_profiles(
    case, area, curve_count, construction_count, native_case, native_query
):
    output, command = native_case(case)
    folder = Path(__file__).resolve().parents[2] / "examples" / case
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(area * 10)
        inspected = native_query(
            backend, "sketch.inspect", {"sketch": result.created_sketches[0]}
        )
        assert (
            sum(not curve.get("construction") for curve in inspected["curves"])
            == curve_count
        )
        assert (
            sum(bool(curve.get("construction")) for curve in inspected["curves"])
            == construction_count
        )
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body)],
                "sketch": inspected,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.parametrize("kind", ["rounded", "ellipse", "polygon"])
def test_profile_parameter_edit(kind, native_case, native_query):
    output, command = native_case("parameter_" + kind + "_2d")
    size = Parameter("size_mm", 10)
    if kind == "rounded":
        profile = RoundedRectangle2D(60, 40, radius=size)
        initial = 60 * 40 - (4 - math.pi) * 100
        edited = 60 * 40 - (4 - math.pi) * 144
    elif kind == "ellipse":
        profile = Ellipse2D(60, size)
        initial = math.pi * 30 * 5
        edited = math.pi * 30 * 6
    else:
        profile = RegularPolygon2D(sides=6, across_corners=size)
        initial = 3 * math.sqrt(3) / 2 * 25
        edited = 3 * math.sqrt(3) / 2 * 36
    model = profile.move(2, 3).extrude(10)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (before,) = forge.measure()
        assert before.volume_mm3 == pytest.approx(initial * 10)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = native_query(
            reopened, "parameters.change", {"name": "size_mm", "expression": 12}
        )
        assert changed["errors"] == []
        (after,) = fresh.measure()
        assert after.volume_mm3 == pytest.approx(edited * 10)


@pytest.mark.parametrize("kind", ["polygon", "rounded", "rounded_expression"])
def test_direct_native_basic_profile_contract(kind, native_case, native_query):
    """Diagnose actual construction IDs and constraints without Forge lowering."""
    output, command = native_case("native_basic_probe_" + kind)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        native_query(
            backend,
            "parameters.add",
            {"name": "size_mm", "expression": 10, "unit": "mm"},
        )
        sketch = native_query(backend, "sketch.create", {"name": "Probe", "plane": "XY"})[
            "sketch"
        ]
        if kind == "polygon":
            result = native_query(
                backend,
                "sketch.polygon.circumscribed",
                {"center": [0, 0], "diameter": "size_mm", "sides": 6},
            )
            expected_area = 6 * 5**2 * math.tan(math.pi / 6)
        else:
            corners = (
                {
                    "p0": ["-28 mm + size_mm - size_mm", "-17 mm"],
                    "p1": ["32 mm + size_mm - size_mm", "23 mm"],
                }
                if kind == "rounded_expression"
                else {"p0": [-28, -17], "p1": [32, 23]}
            )
            result = native_query(
                backend,
                "sketch.rectangle.rounded",
                {**corners, "radius": "size_mm"},
            )
            expected_area = 2400 - (4 - math.pi) * 100
        if kind == "rounded":
            assert result["sketch"]["dof"] == 4
            native_query(
                backend,
                "sketch.constraint.fix",
                {"entities": [result["centre"]], "fixed": True},
            )
            for side, value in (("bottom", "60 mm"), ("right", "40 mm")):
                native_query(
                    backend,
                    "sketch.dimension",
                    {
                        "entities": [result["sides"][side]],
                        "type": "length",
                        "value": f"({value} - 2 * size_mm)",
                        "scale_sketch": False,
                    },
                )
        before = native_query(backend, "sketch.inspect", {"sketch": sketch})
        if kind != "polygon":
            assert before["dof"] == 0
        native_query(backend, "sketch.finish", {})
        native_query(backend, "solid.extrude", {"sketch": sketch, "distance": 10})
        assert forge.measure()[0].volume_mm3 == pytest.approx(expected_area * 10)
        changed = native_query(
            backend, "parameters.change", {"name": "size_mm", "expression": 12}
        )
        after = native_query(backend, "sketch.inspect", {"sketch": sketch})
        report = {"draw": result, "before": before, "change": changed, "after": after}
        (output / "probe.json").write_text(json.dumps(report, indent=2))
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
        assert changed["errors"] == [], json.dumps(report)
        if kind == "polygon":
            material = {c["id"] for c in before["curves"] if not c.get("construction")}
            construction = {c["id"] for c in before["curves"] if c.get("construction")}
            assert material == set(result["curves"]), json.dumps(report)
            assert construction == set(result["created"]["curves"]) - material, (
                json.dumps(report)
            )
            assert result["support_circle"] in construction
            expected = 6 * 6**2 * math.tan(math.pi / 6)
        else:
            expected = 2400 - (4 - math.pi) * 144
        assert forge.measure()[0].volume_mm3 == pytest.approx(expected * 10), (
            json.dumps(report)
        )


def test_rounded_rectangle_with_other_sketch_geometry(native_case, native_query):
    output, command = native_case("rounded_rectangle_with_circle")
    radius = Parameter("radius_mm", 5)
    with Sketch("Plate") as sketch:
        Circle2D(d=8)
        RoundedRectangle2D(60, 40, radius=radius)
    model = ModelIR((sketch.extrude(10).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(model)
        for value in (5, 8):
            response = native_query(
                backend,
                "parameters.change",
                {"name": "radius_mm", "expression": value},
            )
            assert response["errors"] == []
            (body,) = forge.measure()
            area = 2400 - (4 - math.pi) * value**2 - math.pi * 16
            assert body.volume_mm3 == pytest.approx(area * 10)
            assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-6)
            assert body.maximum == pytest.approx((30, 20, 10), abs=1e-6)


def test_rounded_rectangle_all_symbolic_dimensions(native_case, native_query):
    output, command = native_case("rounded_rectangle_all_dimensions")
    width = Parameter("width_mm", 60)
    depth = Parameter("depth_mm", 40)
    radius = Parameter("radius_mm", 5)
    profile = RoundedRectangle2D(width, depth, radius=radius).move(2, 3)
    model = ModelIR((profile.extrude(10).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(model)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for name, value, w, d, r in (
            ("width_mm", 70, 70, 40, 5),
            ("depth_mm", 50, 70, 50, 5),
            ("radius_mm", 8, 70, 50, 8),
        ):
            response = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
            (body,) = fresh.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx((w * d - (4 - math.pi) * r**2) * 10)
            assert body.minimum == pytest.approx((2 - w / 2, 3 - d / 2, 0), abs=1e-6)
            assert body.maximum == pytest.approx((2 + w / 2, 3 + d / 2, 10), abs=1e-6)
