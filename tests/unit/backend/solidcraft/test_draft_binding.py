"""Translate and bind Draft without executing CAD."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands.draft import DraftCommand
from cbpf.backend.solidcraft.faces import select_named_planar_face
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, DraftIR, ExtrudeIR, ModelIR, Shape3DIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.sketch import ContourIR, ContourVertexIR, LineSegmentIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Faces, Plane


@pytest.mark.verifies("VER-DRAFT-WIRE", id="TEST-DRAFT-WIRE")
def test_draft_binds_exact_receiver_faces_and_plane():
    """Given: A symbolic angle and a translated neutral plane.
    When: Translate and bind the actual receiver, face names and plane ID.
    Then: One solid.draft request retains these exact bindings.
    """
    source = Shape3DIR(BoxIR(20, 12, 6), name="Slide")
    angle = ParameterIR("draft_deg", LiteralIR(5), "deg")
    plane = ConstructionPlaneIR(Plane.YZ, moves=((-10, 0, 0),))
    model = ModelIR(
        (
            Shape3DIR(
                DraftIR(source, angle, (Faces.FRONT, Faces.BACK), plane, (1, 0, 0))
            ),
        )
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


@pytest.mark.verifies("VER-DRAFT-PROFILE-WIRE", id="TEST-DRAFT-PROFILE-WIRE")
def test_named_draft_plans_exact_cap_observations():
    """Given: A direct offset negative contour extrusion.
    When: Plan named Draft with two inclined profile segments.
    Then: Request only their two cap boundaries from the exact receiver.
    """
    points = ((-6, 0), (6, 0), (3, 6), (-3, 6))
    sketch = SketchIR(
        "Section",
        Plane.YZ,
        (
            ContourIR(
                tuple(
                    ContourVertexIR(point, f"v{i}") for i, point in enumerate(points)
                ),
                tuple(LineSegmentIR(f"s{i}") for i in range(4)),
            ),
        ),
        offset=24,
    )
    source = Shape3DIR(ExtrudeIR(sketch, 12, direction=Direction.NEGATIVE))
    model = ModelIR(
        (Shape3DIR(DraftIR(source, -5, ("s1", "s3"), Plane.YZ, (-1, 0, 0))),)
    )
    plan = ShapeTranslator().translate(model)
    step = plan[-1]
    assert isinstance(step.command, DraftCommand)
    assert step.command.selection == ("s1", "s3")
    assert step.named_source == step.target
    assert step.named_source is not None
    assert plan[step.named_source].extrusion is not None
    assert {(pick.name, pick.extent) for pick in step.named_picks} == {
        ("s1", -12),
        ("s1", 0),
        ("s3", -12),
        ("s3", 0),
    }
    assert step.command.bind("Slide", None).bind_faces(("a", "b")).to_dict() == {
        "command": "solid.draft",
        "params": {
            "body": "Slide",
            "faces": ["a", "b"],
            "angle": -5,
            "neutral": "YZ",
            "pull": [-1, 0, 0],
        },
    }


@pytest.mark.verifies("VER-DRAFT-PROFILE-OBSERVED", id="TEST-DRAFT-PROFILE-OBSERVED")
@pytest.mark.parametrize(
    "fault", [None, "foreign", "missing", "ambiguous", "inexact", "curved"]
)
def test_named_draft_observed_planar_face(fault):
    """Given: One exact inclined planar face in a measured face response.
    When: Select its observed identity or corrupt that evidence.
    Then: Return only the exact planar face on the live receiver or reject.
    """
    row = {
        "name": "side",
        "index": 2,
        "exact": True,
        "plane_normal": [0, 0.8, 0.6],
        "point": [10, 4, 3],
    }
    response = {"body": "Slide", "faces": [row]}
    if fault == "foreign":
        response["body"] = "Other"
    elif fault == "missing":
        response["faces"] = []
    elif fault == "ambiguous":
        response["faces"] = [row, {**row, "index": 3}]
    elif fault == "inexact":
        row["exact"] = False
    elif fault == "curved":
        row["plane_normal"] = None
    if fault is None:
        selected = select_named_planar_face("side", "Slide", response)
        assert selected.index == 2 and selected.name == "side"
        assert selected.normal == (0, 0.8, 0.6)
    else:
        with pytest.raises(ForgeError):
            select_named_planar_face("side", "Slide", response)
