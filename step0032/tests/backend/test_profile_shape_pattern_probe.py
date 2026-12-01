"""Native feasibility for S34 exact profiles and S35 solid history patterns."""

import json
import math
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime

from forge import Box
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["annulus", "disk", "both"])
def test_exact_nested_profile_points(kind):
    output, command = _runtime(f"profile_point_{kind}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            _query(backend, "parameters.add", {"name": "hole_mm", "expression": 8, "unit": "mm"})
            sketch = _query(backend, "sketch.create", {"name": "Nested", "plane": "XY"})["sketch"]
            _query(backend, "sketch.rectangle.center", {"center": [0, 0], "corner": [30, 20]})
            _query(backend, "sketch.circle.center", {"center": [0, 0], "diameter": "hole_mm"})
            _query(backend, "sketch.finish", {})
            inspected = _query(backend, "sketch.inspect", {"sketch": sketch})
            evidence["profiles"] = inspected["profiles"]
            assert len(inspected["profiles"]) == 2
            assert sorted(len(profile["holes"]) for profile in inspected["profiles"]) == [0, 1]
            points = {
                "annulus": [[-20, 0]], "disk": [[0, 0]], "both": [[-20, 0], [0, 0]]
            }[kind]
            result = _query(backend, "solid.extrude", {
                "sketch": sketch, "distance": 10, "profiles": [{"point": p} for p in points],
            })
            evidence["feature"] = _query(backend, "timeline.inspect", {"feature": result["feature"]})
            _verify_profile(forge, kind, 8)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "profile-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify_profile(fresh, kind, 8)
            changed = _query(reopened, "parameters.change", {"name": "hole_mm", "expression": 12})
            evidence["edit"] = changed
            assert changed["errors"] == []
            _verify_profile(fresh, kind, 12)
            evidence["edited_bodies"] = [asdict(body) for body in fresh.measure()]
            evidence["edited_feature"] = _query(reopened, "timeline.inspect", {"feature": result["feature"]})
        finally:
            (output / "profile-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("kind", ["rectangular", "circular", "path"])
def test_native_body_patterns(kind):
    output, command = _runtime(f"shape_pattern_{kind}")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            seed = Box(10, 6, 4, name="Seed")
            if kind == "circular":
                seed = seed.move(x=30)
            (body,) = forge.execute(ModelIR((seed.to_ir(),))).created_bodies
            for name, value, unit in (("n_count", 4, ""), ("pitch_mm", 30, "mm")):
                _query(backend, "parameters.add", {"name": name, "expression": value, "unit": unit})
            if kind == "rectangular":
                params = {"bodies": [body], "count1": "n_count", "spacing1": "pitch_mm",
                          "dir1": [1, 0, 0], "count2": 2, "spacing2": 20, "dir2": [0, 1, 0]}
            elif kind == "circular":
                params = {"bodies": [body], "count": "n_count", "angle": 360, "axis": "Z"}
            else:
                sketch = _query(backend, "sketch.create", {"name": "Path", "plane": "XY"})["sketch"]
                lines = _query(backend, "sketch.line", {"points": [[0, 0], [120, 0], [120, 60]]})["curves"]
                _query(backend, "sketch.finish", {})
                params = {"bodies": [body], "count": "n_count", "spacing": "pitch_mm",
                          "path_sketch": sketch, "path": lines, "orientation": "identical"}
                evidence["path_curves"] = lines
            result = _query(backend, f"solid.pattern.{kind}", params)
            evidence["result"] = result
            evidence["feature"] = _query(backend, "timeline.inspect", {"feature": result["feature"]})
            original = _body_centers(forge, 8 if kind == "rectangular" else 4)
            evidence["initial_centers"] = original
            assert body in original
            assert set(result["created_bodies"]) == set(original) - {body}
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "pattern-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            assert _body_centers(fresh, len(original)) == original
            change = {"name": "pitch_mm", "expression": 50} if kind == "path" else {"name": "n_count", "expression": 6}
            edited = _query(reopened, "parameters.change", change)
            evidence["change"] = edited
            assert edited["errors"] == []
            final = _body_centers(fresh, 12 if kind == "rectangular" else 6 if kind == "circular" else 4)
            evidence["edited_centers"] = final
            evidence["edited_feature"] = _query(reopened, "timeline.inspect", {"feature": result["feature"]})
            if kind == "rectangular":
                assert set(final.values()) == {(i * 30, j * 20, 0) for i in range(6) for j in range(2)}
            elif kind == "circular":
                assert all(math.hypot(x, y) == pytest.approx(30) for x, y, _ in final.values())
            else:
                assert set(final.values()) == {(0, 0, 0), (50, 0, 0), (100, 0, 0), (120, 30, 0)}
        finally:
            (output / "pattern-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_native_feature_pattern_observed_identity():
    output, command = _runtime("shape_pattern_feature")
    script = output / "model.py"
    script.write_text(
        "from forge import Box, Circle2D, Faces, Sketch\n"
        "plate = Box(200, 80, 10, name='Plate')\n"
        "with Sketch(plane=plate.face(Faces.TOP)) as sketch:\n"
        "    Circle2D(d=8).move(x=-60)\n"
        "model = plate - sketch.extrude(through_all=True)\n"
    )
    forge = Forge()
    model = forge.load_model(script)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            result = forge.execute(model)
            (body,) = result.created_bodies
            (feature,) = result.created_features
            source = _query(backend, "timeline.inspect", {"feature": feature})
            evidence["source"] = source
            _query(backend, "parameters.add", {"name": "n_count", "expression": 4, "unit": ""})
            pattern = _query(backend, "solid.pattern.rectangular", {
                "features": [source["name"]], "count1": "n_count", "spacing1": 30, "dir1": [1, 0, 0],
            })
            evidence["pattern"] = pattern
            evidence["definition"] = _query(backend, "timeline.inspect", {"feature": pattern["feature"]})
            assert pattern["changed_bodies"] == [body]
            _verify_feature(forge, 4)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "pattern-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify_feature(fresh, 4)
            changed = _query(reopened, "parameters.change", {"name": "n_count", "expression": 5})
            evidence["edit"] = changed
            assert changed["errors"] == []
            _verify_feature(fresh, 5)
            evidence["edited"] = [asdict(body) for body in fresh.measure()]
        finally:
            (output / "pattern-evidence.json").write_text(json.dumps(evidence, indent=2))
            (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def _verify_profile(forge, kind, diameter):
    bodies = forge.measure()
    disk = math.pi * (diameter / 2) ** 2
    expected = {"annulus": 2400 - disk, "disk": disk, "both": 2400}[kind] * 10
    assert all(body.closed for body in bodies)
    assert sum(body.volume_mm3 for body in bodies) == pytest.approx(expected)


def _body_centers(forge, count):
    bodies = forge.measure()
    assert len(bodies) == count
    assert all(body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies)
    return {
        body.name: tuple(round((lo + hi) / 2, 6) for lo, hi in zip(body.minimum, body.maximum))
        for body in bodies
    }


def _verify_feature(forge, count):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx(200 * 80 * 10 - count * math.pi * 16 * 10)
