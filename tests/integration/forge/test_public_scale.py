"""Execute the documented public material scale example."""

import json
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
