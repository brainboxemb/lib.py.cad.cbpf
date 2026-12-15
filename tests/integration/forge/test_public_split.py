"""Execute the documented public material partition."""

import json
from dataclasses import asdict

import pytest


@pytest.mark.verifies("VER-SHAPE-PLANE-PARTITION-EXAMPLE", id="TEST-SPLIT-EXAMPLE")
def test_split_documented_example(native_case, forge_session, snapshot_examples):
    """Given: The public 20 by 8 by 6 mm box.
    When: Partition along the centered YZ plane.
    Then: Measure two closed 480 mm³ bodies and retain the evidence.
    """
    output, command = native_case("material_split")
    folder = snapshot_examples / "material_split"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == 2
        assert set(result.created_bodies) == {body.name for body in measured}
        for body, x in zip(measured, (-10, 0), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx((x, -4, 0))
            assert body.maximum == pytest.approx((x + 10, 4, 6))
            assert body.volume_mm3 == pytest.approx(480)
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        assert split["plane"] == {"normal": [1, 0, 0], "origin": [0, 0, 0]}
        assert split["body"] in result.created_bodies
        assert not any(row["command"] == "solid.combine" for row in wire)
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body) for body in measured],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies("VER-SHAPE-SPLIT-RETENTION-EXAMPLE", id="TEST-KEEP-EXAMPLE")
def test_retention_documented_example(native_case, forge_session, snapshot_examples):
    """Given: A public 20 by 8 by 6 mm box.
    When: Retain the positive side of the centered YZ partition.
    Then: Measure one closed 480 mm³ body and retain the evidence.
    """
    output, command = native_case("material_split_retention")
    folder = snapshot_examples / "material_split_retention"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((0, -4, 0))
        assert body.maximum == pytest.approx((10, 4, 6))
        assert body.volume_mm3 == pytest.approx(480)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        (remove,) = [row["params"] for row in wire if row["command"] == "solid.remove"]
        assert split["plane"] == {"normal": [1, 0, 0], "origin": [0, 0, 0]}
        assert split["body"] == body.name
        (discarded,) = remove["bodies"]
        assert discarded != body.name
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


@pytest.mark.verifies("VER-SHAPE-SPLIT-MOVE-EXAMPLE", id="TEST-KEEP-MOVE-EXAMPLE")
def test_retention_move_documented_example(
    native_case, forge_session, snapshot_examples
):
    """Given: A public 20 by 8 by 6 mm box.
    When: Retain the positive side of the centered YZ partition and move it.
    Then: Measure one closed 480 mm³ body and retain the evidence.
    """
    output, command = native_case("material_split_move")
    folder = snapshot_examples / "material_split_move"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        (body,) = backend.measure()
        assert body.closed
        assert body.minimum == pytest.approx((0, 11, 0))
        assert body.maximum == pytest.approx((10, 19, 6))
        assert body.volume_mm3 == pytest.approx(480)
        assert result.created_bodies == (body.name,)
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        (remove,) = [row["params"] for row in wire if row["command"] == "solid.remove"]
        assert split["plane"] == {"normal": [1, 0, 0], "origin": [0, 0, 0]}
        assert split["body"] == body.name
        (discarded,) = remove["bodies"]
        assert discarded != body.name
        (move,) = [row["params"] for row in wire if row["command"] == "solid.move"]
        assert move == {"bodies": [body.name], "translate": [0, 15, 0]}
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


@pytest.mark.verifies("VER-SHAPE-SPLIT-ROLES-EXAMPLE", id="TEST-SPLIT-ROLES-EXAMPLE")
def test_independent_split_documented_example(
    native_case, forge_session, snapshot_examples
):
    """Given: The public 20 by 8 by 6 mm box.
    When: Split and independently move both sides away from the plane.
    Then: Measure both closed halves and exactly one partition feature.
    """
    output, command = native_case("material_split_roles")
    folder = snapshot_examples / "material_split_roles"
    with forge_session(output, command) as (forge, backend):
        model = forge.load_file_model(folder / "model.py")
        authored = json.loads((folder / "expected-ir.yml").read_text())
        assert model.to_dict() == authored
        result = forge.execute(model)
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == 2
        assert set(result.created_bodies) == {body.name for body in measured}
        for body, x in zip(measured, (-25, 15), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx((x, -4, 0))
            assert body.maximum == pytest.approx((x + 10, 4, 6))
            assert body.volume_mm3 == pytest.approx(480)
        wire = [item.to_dict() for item in backend.last_commands]
        (split,) = [
            row["params"] for row in wire if row["command"] == "solid.split_body"
        ]
        assert split["body"] == measured[1].name
        moves = [row["params"] for row in wire if row["command"] == "solid.move"]
        assert moves == [
            {"bodies": [measured[0].name], "translate": [-15, 0, 0]},
            {"bodies": [measured[1].name], "translate": [15, 0, 0]},
        ]
        assert not any(row["command"] == "solid.remove" for row in wire)
        assert model.to_dict() == authored
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    evidence = {
        "ir.json": authored,
        "execution.json": {**asdict(result), "status": "passed"},
        "verification.json": {
            "result": "passed",
            "execution_id": result.execution_id,
            "bodies": [asdict(body) for body in measured],
        },
    }
    for name, value in evidence.items():
        (output / name).write_text(json.dumps(value, indent=2))
