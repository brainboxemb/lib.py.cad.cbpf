"""Native parameter table, dependency and saved-design edit qualification."""

import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Cylinder, Parameter, Sphere
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir.model import ModelIR

STEP = Path(__file__).resolve().parents[2]


def test_parameter_box_native_edit():
    output, command = _runtime("parameter_box")
    forge = Forge()
    ir = forge.load_file_model(STEP / "examples/parameter_box/model.py")
    assert ir.to_dict() == json.loads(
        (STEP / "examples/parameter_box/expected-ir.yml").read_text()
    )
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        result = forge.execute(ir)
        assert not result.simulated
        before = forge.measure()
        _verify_box(before, (54, 57, 10))
        table = _table(backend)
        assert set(table) == {
            "width_mm",
            "wall_mm",
            "inner_mm",
            "height_mm",
            "scale_ratio",
        }
        assert table["inner_mm"]["value"] == pytest.approx(54)
        assert set(table["inner_mm"]["uses"]) == {"width_mm", "wall_mm"}
        assert table["scale_ratio"]["unit"] == ""
        assert all(table[name]["unit"] == "mm" for name in set(table) - {"scale_ratio"})
        forge.save(design)
        forge.screenshot(output / "preview.png")

    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design.resolve())})
        _verify_box(fresh.measure(), (54, 57, 10))
        response = _query(
            reopened, "parameters.change", {"name": "width_mm", "expression": 80}
        )
        assert response["errors"] == []
        assert response["recomputed"] >= 1
        after = fresh.measure()
        _verify_box(after, (74, 77, 10))
        changed = _table(reopened)
        assert changed["inner_mm"]["value"] == pytest.approx(74)
        assert set(changed["inner_mm"]["uses"]) == {"width_mm", "wall_mm"}
        response = _query(
            reopened, "parameters.change", {"name": "scale_ratio", "expression": 3}
        )
        assert response["errors"] == []
        final = fresh.measure()
        _verify_box(final, (74, 77, 15))
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {
                **asdict(result),
                "status": "passed",
                "commands": [c.to_dict() for c in backend.last_commands],
            },
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in before],
                "parameters": table,
                "after_edit": [asdict(body) for body in after],
                "after_ratio_edit": [asdict(body) for body in final],
                "after_parameters": changed,
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


@pytest.mark.parametrize("kind", ["cylinder", "sphere"])
def test_parameter_primitive_native_edit(kind):
    output, command = _runtime(f"parameter_{kind}")
    if kind == "cylinder":
        body = Cylinder(d=Parameter("diameter_mm", 10), h=Parameter("height_mm", 20))
        parameter = "height_mm"
        new_value = 30
        initial_volume = 500 * math.pi
        final_volume = 750 * math.pi
        minimum, maximum = (-5, -5, -15), (5, 5, 15)
    else:
        body = Sphere(Parameter("radius_mm", 10))
        parameter = "radius_mm"
        new_value = 15
        initial_volume = 4000 * math.pi / 3
        final_volume = 4500 * math.pi
        minimum, maximum = (-15, -15, -15), (15, 15, 15)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((body.to_ir(),)))
        assert not result.simulated
        (before,) = forge.measure()
        assert before.volume_mm3 == pytest.approx(initial_volume)
        response = _query(
            backend, "parameters.change", {"name": parameter, "expression": new_value}
        )
        assert response["errors"] == []
        (after,) = forge.measure()
        assert after.closed
        assert after.volume_mm3 == pytest.approx(final_volume)
        assert after.minimum == pytest.approx(minimum)
        assert after.maximum == pytest.approx(maximum)
        forge.save(output / "model.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


def _runtime(case):
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples" / case
    output.mkdir(parents=True, exist_ok=True)
    command = (
        "docker",
        "run",
        "--rm",
        "-i",
        "--network",
        "none",
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "-e",
        "HOME=/tmp",
        "-v",
        f"{output}:{output}",
        runtime["image_id"],
        "solidcraft-cli",
    )
    return output, command


def _query(backend, command, params):
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )


def _table(backend):
    result = _query(backend, "parameters.list", {"filter": "user"})
    assert result["cycles"] == []
    return {row["name"]: row for row in result["parameters"]}


def _verify_box(bodies, dimensions):
    (body,) = bodies
    assert body.closed
    assert body.volume_mm3 == pytest.approx(math.prod(dimensions))
    assert body.minimum == pytest.approx(tuple(-value / 2 for value in dimensions))
    assert body.maximum == pytest.approx(tuple(value / 2 for value in dimensions))
