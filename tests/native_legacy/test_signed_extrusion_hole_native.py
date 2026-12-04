"""Native #287 qualification of independent signed extrusion cap holes."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    Box,
    Close,
    CountersinkHole,
    Hole,
    LineTo,
    Parameter,
    Path2D,
    Plane,
    Right,
    Sketch,
    Start,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "issue287"


def test_signed_extrusion_local_caps_and_scoped_holes():
    output, command = _runtime("extrusion_hole_signed_caps")
    thickness = Parameter("gusset_mm", 5)
    x = Parameter("hole_x_mm", 16)
    y = Parameter("hole_y_mm", 22)
    with Sketch("Upper", plane=Plane.XY) as sketch:
        Path2D([Start(0, 0), Right(60), LineTo(0, 60), Close()])
    upper = sketch.extrude(-thickness, name="Upper")
    upper = upper + CountersinkHole(
        d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
    ).on(upper.bottom, x=x, y=-y)
    with Sketch("Lower", plane=Plane.XY) as sketch:
        Path2D([Start(0, 0), Right(60), LineTo(0, 60), Close()])
    lower = sketch.extrude(thickness, name="Lower")
    lower = lower + Hole(d=14, through_all=True).on(lower.top, x=x, y=y)
    neighbor = Box(12, 12, 6, name="Neighbor").move(x=16, y=22, z=20)
    model = ModelIR((upper.to_ir(), lower.to_ir(), neighbor.to_ir()))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert result.created_bodies == ("Upper", "Lower", "Neighbor")
            _signed_bodies(forge, backend, 5, 16, 22)
            holes = [
                c.to_dict()["params"]
                for c in backend.last_commands
                if c.to_dict()["command"] == "solid.hole"
            ]
            assert [hole["targets"] for hole in holes] == [["Upper"], ["Lower"]]
            assert all(
                "depth" not in hole and "direction" not in hole for hole in holes
            )
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _signed_bodies(fresh, reopened, 5, 16, 22)
            for name, value in (("gusset_mm", 6), ("hole_x_mm", 18), ("hole_y_mm", 21)):
                change = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == []
            _signed_bodies(fresh, reopened, 6, 18, 21)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def test_exact_consumer_mft_corner_bracket_and_saved_edits():
    output, command = _runtime("extrusion_hole_exact_consumer")
    expected = json.loads((FIXTURES / "model.expected.json").read_text())
    forge = Forge()
    model = forge.load_file_model(FIXTURES / "model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            _consumer_body(forge, backend, expected)
            commands = [c.to_dict() for c in backend.last_commands]
            holes = [c for c in commands if c["command"] == "solid.hole"]
            assert len(holes) == 4
            assert all("sketch" in c["params"] for c in holes[:2])
            assert all("depth" not in c["params"] for c in holes[:2])
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _consumer_body(fresh, reopened, expected)
            assert len(expected["edits"]) == 10
            for edit in expected["edits"]:
                change = _query(
                    reopened,
                    "parameters.change",
                    {"name": edit["name"], "expression": edit["value"]},
                )
                assert change["errors"] == [], edit["name"]
                _consumer_body(fresh, reopened, edit)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def test_documented_extrusion_countersink():
    output, command = _runtime("extrusion_hole_bottom")
    folder = Path(__file__).resolve().parents[2] / "examples/extrusion_hole_bottom"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (body,) = forge.measure()
        assert body.name == "Plate" and body.closed
        assert body.minimum == pytest.approx((-30, -20, -5))
        assert body.maximum == pytest.approx((30, 20, 0))
        r, big = 2.75, 5.25
        extra = math.pi * (big - r) * (big**2 + big * r - 2 * r**2) / 3
        assert body.volume_mm3 == pytest.approx(12000 - math.pi * r**2 * 5 - extra)
        faces = _query(backend, "model.faces", {"body": "Plate"})["faces"]
        (cone,) = [face for face in faces if face.get("cone")]
        assert cone["cone"]["apex"] == pytest.approx((10, 5, 0.25))
        assert cone["cone"]["axis"] == pytest.approx((0, 0, -1))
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
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _signed_bodies(forge, backend, thickness, x, y):
    bodies = {body.name: body for body in forge.measure()}
    assert set(bodies) == {"Upper", "Lower", "Neighbor"}
    assert all(body.closed for body in bodies.values())
    r, big = 2.75, 5.25
    extra = math.pi * (big - r) * (big**2 + big * r - 2 * r**2) / 3
    assert bodies["Upper"].volume_mm3 == pytest.approx(
        1800 * thickness - math.pi * r**2 * thickness - extra
    )
    assert bodies["Lower"].volume_mm3 == pytest.approx(
        1800 * thickness - math.pi * 7**2 * thickness
    )
    assert bodies["Neighbor"].volume_mm3 == pytest.approx(864)
    assert bodies["Upper"].minimum == pytest.approx((0, 0, -thickness))
    assert bodies["Upper"].maximum == pytest.approx((60, 60, 0))
    assert bodies["Lower"].minimum == pytest.approx((0, 0, 0))
    assert bodies["Lower"].maximum == pytest.approx((60, 60, thickness))
    upper_faces = _query(backend, "model.faces", {"body": "Upper"})["faces"]
    lower_faces = _query(backend, "model.faces", {"body": "Lower"})["faces"]
    (cone,) = [face for face in upper_faces if face.get("cone")]
    assert cone["cone"]["apex"] == pytest.approx((x, y, -thickness + big))
    assert cone["cone"]["axis"] == pytest.approx((0, 0, -1))
    assert cone["cone"]["half_angle_deg"] == pytest.approx(45)
    for faces, radius in ((upper_faces, r), (lower_faces, 7)):
        (cyl,) = [face["cylinder"] for face in faces if face.get("cylinder")]
        assert cyl["origin"][:2] == pytest.approx((x, y))
        assert abs(cyl["axis"][2]) == pytest.approx(1)
        assert cyl["radius"] == pytest.approx(radius)


def _consumer_body(forge, backend, expected):
    (body,) = forge.measure()
    (contract,) = expected["bodies"]
    assert body.closed
    assert body.minimum == pytest.approx(contract["minimum"], abs=0.0001)
    assert body.maximum == pytest.approx(contract["maximum"], abs=0.0001)
    assert body.volume_mm3 == pytest.approx(contract["volume_mm3"], abs=0.01)
    faces = _query(backend, "model.faces", {"body": body.name})["faces"]
    for wall in expected.get("cylindrical_walls", []):
        axis = "xyz".index(wall["axis"])
        transverse = [i for i in range(3) if i != axis]
        matches = [
            face
            for face in faces
            if face.get("cylinder")
            and abs(face["cylinder"]["axis"][axis]) == pytest.approx(1)
            and face["cylinder"]["radius"] == pytest.approx(wall["radius_mm"])
            and [face["cylinder"]["origin"][i] for i in transverse]
            == pytest.approx(wall["center_mm"], abs=0.0001)
        ]
        assert len(matches) == 1, wall
    for cone in expected.get("conical_faces", []):
        (actual,) = [face for face in faces if face.get("cone")]
        assert actual["cone"]["apex"] == pytest.approx(cone["apex_mm"], abs=0.0001)
        assert actual["cone"]["axis"] == pytest.approx(cone["axis"])
        assert actual["cone"]["half_angle_deg"] == pytest.approx(cone["half_angle_deg"])
        assert actual["area"] == pytest.approx(cone["area_mm2"])
