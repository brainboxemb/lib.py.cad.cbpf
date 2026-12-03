"""Same public Forge intent, independent real CAD kernels and saved edits."""

import json
import math
import os
import subprocess

import pytest
from test_mitcad_feasibility_native import _IMAGE
from test_parameters_native import _query, _runtime

from forge.backend.mitcad import MitcadBackend
from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

_SOURCE = """
from forge import Anchor, Box, Hole, Parameter

height = Parameter("height_mm", 10)
bore = Parameter("bore_mm", 6)
body = Box(60, 40, height, anchor=Anchor.BOTTOM, name="Plate")
body = body.fillet(2)
model = body + Hole(d=bore, through_all=True).on(body.top)
"""


def test_same_authored_model_two_native_backends():
    output, solidcraft_command = _runtime("native_two_backend_plate")
    subprocess.run(["docker", "pull", _IMAGE], check=True, timeout=180)
    mitcad_output = output / "mitcad"
    mitcad_output.mkdir(exist_ok=True)
    mitcad_command = (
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
        f"{mitcad_output}:{mitcad_output}",
        _IMAGE,
        "mitcad-cli",
    )
    compiler = Forge()
    model = compiler.load_model(_SOURCE, filename="two_backend_plate.py")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    solidcraft = SolidCraftBackend(solidcraft_command, workspace=output)
    mitcad = MitcadBackend(mitcad_command, workspace=mitcad_output)
    for backend, path in (
        (solidcraft, output / "plate.sc"),
        (mitcad, mitcad_output / "plate.mitcad"),
    ):
        forge = Forge()
        forge.configure_backend(backend)
        label = "mitcad" if isinstance(backend, MitcadBackend) else "solidcraft"
        try:
            with forge:
                result = forge.execute(model)
                assert not result.simulated
                assert len(result.created_bodies) == 1
                if isinstance(backend, MitcadBackend):
                    assert len(result.created_features) == 3
                    assert all(isinstance(uid, str) for uid in result.created_features)
                    assert result.created_bodies == tuple(
                        row["uid"] for row in backend._bodies()
                    )
                    assert result.created_features == tuple(
                        row["uid"] for row in backend._timeline()
                    )
                else:
                    # Preserve the existing SolidCraft returned-handle contract:
                    # the primitive body is not reported as a created feature.
                    assert len(result.created_features) == 2
                    assert all(isinstance(uid, int) for uid in result.created_features)
                    commands = [c.to_dict()["command"] for c in backend.last_commands]
                    assert "solid.box" in commands
                    assert "solid.fillet" in commands
                    assert "solid.hole" in commands
                _verify(forge, 10, 6)
                forge.save(path)
            assert path.is_file()
        finally:
            (output / f"{label}-session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )

    for backend, path in (
        (SolidCraftBackend(solidcraft_command, workspace=output), output / "plate.sc"),
        (
            MitcadBackend(mitcad_command, workspace=mitcad_output),
            mitcad_output / "plate.mitcad",
        ),
    ):
        fresh = Forge()
        fresh.configure_backend(backend)
        label = "mitcad" if isinstance(backend, MitcadBackend) else "solidcraft"
        try:
            with fresh:
                if isinstance(backend, MitcadBackend):
                    backend.reopen(path)
                else:
                    _query(backend, "doc.open", {"path": str(path.resolve())})
                _verify(fresh, 10, 6)
                for name, value, height, bore in (
                    ("height_mm", 14, 14, 6),
                    ("bore_mm", 8, 14, 8),
                ):
                    if isinstance(backend, MitcadBackend):
                        backend._command(
                            {"cmd": "set_parameter", "name": name, "value": value}
                        )
                        (body,) = backend._bodies()
                        faces = backend._topology("faces", body["uid"])
                        holes = [
                            face
                            for face in faces
                            if face.get("surface") == "cylinder"
                            and face.get("radius") == pytest.approx(bore / 2)
                        ]
                        assert len(holes) == 1
                        assert holes[0]["origin"][:2] == pytest.approx([0, 0])
                    else:
                        changed = _query(
                            backend,
                            "parameters.change",
                            {"name": name, "expression": value},
                        )
                        assert changed["errors"] == []
                    _verify(fresh, height, bore)
                fresh.save(path.with_stem("edited"))
        finally:
            (output / f"{label}-reopen-session.json").write_text(
                json.dumps(backend.trace, indent=2)
            )


def _verify(forge, height, bore):
    (body,) = forge.measure()
    area = 2400 - 4 * (4 - math.pi) - math.pi * (bore / 2) ** 2
    assert body.closed
    assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-6)
    assert body.maximum == pytest.approx((30, 20, height), abs=1e-6)
    assert body.volume_mm3 == pytest.approx(area * height, rel=1e-6)
