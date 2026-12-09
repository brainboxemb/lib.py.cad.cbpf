"""Composite support intent and backend selection, without a running kernel."""

import pytest

from cbpf import Axis, Box, Cylinder, Faces, ForgeError, Hole, Parameter
from cbpf.backend.mitcad.plan import Plan
from cbpf.backend.references import ObservedFace, select_planar_face
from cbpf.backend.solidcraft.commands.align import AlignCommand
from cbpf.backend.solidcraft.commands.combine import CombineCommand
from cbpf.backend.solidcraft.translators import ShapeTranslator
from cbpf.ir.model import ModelIR
from cbpf.ir.shape import AttachmentIR


def test_composite_join_preserves_exact_symbolic_support():
    plate = Cylinder(d=100, h=Parameter("thickness_mm", 10))
    hole = Hole(d=9).on(plate.top, x=35)
    patterned = (plate + hole).circular_pattern(hole, count=6, axis=Axis.Z)
    child = Cylinder(d=44, h=Parameter("height_mm", 16))
    mounted = child.on(patterned.top, x=Parameter("offset_mm", 0))
    attachment = mounted.to_ir().geometry
    assert isinstance(attachment, AttachmentIR)
    assert attachment.requires_observed_support
    assert attachment.target.owner is patterned.to_ir()
    model = ModelIR(((patterned + mounted).to_ir(),))
    plan, roots = ShapeTranslator().plan_model(model)
    (align_index,) = [
        index
        for index, step in enumerate(plan)
        if isinstance(step.command, AlignCommand)
    ]
    align = plan[align_index]
    assert align.attachment is not None
    assert align.attachment.target_face.owner is patterned.to_ir()
    assert align.attachment.target_face.local
    assert isinstance(plan[roots[0]].command, CombineCommand)
    assert plan[roots[0]].target == align.attachment.support
    assert plan[roots[0]].tool == align_index + 1
    assert plan[align_index + 1].command.offset == ("offset_mm", 0, 0)
    assert {parameter.name for parameter in model.parameters} == {
        "thickness_mm",
        "height_mm",
        "offset_mm",
    }
    with pytest.raises(ForgeError) as caught:
        Plan.from_model(model)
    assert caught.value.code == "BACKEND_UNSUPPORTED_OPERATION"


@pytest.mark.verifies(
    "VER-SHAPE-TOP-PROJECTION", id="TEST-SHAPE-TOP-PROJECTION"
)
def test_local_top_projects_actual_plane_points_and_explicit_face_stays_strict():
    """Given: A rotated owner and two matching observed plane normals.
    When: Resolve its local top and an explicit right face.
    Then: Local top selects the highest plane; explicit right is ambiguous.
    """
    owner = Cylinder(d=20, h=10, axis=Axis.X) + Box(5, 5, 5)
    reference = Hole(d=3).on(owner.top).face
    candidates = [
        ObservedFace("low", (1, 0, 0), (5, 0, 100)),
        ObservedFace("high", (1, 0, 0), (12, 0, -100)),
        ObservedFace("other", (0, 0, 1), (100, 0, 50)),
    ]
    assert select_planar_face(reference, "body", candidates).handle == "high"
    explicit = owner.face(Faces.RIGHT)
    with pytest.raises(ForgeError) as caught:
        select_planar_face(explicit, "body", candidates)
    assert caught.value.code == "AMBIGUOUS_FACE"


@pytest.mark.parametrize(
    ("point", "code"),
    [(None, "FACE_PICK_UNAVAILABLE"), ((0, 0, 10), "AMBIGUOUS_FACE")],
)
def test_composite_top_fails_closed(point, code):
    owner = Box(30, 30, 10) + Box(10, 10, 5)
    reference = Hole(d=3).on(owner.top).face
    candidates = [
        ObservedFace(1, (0, 0, 1), (0, 0, 10)),
        ObservedFace(2, (0, 0, 1), point),
    ]
    with pytest.raises(ForgeError) as caught:
        select_planar_face(reference, "body", candidates)
    assert caught.value.code == code


def test_composite_attachment_never_falls_back_to_numeric_geometry():
    target = Box(30, 30, 10) + Box(10, 10, 10)
    child = Box(5, 5, 5).on(target.top)
    with pytest.raises(ForgeError, match="exact live support"):
        ShapeTranslator().translate_shape(child.to_ir())
    with pytest.raises(ForgeError, match="exact join receiver"):
        ShapeTranslator().translate_shape((Box(30, 30, 10) + child).to_ir())
