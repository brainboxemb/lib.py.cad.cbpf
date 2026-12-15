"""Execute the documented public material scale example."""

import json
import math
from dataclasses import asdict

import pytest


@pytest.mark.verifies("VER-SHAPE-SCALE-EXAMPLE", id="TEST-SCALE-EXAMPLE")
def test_scale_documented_example(native_case, forge_session, snapshot_examples):
    """Given: A public 20 by 10 by 4 mm box.
    When: Scale XYZ by 2, 0.5 and 1 about the owner origin.
    Then: Measure one 40 by 5 by 4 mm body of 800 mm³.
    """
    output, command = native_case("material_scale")
    folder = snapshot_examples / "material_scale"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((-20, -2.5, -2))
        assert body.maximum == pytest.approx((20, 2.5, 2))
        assert body.volume_mm3 == pytest.approx(800)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        (args,) = [row["params"] for row in wire if row["command"] == "solid.scale"]
        assert args == {
            "bodies": [body.name],
            "origin": [0, 0, 0],
            "factors": [2, 0.5, 1],
        }
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies(
    "VER-SHAPE-SCALE-COMPOSITION-EXAMPLE", id="TEST-SCALE-COMPOSITION-EXAMPLE"
)
def test_public_scale_composition_example(
    native_case, forge_session, snapshot_examples
):
    """Given: A displaced box scaled about a fixed point and moved.
    When: Rotate around the transformed authored origin.
    Then: Measure the expected 2 by 12 by 8 mm body at the affine location.
    """
    output, command = native_case("material_scale_composition")
    folder = snapshot_examples / "material_scale_composition"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((21, -5, -4))
        assert body.maximum == pytest.approx((23, 7, 4))
        assert body.volume_mm3 == pytest.approx(192)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        transforms = [
            row for row in wire if row["command"] in ("solid.scale", "solid.move")
        ]
        assert [row["command"] for row in transforms] == [
            "solid.scale",
            "solid.move",
            "solid.move",
        ]
        assert all(row["params"]["bodies"] == [body.name] for row in transforms)
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies(
    "VER-SHAPE-PRIMITIVE-SCALE-EXAMPLE", id="TEST-PRIMITIVE-SCALE-EXAMPLE"
)
def test_public_primitive_scale_example(native_case, forge_session, snapshot_examples):
    """Given: A public sphere of radius 6 mm.
    When: Scale XYZ by 2, 0.5 and 1.
    Then: Measure the closed ellipsoid with unchanged volume.
    """
    output, command = native_case("material_primitive_scale")
    folder = snapshot_examples / "material_primitive_scale"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((-12, -3, -6))
        assert body.maximum == pytest.approx((12, 3, 6))
        assert body.volume_mm3 == pytest.approx(288 * math.pi)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        (args,) = [row["params"] for row in wire if row["command"] == "solid.scale"]
        assert args == {
            "bodies": [body.name],
            "origin": [0, 0, 0],
            "factors": [2, 0.5, 1],
        }
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies(
    "VER-SHAPE-ASSOCIATIVE-SCALE-EXAMPLE", id="TEST-ASSOCIATIVE-SCALE-EXAMPLE"
)
def test_public_associative_scale_example(
    native_case, forge_session, snapshot_examples
):
    """Given: A public model with corner and center scale pivots.

    When: Execute the model and measure its material.
    Then: Preserve the selected pivots, geometry and receiver identity.
    """
    output, command = native_case("material_associative_scale")
    folder = snapshot_examples / "material_associative_scale"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((5, 5, 2))
        assert body.maximum == pytest.approx((25, 10, 4))
        assert body.volume_mm3 == pytest.approx(200)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        scales = [row["params"] for row in wire if row["command"] == "solid.scale"]
        assert len(scales) == 2
        assert scales[0]["about"]["type"] == "vertex"
        assert scales[0]["about"]["at"] == [20, 10, 4]
        assert len(set(scales[0]["about"]["edges"])) == 3
        assert scales[1] == {
            "bodies": [body.name],
            "about": "centre",
            "factors": [2, 1, 1],
        }
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body)],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))
