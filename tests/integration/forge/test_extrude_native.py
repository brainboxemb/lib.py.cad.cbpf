"""Native qualification for the S12 extrusion examples."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest

from cbpf import Parameter, Plane, Sketch, Text2D
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[3]


@pytest.mark.parametrize(
    ("case", "volume", "minimum", "maximum"),
    [
        ("extrude_positive", 96000, (-30, -20, 0), (30, 20, 40)),
        ("extrude_negative", 96000, (-30, -20, -40), (30, 20, 0)),
        ("extrude_symmetric", 96000, (-30, -20, -20), (30, 20, 20)),
        ("extrude_interval", 96000, (-30, -20, -10), (30, 20, 30)),
        ("extrude_xz", 96000, (-30, 0, -20), (30, 40, 20)),
        ("extrude_tube", 360 * math.pi, (-5, -5, 0), (5, 5, 40)),
        ("extrude_cut", 96000 - 4000 * math.pi, (-30, -20, 0), (30, 20, 40)),
        ("extrude_union", 96000, (-30, -20, 0), (30, 20, 40)),
        ("extrude_intersection", 4000 * math.pi, (-10, -10, 0), (10, 10, 40)),
    ],
)
@pytest.mark.verifies("VER-EXTRUDE-NATIVE", id="TEST-EXTRUDE-NATIVE")
def test_native_extrusion(case, volume, minimum, maximum, native_case, native_query):
    """Given: Nine documented finite extrusion examples and analytic geometry.
    When: Execute each public model, save, reopen and inspect its native history.
    Then: One closed body retains expected volume, bounds, sketch and feature.
    """
    output, command = native_case(case)
    forge = Forge()
    ir = forge.load_file_model(STEP / "examples" / case / "model.py")
    _write(output / "ir.json", ir.to_dict())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    execution = {"status": "failed", "backend": "solidcraft", "simulated": False}
    try:
        with forge:
            result = forge.execute(ir)
            execution["execution_id"] = result.execution_id
            assert not result.simulated
            assert len(result.created_sketches) == len(result.created_features) == 1
            sketch_id = result.created_sketches[0]
            sketch = native_query(backend, "sketch.inspect", {"sketch": sketch_id})
            history = native_query(backend, "document.inspect", {"timeline": "summary"})
            bodies = forge.measure()
            forge.save(design)
            forge.screenshot(output / "preview.png", width=720, height=540)
        reopened = SolidCraftBackend(command, workspace=output)
        fresh = Forge()
        fresh.configure_backend(reopened)
        with fresh:
            native_query(reopened, "doc.open", {"path": str(design.resolve())})
            after = fresh.measure()
            after_sketch = native_query(
                reopened, "sketch.inspect", {"sketch": sketch_id}
            )
            after_history = native_query(
                reopened, "document.inspect", {"timeline": "summary"}
            )
        _write(output / "reopen-session.json", reopened.trace)
        sent = [item.to_dict() for item in backend.last_commands]
        extrusion = sent[-1]
        assert extrusion["command"] == "solid.extrude"
        params = extrusion["params"]
        checks = {
            "geometry": _matches(bodies, volume, minimum, maximum),
            "reopened_geometry": _matches(after, volume, minimum, maximum),
            "body_identity": result.created_bodies == tuple(b.name for b in bodies),
            "sketch_identity": sketch["id"] == sketch_id == params["sketch"],
            "history": len(history["sketches"]) == 1 and len(history["timeline"]) == 2,
            "reopened_history": len(after_history["sketches"]) == 1
            and len(after_history["timeline"]) == 2,
            "reopened_sketch": after_sketch["id"] == sketch_id
            and after_sketch["name"] == sketch["name"]
            and after_sketch["world_plane"] == sketch["world_plane"],
            "native_extrusion_count": sum(
                item["command"] == "solid.extrude" for item in sent
            )
            == 1,
            "interval": case != "extrude_interval"
            or (params["distance"] == 30 and params["distance2"] == 10),
        }
        verification = {
            "execution_id": result.execution_id,
            "expected": {
                "body_count": 1,
                "volume_mm3": volume,
                "minimum": minimum,
                "maximum": maximum,
                "sketch_count": 1,
                "history_count": 2,
            },
            "observed": {
                "bodies": [asdict(b) for b in bodies],
                "sketch": sketch,
                "history": history,
                "features": result.created_features,
            },
            "reopened": {
                "bodies": [asdict(b) for b in after],
                "sketch": after_sketch,
                "history": after_history,
            },
            "checks": checks,
            "result": "passed" if all(checks.values()) else "failed",
        }
        _write(output / "verification.json", verification)
        assert all(checks.values()), verification
        assert design.stat().st_size > 0
        assert (output / "preview.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
        execution["status"] = "passed"
    finally:
        execution["translated_commands"] = [c.to_dict() for c in backend.last_commands]
        execution["command_types"] = [type(c).__name__ for c in backend.last_commands]
        _write(output / "execution.json", execution)
        _write(output / "session.json", backend.trace)
        (output / "solidcraft.stderr.log").write_text(backend.stderr, encoding="utf-8")


def _matches(bodies, volume, minimum, maximum):
    return (
        len(bodies) == 1
        and bodies[0].closed
        and bodies[0].volume_mm3 == pytest.approx(volume, abs=1e-5)
        and bodies[0].minimum == pytest.approx(minimum, abs=1e-6)
        and bodies[0].maximum == pytest.approx(maximum, abs=1e-6)
    )


def _write(path, value):
    path.write_text(json.dumps(value, indent=2), encoding="utf-8")


@pytest.mark.parametrize(
    ("case", "text", "plane", "sign", "count", "counters"),
    [
        ("single", "I", Plane.YZ, 1, 1, 0),
        ("counter", "O", Plane.XY, -1, 1, 1),
        ("dot", "i", Plane.XZ, 1, 2, 0),
        ("space", "I O", Plane.XY, 1, 2, 1),
        ("word", "HELLO", Plane.XY, 1, 5, 1),
        ("multiple_counters", "ABP", Plane.XY, 1, 3, 4),
    ],
)
@pytest.mark.verifies("VER-EXTRUDE-TEXT", id="TEST-EXTRUDE-TEXT")
def test_independent_lettering(
    case, text, plane, sign, count, counters, native_case, native_query
):
    """Given: One text entity on a standard plane with independent regions.
    When: Extrude, reopen and edit height, baseline and thickness.
    Then: Closed separate bodies, open letter holes and signed bounds are retained.
    """
    output, command = native_case(f"text2d_independent_{case}")
    height = Parameter("letter_height_mm", 6)
    x = Parameter("letter_x_mm", -10)
    depth = Parameter("letter_depth_mm", 3)
    with Sketch("Letters", plane=plane) as sketch:
        Text2D(text, height=height).move(x=x, y=-3)
    model = ModelIR((sketch.extrude(sign * depth).to_ir(),))
    _write(output / "ir.json", model.to_dict())
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    saved = output / "model.sc"
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        assert len(result.created_sketches) == len(result.created_features) == 1
        assert len(result.created_bodies) == count
        identity = result.created_sketches[0]
        initial = _check_lettering(
            forge,
            backend,
            native_query,
            identity,
            text,
            plane,
            sign,
            count,
            counters,
            6,
            -10,
            3,
        )
        assert set(result.created_bodies) == {body.name for body in initial}
        forge.save(saved)
        forge.screenshot(output / "preview.png")
    sent = [item.to_dict() for item in backend.last_commands]
    extrusions = [item["params"] for item in sent if item["command"] == "solid.extrude"]
    assert len(extrusions) == 1
    assert extrusions[0]["operation"] == "new"
    assert len(extrusions[0]["profiles"]) == count
    _write(output / "session.json", backend.trace)
    _write(output / "execution.json", {**asdict(result), "status": "passed"})

    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(saved.resolve())})
        before = _check_lettering(
            fresh,
            reopened,
            native_query,
            identity,
            text,
            plane,
            sign,
            count,
            counters,
            6,
            -10,
            3,
        )
        assert {body.name for body in before} == {body.name for body in initial}
        for name, value in (
            ("letter_height_mm", 8),
            ("letter_x_mm", -5),
            ("letter_depth_mm", 5),
        ):
            response = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert response["errors"] == []
        edited = _check_lettering(
            fresh,
            reopened,
            native_query,
            identity,
            text,
            plane,
            sign,
            count,
            counters,
            8,
            -5,
            5,
        )
        assert sorted(body.volume_mm3 for body in edited) == pytest.approx(
            sorted(body.volume_mm3 * (8 / 6) ** 2 * 5 / 3 for body in initial),
            rel=1e-5,
        )
        u, v, _, _ = _letter_axes(plane)
        for axis, old_origin, new_origin in ((u, -10, -5), (v, -3, -3)):
            for bound in ("minimum", "maximum"):
                old = sorted(getattr(body, bound)[axis] for body in initial)
                new = sorted(getattr(body, bound)[axis] for body in edited)
                assert new == pytest.approx(
                    [new_origin + (value - old_origin) * 8 / 6 for value in old],
                    abs=1e-4,
                )
        edited_path = output / "edited.sc"
        fresh.save(edited_path)
        native_query(reopened, "doc.open", {"path": str(edited_path.resolve())})
        assert fresh.measure() == edited
    _write(output / "reopen-session.json", reopened.trace)
    _write(
        output / "verification.json",
        {
            "result": "passed",
            "initial": [asdict(body) for body in initial],
            "reopened": [asdict(body) for body in before],
            "edited": [asdict(body) for body in edited],
        },
    )


def _letter_axes(plane):
    return {Plane.XY: (0, 1, 2, 1), Plane.XZ: (0, 2, 1, -1), Plane.YZ: (1, 2, 0, 1)}[
        plane
    ]


def _check_lettering(
    forge,
    backend,
    query,
    identity,
    text,
    plane,
    sign,
    count,
    counters,
    height,
    x,
    depth,
    *,
    baseline_y=-3,
):
    bodies = forge.measure()
    assert len(bodies) == count
    assert all(body.closed and body.volume_mm3 > 0 for body in bodies)
    u, v, n, normal = _letter_axes(plane)
    lo, hi = sorted((0, normal * sign * depth))
    for body in bodies:
        assert body.minimum[n] == pytest.approx(lo, abs=1e-6)
        assert body.maximum[n] == pytest.approx(hi, abs=1e-6)
    sketch = query(backend, "sketch.inspect", {"sketch": identity})
    (link,) = [item for item in sketch["links"] if item["kind"] == "text"]
    assert link["source"]["text"] == text
    assert link["source"]["font"] == "DejaVu Sans Bold"
    assert link["source"]["height"] == pytest.approx(height)
    assert link["source"]["at"] == pytest.approx((x, baseline_y))
    profiles = sketch["profiles"]
    holes = {frozenset(hole) for profile in profiles for hole in profile["holes"]}
    regions = [
        profile for profile in profiles if frozenset(profile["curves"]) not in holes
    ]
    assert len(regions) == count and len(holes) == counters
    assert sorted(body.volume_mm3 for body in bodies) == pytest.approx(
        sorted(profile["area_mm2"] * depth for profile in regions), rel=1e-5
    )
    if text == "I O":
        # The independently established material area of the same two glyphs.
        assert sum(body.volume_mm3 for body in bodies) == pytest.approx(
            30.9410358408 * (height / 6) ** 2 * depth, rel=1e-5
        )
        left, right = sorted(bodies, key=lambda body: body.minimum[u])
        assert right.minimum[u] > left.maximum[u]
    if text == "i":
        lower, upper = sorted(bodies, key=lambda body: body.minimum[v])
        assert upper.minimum[v] > lower.maximum[v]
    rays = []
    for profile in profiles:
        if frozenset(profile["curves"]) in holes:
            origin = [0.0, 0.0, 0.0]
            origin[u], origin[v] = profile["centroid_sketch"]
            origin[n] = hi + 10
            direction = [0.0, 0.0, 0.0]
            direction[n] = -1
            rays.append({"origin": origin, "dir": direction})
    if rays:
        hits = query(backend, "view.pick", {"rays": rays, "clouds": False})["hits"]
        assert hits == [None] * counters
    return bodies


@pytest.mark.verifies("VER-EXTRUDE-TEXT-EXAMPLE", id="TEST-EXTRUDE-TEXT-EXAMPLE")
def test_documented_independent_text(native_case, native_query):
    """Given: The documented HELLO model with literal height and depth.
    When: Load and execute the published example.
    Then: Five closed 3 mm thick letter solids retain the editable sketch.
    """
    output, command = native_case("text2d_independent")
    forge = Forge()
    folder = STEP / "examples" / "text2d_independent"
    ir = forge.load_file_model(folder / "model.py")
    assert ir.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ir)
        assert len(result.created_sketches) == len(result.created_features) == 1
        bodies = _check_lettering(
            forge,
            backend,
            native_query,
            result.created_sketches[0],
            "HELLO",
            Plane.XY,
            1,
            5,
            1,
            20,
            0,
            3,
            baseline_y=0,
        )
        assert set(result.created_bodies) == {body.name for body in bodies}
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _write(output / "ir.json", ir.to_dict())
    _write(output / "execution.json", {**asdict(result), "status": "passed"})
    _write(output / "session.json", backend.trace)
    _write(
        output / "verification.json",
        {"result": "passed", "bodies": [asdict(body) for body in bodies]},
    )


@pytest.mark.verifies("VER-EXTRUDE-TEXT-OWNERS", id="TEST-EXTRUDE-TEXT-OWNERS")
def test_independent_lettering_owners(native_case, forge_session, native_query):
    """Given: Two components containing identical glyphs with different spacing.
    When: Extrude their text sketches and inspect the component body inventories.
    Then: Four closed bodies retain separate ownership, area and spacing.
    """
    source = """
from cbpf import Component, Sketch, Text2D
with Component("Compact"):
    with Sketch("Letters") as text:
        Text2D("IO", height=6)
    text.extrude(3)
with Component("Spaced"):
    with Sketch("Letters") as text:
        Text2D("I O", height=6).move(y=30)
    text.extrude(3)
"""
    output, command = native_case("text2d_independent_owners")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(forge.load_model(source, filename="text_owners.py"))
        assert len(result.created_bodies) == 4
        assert len(result.created_sketches) == len(result.created_features) == 2
        compact = next(c for c in result.created_components if c.name == "Compact")
        spaced = next(c for c in result.created_components if c.name == "Spaced")
        assert len(compact.bodies) == len(spaced.bodies) == 2
        assert not set(compact.bodies).intersection(spaced.bodies)
        tree = native_query(backend, "component.list", {})
        by_id = {entry["id"]: entry for entry in tree["components"]}
        for component in (compact, spaced):
            assert set(by_id[component.component]["bodies"]) == set(component.bodies)
        bodies = forge.measure()
        assert len(bodies) == 4 and all(body.closed for body in bodies)
        rows = (
            [body for body in bodies if body.minimum[1] < 15],
            [body for body in bodies if body.minimum[1] >= 15],
        )
        gaps = []
        for row in rows:
            assert len(row) == 2
            assert sum(body.volume_mm3 for body in row) == pytest.approx(
                30.9410358408 * 3, rel=1e-5
            )
            left, right = sorted(row, key=lambda body: body.minimum[0])
            gaps.append(right.minimum[0] - left.maximum[0])
        assert gaps[1] > gaps[0] > 0
        forge.save(output / "model.sc")
