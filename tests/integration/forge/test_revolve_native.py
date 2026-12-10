"""Public Forge full and partial revolution and saved angle edits."""

import json
import math
from dataclasses import asdict

import pytest

from cbpf import Axis, AxisLine, Box, Parameter, Plane, Rectangle2D, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-SC-REVOLVE-EXAMPLE", id="TEST-SC-REVOLVE-EXAMPLE")
def test_revolve_documented_example(native_case, snapshot_examples):
    """Given: The documented full cylinder revolution and expected representation.
    When: Execute the example and save the model, preview and execution evidence.
    Then: The exact closed body, bounds, volume and sketch count agree.
    """
    output, command = native_case("revolve_cylinder")
    folder = snapshot_examples / "revolve_cylinder"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Turned" and body.closed
        assert body.minimum == pytest.approx((0, -4, -4))
        assert body.maximum == pytest.approx((10, 4, 4))
        assert body.volume_mm3 == pytest.approx(math.pi * 160)
        assert len(result.created_sketches) == 1
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _write(output, "ir", model.to_dict())
    _write(output, "execution", {**asdict(result), "status": "passed"})
    _write(
        output,
        "verification",
        {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    )
    _write(output, "session", backend.trace)


@pytest.mark.parametrize("sym", [False, True])
@pytest.mark.verifies("VER-SC-REVOLVE-SAVED-EDIT", id="TEST-SC-REVOLVE-SAVED-EDIT")
def test_shifted_revolve_saved_angle(sym, native_case, native_query):
    """Given: A shifted profile and partial revolution with each symmetry mode.
    When: Execute, reopen and change offset, radius and angle in sequence.
    Then: Every measured volume and sketch-plane origin matches the expected values.
    """
    output, command = native_case(f"revolve_partial_{sym}")
    offset = Parameter("offset_mm", 5)
    radius = Parameter("radius_mm", 4)
    angle = Parameter("sweep_deg", 120)
    with Sketch("Radial", plane=Plane.XY, offset=offset) as profile:
        Rectangle2D(10, radius).move(x=5, y=radius / 2)
    body = profile.revolve(
        axis=AxisLine(Axis.X, origin=(0, 0, offset)),
        angle=angle,
        sym=sym,
        name="Turned",
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((body.to_ir(),)))
        (sketch_id,) = result.created_sketches
        _verify(native_query, forge, backend, sketch_id, 5, 4, 120)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        _verify(native_query, fresh, reopened, sketch_id, 5, 4, 120)
        for name, value, expected in (
            ("offset_mm", 7, (7, 4, 120)),
            ("radius_mm", 5, (7, 5, 120)),
            ("sweep_deg", 180, (7, 5, 180)),
        ):
            changed = native_query(
                reopened, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == []
            _verify(native_query, fresh, reopened, sketch_id, *expected)
        fresh.save(output / "edited.sc")
    _write(output, "session", backend.trace)
    _write(output, "reopen-session", reopened.trace)


def _verify(query, forge, backend, sketch_id, offset, radius, angle):
    (body,) = forge.measure()
    assert body.closed and body.name == "Turned"
    assert body.volume_mm3 == pytest.approx(math.pi * radius**2 * 10 * angle / 360)
    plane = query(backend, "sketch.inspect", {"sketch": sketch_id})["world_plane"]
    assert plane["origin"] == pytest.approx((0, 0, offset))


def _write(output, label, value):
    (output / (label + ".json")).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies(
    "VER-SC-REVOLVE-POSITIONED-EXAMPLE", id="TEST-SC-REVOLVE-POSITIONED-EXAMPLE"
)
def test_positioned_revolve_documented_example(native_case, snapshot_examples):
    """Given: A fixed rotated and translated closed profile.
    When: Execute the documented example and save its model and evidence.
    Then: The exact cylinder bounds, volume and authored IR agree.
    """
    output, command = native_case("positioned_revolve")
    folder = snapshot_examples / "positioned_revolve"
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Turned" and body.closed
        assert body.minimum == pytest.approx((-7, 0, 4), abs=1e-6)
        assert body.maximum == pytest.approx((3, 8, 12), abs=1e-6)
        assert body.volume_mm3 == pytest.approx(math.pi * 160)
        assert len(result.created_sketches) == 1
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    _write(output, "ir", model.to_dict())
    _write(output, "execution", {**asdict(result), "status": "passed"})
    _write(
        output,
        "verification",
        {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    )
    _write(output, "session", backend.trace)


@pytest.mark.parametrize("rotated", [False, True])
@pytest.mark.verifies(
    "VER-SC-REVOLVE-POSITIONED-PATTERN", id="TEST-SC-REVOLVE-POSITIONED-PATTERN"
)
def test_positioned_revolve_cut_pattern_saved_edit(rotated, native_case, native_query):
    """Given: Orthogonal seat profiles and a direct repeated cut.

    When: Save, reopen and edit both placement parameters.
    Then: The exact two holes move with the profile and retain their volume.
    """
    output, command = native_case(f"positioned_revolve_pattern_{rotated}")
    station = Parameter("station_mm", 6)
    lateral = Parameter("lateral_mm", 0)
    if rotated:
        base = Box(12, 40, 40, name="Base")
        plane = Plane.XZ.rotate(y=-90).move(x=6, y=lateral, z=station)
        axis = Axis.X
    else:
        base = Box(40, 40, 12, name="Base")
        plane = Plane.XZ.move(x=station, y=lateral, z=-6)
        axis = Axis.Z
    with Sketch("Seat", plane=plane) as profile:
        Rectangle2D(2, 12).move(x=1, y=6)
    tool = profile.revolve(axis=axis)
    model = (base - tool).linear_pattern(
        source=tool, count=2, spacing=12, direction=Axis.Y
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((model.to_ir(),)))
            assert result.created_bodies == ("Base",)
            commands = [c.to_dict() for c in backend.last_commands]
            (revolve,) = [c for c in commands if c["command"] == "solid.revolve"]
            assert revolve["params"]["operation"] == "cut"
            assert revolve["params"]["targets"] == ["Base"]
            patterns = [
                c for c in commands if c["command"].startswith("solid.pattern.")
            ]
            assert len(patterns) == 1
            assert len(patterns[0]["params"]["features"]) == 1
            assert not any(c["command"] == "solid.combine" for c in commands)
            _verify_positioned_pattern(forge, backend, native_query, rotated, 6, 0)
            forge.save(output / "model.sc")
        finally:
            _write(output, "session", backend.trace)
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify_positioned_pattern(fresh, reopened, native_query, rotated, 6, 0)
            for name, value, center in (
                ("station_mm", 9, (9, 0)),
                ("lateral_mm", -4, (9, -4)),
            ):
                change = native_query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
                _verify_positioned_pattern(
                    fresh, reopened, native_query, rotated, *center
                )
            fresh.save(output / "edited.sc")
        finally:
            _write(output, "reopen-session", reopened.trace)


def _verify_positioned_pattern(forge, backend, query, rotated, station, lateral):
    (body,) = forge.measure()
    assert body.name == "Base" and body.closed
    assert body.volume_mm3 == pytest.approx(40 * 40 * 12 - 2 * math.pi * 4 * 12)
    extents = (6, 20, 20) if rotated else (20, 20, 6)
    assert body.minimum == pytest.approx(tuple(-value for value in extents))
    assert body.maximum == pytest.approx(extents)
    faces = query(backend, "model.faces", {"body": "Base"})["faces"]
    i = 2 if rotated else 0
    observed = {
        (
            round(face["cylinder"]["origin"][i], 6),
            round(face["cylinder"]["origin"][1], 6),
        )
        for face in faces
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
    }
    assert observed == {(station, lateral), (station, lateral + 12)}
