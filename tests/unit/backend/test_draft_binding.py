"""Translate and bind Draft without executing CAD."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, DraftIR, ModelIR, ShapeIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.shared.geometry import Faces, Plane


@pytest.mark.verifies("VER-DRAFT-WIRE", id="TEST-DRAFT-WIRE")
def test_draft_binds_exact_receiver_faces_and_plane():
    """Given: A symbolic angle and a translated neutral plane.
    When: Translate and bind the actual receiver, face names and plane ID.
    Then: One solid.draft request retains these exact bindings.
    """
    source = ShapeIR(BoxIR(20, 12, 6), name="Slide")
    angle = ParameterIR("draft_deg", LiteralIR(5), "deg")
    plane = ConstructionPlaneIR(Plane.YZ, (-10, 0, 0))
    model = ModelIR(
        (ShapeIR(DraftIR(source, angle, (Faces.FRONT, Faces.BACK), plane, (1, 0, 0))),)
    )
    command = ShapeTranslator().translate(model)[-1].command
    assert isinstance(command, DraftCommand)
    assert all(face.owner is source for face in command.selection)
    with pytest.raises(ValueError):
        command.to_dict()
    bound = command.bind("Slide", None)
    with pytest.raises(ValueError):
        bound.bind_faces(("side", "side"))
    bound = bound.bind_faces(("front", "back"))
    with pytest.raises(ValueError):
        bound.to_dict()
    assert replace(bound, neutral_plane=12).to_dict() == {
        "command": "solid.draft",
        "params": {
            "body": "Slide",
            "angle": "draft_deg",
            "faces": ["front", "back"],
            "neutral": 12,
            "pull": [1, 0, 0],
        },
    }
