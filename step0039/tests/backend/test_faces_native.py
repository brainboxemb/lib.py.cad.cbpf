"""Native topology proof without exposing a public runtime query service."""

import json
import os
from dataclasses import asdict
from pathlib import Path

import pytest

from forge import Box, Cylinder, Face, Faces, ForgeError, Sphere
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge
from forge.ir import ModelIR
from forge.ir.shape import ShapeIR

STEP = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("case", ["face_selection", "cut", "rotated", "sphere", "step"])
def test_native_faces(case):
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text())
    output = evidence / "examples" / f"native_{case}_faces"
    if case == "face_selection":
        output = evidence / "examples/face_selection"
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
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    if case == "face_selection":
        ir = forge.load_file_model(STEP / "examples/face_selection/model.py")
    else:
        body = Box(60, 40, 10)
        if case == "cut":
            body = body - Cylinder(d=8, h=20)
        elif case == "rotated":
            body = body.rotate(y=90)
        elif case == "sphere":
            body = Sphere(5)
        else:
            body = body + Box(20, 20, 10).move(x=10, z=10)
        ir = ModelIR((body.to_ir(),))
    source = ir.objects[0]
    assert isinstance(source, ShapeIR)
    observed = []
    with forge:
        result = forge.execute(ir)
        body_name = result.created_bodies[0]
        if case in {"sphere", "step"}:
            with pytest.raises(ForgeError) as caught:
                backend._resolve_face(Face(source, Faces.TOP), body_name)
            assert caught.value.code == (
                "FACE_NOT_FOUND" if case == "sphere" else "AMBIGUOUS_FACE"
            )
        else:
            expected = {
                Faces.TOP: (2, 8),
                Faces.BOTTOM: (2, -2),
                Faces.LEFT: (0, -10),
                Faces.RIGHT: (0, 50),
                Faces.FRONT: (1, -15),
                Faces.BACK: (1, 25),
            }
            if case == "rotated":
                expected[Faces.TOP] = (2, 30)
            selectors = list(Faces) if case == "face_selection" else [Faces.TOP]
            for selector in selectors:
                bound = backend._resolve_face(Face(source, selector), body_name)
                axis, coordinate = expected[selector]
                if case == "cut":
                    coordinate = 5
                assert bound.point[axis] == pytest.approx(coordinate, abs=1e-6)
                assert bound.body == body_name
                observed.append(asdict(bound))
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
    assert len(result.created_bodies) == 1
    assert sum(
        item.to_dict()["command"] == "solid.box" for item in backend.last_commands
    ) == (0 if case == "sphere" else 2 if case == "step" else 1)
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps({"result": "passed", "observed_faces": observed}, indent=2)
    )
