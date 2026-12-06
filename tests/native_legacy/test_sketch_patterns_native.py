"""Native geometry and edit evidence for each sketch copy operation."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from cbpf import Axis, Box, Circle2D, Faces, Parameter, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("case", "count", "diameter", "volume", "height"),
    [
        ("rectangular", 63, 20, 700 * 540 * 15, 15),
        ("linear", 5, 8, 120 * 200 * 10, 10),
        ("circular", 4, 8, 120 * 120 * 10, 10),
        ("mirror", 2, 8, 100 * 80 * 10, 10),
    ],
)
@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-SAVED-EXAMPLES", id="TEST-SKPAT-NATIVE-SAVED-EXAMPLES"
)
def test_native_pattern(case, count, diameter, volume, height):
    name = f"sketch_pattern_{case}"
    folder = STEP / "examples" / name
    output, command = _runtime(name)
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        (sketch,) = result.created_sketches
        (before,) = forge.measure()
        _verify(before, volume, count, diameter, height)
        original = _centers(backend, sketch, count, diameter)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        assert _centers(reopened, sketch, count, diameter) == original
        if case == "rectangular":
            change = {"name": "width_cm", "expression": "85 cm"}
            expected_count = 77
            edited_volume = 850 * 540 * 15
        elif case == "linear":
            change = {"name": "count_count", "expression": 7}
            expected_count = 7
            edited_volume = volume
        elif case == "circular":
            change = {"name": "count_count", "expression": 6}
            expected_count = 6
            edited_volume = volume
        else:
            change = {"name": "position_mm", "expression": 25}
            expected_count = 2
            edited_volume = volume
        response = _query(reopened, "parameters.change", change)
        assert response["errors"] == []
        (after,) = fresh.measure()
        _verify(after, edited_volume, expected_count, diameter, height)
        edited = _centers(reopened, sketch, expected_count, diameter)
        if case == "rectangular":
            assert set(_table(reopened)) == {
                "width_cm",
                "margin_mm",
                "pitch_mm",
                "ny_count",
                "hole_mm",
            }
            assert set(original.values()) == {
                (i * 76, j * 76) for i in range(-4, 5) for j in range(-3, 4)
            }
            assert set(edited.values()) == {
                (i * 76, j * 76) for i in range(-5, 6) for j in range(-3, 4)
            }
            assert set(original).issubset(edited)
            assert all(edited[key] == original[key] for key in original)
        elif case == "linear":
            assert sorted(original.values()) == [(0, y) for y in range(-40, 41, 20)]
            assert sorted(edited.values()) == [(0, y) for y in range(-60, 61, 20)]
        elif case == "mirror":
            assert sorted(original.values()) == [(0, -20), (0, 20)]
            assert sorted(edited.values()) == [(0, -25), (0, 25)]
            assert set(edited) == set(original)
        else:
            assert set(original.values()) == {(30, 0), (0, 30), (-30, 0), (0, -30)}
            h = round(15 * math.sqrt(3), 6)
            assert set(edited.values()) == {
                (30, 0),
                (15, h),
                (-15, h),
                (-30, 0),
                (-15, -h),
                (15, -h),
            }
            assert all(
                math.hypot(*point) == pytest.approx(30) for point in edited.values()
            )
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(before)],
                "edited": [asdict(after)],
                "before_centers": original,
                "after_centers": edited,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _verify(body, volume, count, diameter, height):
    assert body.closed
    assert body.volume_mm3 == pytest.approx(
        volume - count * math.pi * (diameter / 2) ** 2 * height
    )


def _centers(backend, sketch, count, diameter):
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    circles = [curve for curve in observed["curves"] if curve["type"] == "circle"]
    assert len(circles) == count
    assert len(observed["profiles"]) == count
    assert all(curve["radius"] == pytest.approx(diameter / 2) for curve in circles)
    return {
        curve["id"]: tuple(round(value, 6) for value in curve["center_at"])
        for curve in circles
    }


@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-SUPPRESSION", id="TEST-SKPAT-NATIVE-SUPPRESSION"
)
def test_native_rectangular_suppression():
    output, command = _runtime("sketch_pattern_suppression")
    script = output / "model.py"
    source = STEP / "examples/sketch_pattern_rectangular/model.py"
    script.write_text(
        source.read_text().replace(
            'alignment="center",',
            'alignment="center", suppress=[(2, 1), (6, 5)],',
        )
    )
    forge = Forge()
    model = forge.load_file_model(script)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch,) = result.created_sketches
        (body,) = forge.measure()
        _verify(body, 700 * 540 * 15, 61, 20, 15)
        first = _suppressed(backend, sketch)
        assert sorted(first.values()) == [(-152, -152), (152, 152)]
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        assert _suppressed(reopened, sketch) == first
        for width, count in (("85 cm", 75), ("60 cm", 47)):
            changed = _query(
                reopened, "parameters.change", {"name": "width_cm", "expression": width}
            )
            assert changed["errors"] == []
            (body,) = fresh.measure()
            _verify(body, float(width.split()[0]) * 10 * 540 * 15, count, 20, 15)
            assert _suppressed(reopened, sketch) == first
        _query(reopened, "sketch.edit", {"sketch": sketch})
        _query(
            reopened,
            "sketch.construction",
            {"curves": list(first), "value": False},
        )
        _query(reopened, "sketch.finish", {})
        (body,) = fresh.measure()
        _verify(body, 600 * 540 * 15, 49, 20, 15)
        assert not _suppressed(reopened, sketch)
        fresh.save(output / "reenabled.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _suppressed(backend, sketch):
    observed = _query(backend, "sketch.inspect", {"sketch": sketch})
    return {
        curve["id"]: tuple(round(value, 6) for value in curve["center_at"])
        for curve in observed["curves"]
        if curve["type"] == "circle" and curve.get("construction")
    }


@pytest.mark.verifies(
    "VER-SKPAT-NATIVE-UNEQUAL-PITCH", id="TEST-SKPAT-NATIVE-UNEQUAL-PITCH"
)
def test_native_rectangular_unequal_pitches():
    output, command = _runtime("sketch_pattern_unequal_pitches")
    script = output / "model.py"
    source = STEP / "examples/sketch_pattern_rectangular/model.py"
    script.write_text(
        source.read_text().replace("spacing=pitch_mm,", "spacing=(pitch_mm, 70),")
    )
    forge = Forge()
    model = forge.load_file_model(script)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch,) = result.created_sketches
        (body,) = forge.measure()
        _verify(body, 700 * 540 * 15, 63, 20, 15)
        assert set(_centers(backend, sketch, 63, 20).values()) == {
            (i * 76, j * 70) for i in range(-4, 5) for j in range(-3, 4)
        }
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.mark.verifies("VER-SKPAT-NATIVE-QUADRANTS", id="TEST-SKPAT-NATIVE-QUADRANTS")
def test_mirror_result_contains_only_reflected_copies():
    """Prove four unique quadrants, not a duplicate fifth mirrored source."""
    output, command = _runtime("mirror_of_mirror")
    x = Parameter("x_mm", 20)
    plate = Box(100, 100, 10)
    with Sketch("Quadrants", plane=plate.face(Faces.TOP)) as sketch:
        seed = Circle2D(d=8).move(x=x, y=15)
        left = sketch.mirror(seed, Axis.Y)
        sketch.mirror(seed, Axis.X)
        sketch.mirror(left, Axis.X)
    model = ModelIR(((plate - sketch.extrude(through_all=True)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        centers = _centers(backend, sketch_id, 4, 8)
        assert set(centers.values()) == {(-20, -15), (-20, 15), (20, -15), (20, 15)}
        (body,) = forge.measure()
        _verify(body, 100 * 100 * 10, 4, 8, 10)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "x_mm", "expression": 25}
        )
        assert changed["errors"] == []
        edited = _centers(reopened, sketch_id, 4, 8)
        assert set(edited) == set(centers)
        assert set(edited.values()) == {(-25, -15), (-25, 15), (25, -15), (25, 15)}
        (body,) = fresh.measure()
        _verify(body, 100 * 100 * 10, 4, 8, 10)
