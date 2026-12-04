"""Retain the public native SolidCraft plate contract without a second kernel."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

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


def test_solidcraft_parametric_fillet_hole_plate():
    """Preserve native feature identity, material and saved parameter edits."""
    output, command = _runtime("native_composition_plate")
    forge = Forge()
    model = forge.load_model(_SOURCE, filename="composition_plate.py")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    path = output / "plate.sc"
    with forge:
        try:
            result = forge.execute(model)
            assert not result.simulated
            assert len(result.created_bodies) == 1
            assert len(result.created_features) == 2
            assert all(isinstance(uid, int) for uid in result.created_features)
            commands = [c.to_dict()["command"] for c in backend.last_commands]
            assert "solid.box" in commands
            assert "solid.fillet" in commands
            assert "solid.hole" in commands
            _verify(forge, 10, 6)
            forge.save(path)
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    assert path.is_file()
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(path.resolve())})
            _verify(fresh, 10, 6)
            for name, value, height, bore in (
                ("height_mm", 14, 14, 6),
                ("bore_mm", 8, 14, 8),
            ):
                changed = _query(
                    reopened, "parameters.change", {"name": name, "expression": value}
                )
                assert changed["errors"] == []
                _verify(fresh, height, bore)
            fresh.save(path.with_stem("edited"))
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify(forge, height, bore):
    (body,) = forge.measure()
    area = 2400 - 4 * (4 - math.pi) - math.pi * (bore / 2) ** 2
    assert body.closed
    assert body.minimum == pytest.approx((-30, -20, 0), abs=1e-6)
    assert body.maximum == pytest.approx((30, 20, height), abs=1e-6)
    assert body.volume_mm3 == pytest.approx(area * height, rel=1e-6)
