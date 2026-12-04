"""Native named operations: exact generated cap selection and saved edits."""

import json

import pytest
from test_parameters_native import _query, _runtime

from forge import FRONT, RIGHT, Box, Edges, Faces, Parameter
from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_named_operation_cap_native(kind):
    output, command = _runtime("named_operation_" + kind)
    depth = Parameter("depth_mm", 24)
    body = Box(60, 40, depth, name="Plate")
    body = getattr(body, kind)(4, edges=FRONT + RIGHT, name="outer")
    selector = Edges.from_operation("outer", faces=(Faces.TOP,))
    model = body.chamfer(0.5, edges=selector + selector)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            result = forge.execute(ModelIR((model.to_ir(),)))
            assert result.created_bodies == ("Plate",)
            modifiers = [
                c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
            ]
            assert len(modifiers) == 2
            assert modifiers[0].name == "outer"
            assert len(modifiers[1].references) == 1
            (actual,) = forge.measure()
            assert actual.closed
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            changed = _query(
                reopened, "parameters.change", {"name": "depth_mm", "expression": 30}
            )
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed
            assert edited.maximum[2] == pytest.approx(15)
            assert edited.volume_mm3 > actual.volume_mm3
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
