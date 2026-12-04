"""Prove a single published input drives the full native CSG model."""

import json
from dataclasses import asdict

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

SOURCE = """from forge import Axis, Box, Cylinder, Sphere
size_mm = 50
sphere_radius_mm = size_mm / 1.5
bore_radius_mm = size_mm / 3
body = Sphere(r=sphere_radius_mm, name="CsgCube") & Box(
    size_mm, size_mm, size_mm
)
hole_x = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.X)
hole_y = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Y)
hole_z = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Z)
model = body - (hole_x + hole_y + hole_z)
"""


def test_csg_cube_single_parameter_save_reopen():
    output, command = _runtime("parameter_publication_csg")
    forge = Forge()
    model = forge.load_model(SOURCE)
    assert [p.name for p in model.parameters] == ["size_mm"]
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        assert not result.simulated
        assert set(_table(backend)) == {"size_mm"}
        (before,) = forge.measure()
        assert before.closed and before.volume_mm3 > 0
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened,
            "parameters.change",
            {"name": "size_mm", "expression": 80},
        )
        assert changed["errors"] == []
        assert set(_table(reopened)) == {"size_mm"}
        (after,) = fresh.measure()
        assert after.closed
        scale = 80 / 50
        assert after.volume_mm3 == pytest.approx(before.volume_mm3 * scale**3)
        assert after.minimum == pytest.approx(tuple(v * scale for v in before.minimum))
        assert after.maximum == pytest.approx(tuple(v * scale for v in before.maximum))
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(before)],
                "after_edit": [asdict(after)],
                "published_parameters": ["size_mm"],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
