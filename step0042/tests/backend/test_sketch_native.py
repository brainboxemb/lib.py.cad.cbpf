import json
import os
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

STEP = Path(__file__).resolve().parents[2]


def test_standalone_sketch_native_history() -> None:
    evidence = Path(os.environ["FORGE_EVIDENCE"])
    runtime = json.loads((evidence / "runtime.json").read_text(encoding="utf-8"))
    output = evidence / "examples/sketch_plate"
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
    ir = forge.load_file_model(STEP / "examples/sketch_plate/model.py")
    (output / "ir.json").write_text(json.dumps(ir.to_dict(), indent=2))
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    execution = {"status": "failed", "backend": "solidcraft", "simulated": False}
    try:
        with forge:
            result = forge.execute(ir)
            assert result.created_bodies == ()
            assert len(result.created_sketches) == 1
            identity = result.created_sketches[0]
            execution["execution_id"] = result.execution_id
            observed = _inspect(backend, identity)
            history = _query(backend, "document.inspect", {"timeline": "summary"})
            assert forge.measure() == ()
            forge.save(design)
            forge.screenshot(output / "preview.png", view="top", width=720, height=540)
        assert design.stat().st_size > 0
        reopened = SolidCraftBackend(command, workspace=output)
        with_reopen = Forge()
        with_reopen.configure_backend(reopened)
        with with_reopen:
            _query(reopened, "doc.open", {"path": str(design.resolve())})
            after = _inspect(reopened, identity)
            after_history = _query(
                reopened, "document.inspect", {"timeline": "summary"}
            )
            assert with_reopen.measure() == ()
        (output / "reopen-session.json").write_text(
            json.dumps(reopened.trace, indent=2)
        )
        checks = {
            "one_sketch": len(history["sketches"]) == 1,
            "one_history_item": len(history["timeline"]) == 1,
            "name_and_identity": observed["name"] == "Plate"
            and observed["id"] == identity,
            "plane": observed["world_plane"]["origin"] == [0, 0, 0]
            and observed["world_plane"]["x_dir"] == [1, 0, 0]
            and observed["world_plane"]["y_dir"] == [0, 1, 0],
            "curves": _geometry_matches(observed),
            "reopen_geometry": _geometry_matches(after),
            "reopen_identity": after["id"] == identity and after["name"] == "Plate",
            "reopen_history": len(after_history["timeline"]) == 1
            and len(after_history["sketches"]) == 1,
            "reopen_plane": after["world_plane"] == observed["world_plane"],
        }
        verification = {
            "execution_id": result.execution_id,
            "expected": {
                "sketch_count": 1,
                "history_count": 1,
                "body_count": 0,
                "name": "Plate",
                "plane": "XY",
                "rectangle": [60, 40],
                "circles": [
                    {"center": [-20, 0], "radius": 4},
                    {"center": [20, 0], "radius": 4},
                ],
            },
            "observed": observed,
            "reopened": after,
            "checks": checks,
            "result": "passed" if all(checks.values()) else "failed",
        }
        (output / "verification.json").write_text(json.dumps(verification, indent=2))
        assert all(checks.values()), verification
        execution["status"] = "passed"
    finally:
        execution["translated_commands"] = [c.to_dict() for c in backend.last_commands]
        execution["command_types"] = [type(c).__name__ for c in backend.last_commands]
        (output / "execution.json").write_text(json.dumps(execution, indent=2))
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
        (output / "solidcraft.stderr.log").write_text(backend.stderr)


def _query(backend, command, params):
    # Qualification uses the native query contract, not a new public Forge API.
    return backend._payload(
        backend._require_session().call(
            "execute", {"command": command, "params": params}
        )
    )


def _inspect(backend, identity):
    return _query(backend, "sketch.inspect", {"sketch": identity})


def _geometry_matches(sketch):
    # SolidCraft may add construction diagonals to a centered rectangle.
    # Verify material-boundary curves, not auxiliary construction geometry.
    curves = [curve for curve in sketch["curves"] if not curve["construction"]]
    lines = [curve for curve in curves if curve["type"] == "line"]
    circles = sorted(
        (curve for curve in curves if curve["type"] == "circle"),
        key=lambda curve: curve["center_at"],
    )
    if len(curves) != 6 or len(lines) != 4 or len(circles) != 2:
        return False
    expected_edges = {
        ((-30, -20), (-30, 20)),
        ((-30, -20), (30, -20)),
        ((-30, 20), (30, 20)),
        ((30, -20), (30, 20)),
    }
    edges = {
        tuple(
            sorted(
                tuple(round(v, 6) for v in curve[key]) for key in ("start_at", "end_at")
            )
        )
        for curve in lines
    }
    return edges == expected_edges and all(
        circle["center_at"] == pytest.approx([x, 0], abs=1e-6)
        and circle["radius"] == pytest.approx(4, abs=1e-6)
        for circle, x in zip(circles, [-20, 20], strict=True)
    )
