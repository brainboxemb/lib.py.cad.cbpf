import json
import math
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Box, Cylinder, Plane, Rectangle2D, Sketch, Sphere
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR

STEP = Path(__file__).resolve().parents[2]


def test_native_copy_retains_one_source_history_and_independent_geometry():
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples/body_copy"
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
    forge = Forge()
    forge.configure_logging(output / "logs")
    ir = forge.load_file_model(STEP / "examples/body_copy/model.py")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    try:
        with forge:
            result = forge.execute(ir)
            bodies = sorted(forge.measure(), key=lambda body: body.minimum)
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    finally:
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    assert result.created_bodies == ("Left", "RightPlate")
    assert len(result.created_features) == 1
    assert len(bodies) == 2
    assert all(body.closed for body in bodies)
    assert [body.name for body in bodies] == ["Left", "RightPlate"]
    assert bodies[0].volume_mm3 == pytest.approx(24000 - 160 * math.pi)
    assert bodies[1].volume_mm3 == pytest.approx(24000 - 200 * math.pi)
    assert bodies[0].minimum == pytest.approx((-30, -20, -5))
    assert bodies[0].maximum == pytest.approx((30, 20, 5))
    assert bodies[1].minimum == pytest.approx((70, -20, -5))
    assert bodies[1].maximum == pytest.approx((130, 20, 5))
    commands = [item.to_dict() for item in backend.last_commands]
    assert [item["command"] for item in commands] == [
        "solid.box",
        "solid.cylinder",
        "solid.move",
        "body.rename",
        "solid.move",
        "solid.cylinder",
    ]
    assert commands[2]["params"]["copy"] is True
    assert commands[2]["params"]["bodies"] == ["Left"]
    assert commands[5]["params"]["targets"] == ["RightPlate"]
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        reopened._require_session().call(
            "execute",
            {"command": "doc.open", "params": {"path": str(output / "model.sc")}},
        )
        assert sorted(fresh.measure(), key=lambda body: body.minimum) == bodies
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {**asdict(result), "status": "passed", "translated_commands": commands},
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "observed": [asdict(body) for body in bodies],
                "source_realizations": 1,
                "native_copy_count": 1,
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    "case",
    [
        "unnamed",
        "named_extrusion",
        "mirror",
        "same_name",
        "named_union",
        "source_cut",
        "rotation",
    ],
)
def test_native_body_name_edges(case):
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples" / f"body_name_{case}"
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
    if case == "unnamed":
        source = Sphere(5)
        copy = source.copy().move(x=30)
        assert source.name is copy.name is None
        roots = (source, copy)
    elif case == "named_extrusion":
        with Sketch(name="Profile") as sketch:
            Rectangle2D(10, 20)
        source = sketch.extrude(5, name="Extruded")
        roots = (source, source.copy(name="Copied").move(x=40))
    elif case == "mirror":
        source = Box(10, 20, 30, name="Left").move(x=20)
        roots = (source, source.copy(name="Right").mirror(Plane.YZ))
    elif case == "rotation":
        source = Box(10, 20, 30, name="Left")
        roots = (source, source.copy(name="Right").rotate(z=90).move(x=40))
    elif case == "same_name":
        roots = (Box(10, 20, 30, name="Plate").rename("Plate"),)
    elif case == "named_union":
        base = Box(20, 20, 10, name="Base")
        upper = Box(10, 10, 10).move(z=10)
        tip = Box(5, 5, 10).move(z=20)
        roots = (base + (upper + tip),)
    else:
        source = Box(20, 20, 10, name="Original")
        copy = source.copy(name="Uncut").move(x=40)
        roots = (source - Cylinder(d=4, h=20), copy)
    ir = ModelIR(tuple(shape.to_ir() for shape in roots))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    forge.configure_logging(output / "logs")
    with forge:
        result = forge.execute(ir)
        bodies = sorted(forge.measure(), key=lambda body: body.minimum)
        forge.save(output / "model.sc")
    commands = [item.to_dict() for item in backend.last_commands]
    assert len(bodies) == len(roots)
    assert all(body.closed for body in bodies)
    assert set(result.created_bodies) == {body.name for body in bodies}
    if case == "unnamed":
        assert len(set(result.created_bodies)) == 2
        assert [body.volume_mm3 for body in bodies] == pytest.approx(
            [500 * math.pi / 3, 500 * math.pi / 3]
        )
        assert sum(item["command"] == "solid.sphere" for item in commands) == 1
    elif case == "named_extrusion":
        assert result.created_bodies == ("Extruded", "Copied")
        assert [body.volume_mm3 for body in bodies] == pytest.approx([1000, 1000])
        assert sum(item["command"] == "solid.extrude" for item in commands) == 1
    elif case == "mirror":
        assert [body.name for body in bodies] == ["Right", "Left"]
        assert [body.minimum[0] for body in bodies] == pytest.approx([-25, 15])
        assert sum(item["command"] == "solid.box" for item in commands) == 1
    elif case == "rotation":
        assert result.created_bodies == ("Left", "Right")
        assert bodies[0].minimum == pytest.approx((-5, -10, -15))
        assert bodies[1].minimum == pytest.approx((30, -5, -15))
        assert bodies[1].maximum == pytest.approx((50, 5, 15))
        assert [body.volume_mm3 for body in bodies] == pytest.approx([6000, 6000])
        assert sum(item["command"] == "solid.box" for item in commands) == 1
        assert sum("matrix" in item["params"] for item in commands) == 1
        assert len(result.created_features) == 2
    elif case == "same_name":
        assert result.created_bodies == ("Plate",)
        assert [item["command"] for item in commands] == ["solid.box"]
    elif case == "named_union":
        assert result.created_bodies == ("Base",)
        assert bodies[0].volume_mm3 == pytest.approx(5250)
    else:
        assert result.created_bodies == ("Original", "Uncut")
        assert [body.volume_mm3 for body in bodies] == pytest.approx(
            [4000 - 40 * math.pi, 4000]
        )
        assert [item["command"] for item in commands] == [
            "solid.box",
            "solid.move",
            "solid.cylinder",
            "solid.move",
        ]
    if len(roots) == 2:
        assert sum(item["params"].get("copy") is True for item in commands) == 1
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps(
            {**asdict(result), "status": "passed", "translated_commands": commands},
            indent=2,
        )
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "observed": [asdict(body) for body in bodies],
            },
            indent=2,
        )
    )
