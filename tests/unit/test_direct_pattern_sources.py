"""Direct applied operand identity, independent of explicit history naming."""

import pytest

from forge import Box, Cylinder, Faces, ForgeError, Hole, Polygon2D, Rectangle2D, Sketch
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.forge import Forge


@pytest.mark.verifies("VER-SOLPAT-EXACT-HOLE", id="TEST-SOLPAT-EXACT-HOLE")
def test_exact_hole_not_geometrically_equal_new_operand():
    plate = Box(100, 60, 10)
    hole = Hole(d=8).on(plate.top, x=-35, y=-15)
    equal = Hole(d=8).on(plate.top, x=-35, y=-15)
    assert hole == equal and hole is not equal
    applied = plate + hole
    result = applied.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
    pattern = result.to_ir().geometry
    assert pattern.feature_source() is applied.to_ir()
    assert pattern.source_step == 0
    assert pattern.to_dict()["feature"] is None
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert plan[1].pattern_source and plan[1].named_feature is None
    assert plan[-1].command.feature_sources == (1,)
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied.rectangular_pattern(equal, count=(2, 2), spacing=(70, 30))


@pytest.mark.verifies("VER-SOLPAT-EARLIER-CUT", id="TEST-SOLPAT-EARLIER-CUT")
def test_earlier_cut_not_last_operation_and_explicit_cut_result():
    plate = Box(100, 60, 10)
    first = Cylinder(d=6, h=20).move(x=-30)
    second = Cylinder(d=8, h=20).move(x=30)
    cut = plate - first
    applied = cut - second
    for source in (first, cut):
        result = applied.linear_pattern(source, count=2, spacing=20)
        pattern = result.to_ir().geometry
        assert pattern.source_step == 1
        assert pattern.feature_source() is cut.to_ir()
        plan = ShapeTranslator().translate_shape(result.to_ir())
        assert plan[1].pattern_source and not plan[2].pattern_source
        assert plan[-1].command.feature_sources == (1,)


@pytest.mark.verifies("VER-SOLPAT-EXTRUDE-CUT", id="TEST-SOLPAT-EXTRUDE-CUT")
def test_attached_through_all_extrude_is_applied_operation_not_tool_body():
    plate = Box(120, 80, 10)
    with Sketch("Vent", plane=plate.face(Faces.TOP)) as sketch:
        Rectangle2D(20, 5).move(x=-40)
    vent = sketch.extrude(through_all=True)
    applied = plate - vent
    result = applied.linear_pattern(vent, count=3, spacing=30)
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert len(plan) == 3
    assert plan[1].pattern_source and plan[1].extrusion is not None
    assert plan[-1].command.feature_sources == (1,)


@pytest.mark.parametrize("kind", ["linear", "rectangular", "circular", "path"])
@pytest.mark.verifies("VER-SOLPAT-ALL-KINDS", id="TEST-SOLPAT-ALL-KINDS")
def test_all_patterns_accept_same_applied_source(kind):
    plate = Box(160, 120, 10)
    hole = Hole(d=6).on(plate.top, x=20)
    plate = plate + hole
    if kind == "linear":
        result = plate.linear_pattern(hole, count=3, spacing=20)
    elif kind == "rectangular":
        result = plate.rectangular_pattern(hole, count=(2, 2), spacing=20)
    elif kind == "circular":
        result = plate.circular_pattern(hole, count=4)
    else:
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (100, 0), (100, 60), (0, 60)])
        result = plate.path_pattern(hole, path=path, count=3, spacing=20)
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert plan[-1].command.feature_sources == (1,)


@pytest.mark.verifies("VER-SOLPAT-INVALID-SOURCES", id="TEST-SOLPAT-INVALID-SOURCES")
def test_unapplied_unrelated_and_multiply_applied_source_are_rejected():
    plate = Box(100, 60, 10)
    cutter = Cylinder(d=6, h=20)
    for receiver in (plate, Box(100, 60, 10) - Cylinder(d=6, h=20)):
        with pytest.raises(ForgeError, match="exactly one applied cut"):
            receiver.linear_pattern(cutter, count=2, spacing=20)
    applied_twice = (plate - cutter) - cutter
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied_twice.linear_pattern(cutter, count=2, spacing=20)
    hole = Hole(d=6).at(0, 0, 5)
    applied_twice = (plate + hole) + hole
    with pytest.raises(ForgeError, match="exactly one applied cut"):
        applied_twice.linear_pattern(hole, count=2, spacing=20)


def test_model_authoring_csg_root_does_not_require_model_variable():
    model = Forge().load_model(
        """
from forge import Axis, Box, Cylinder, Sphere

size_mm = 50
sphere_radius_mm = size_mm / 1.5
bore_radius_mm = size_mm / 3

body = Sphere(r=sphere_radius_mm, name="CsgCube") & Box(
    size_mm, size_mm, size_mm
)
hole_x = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.X)
hole_y = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Y)
hole_z = Cylinder(r=bore_radius_mm, h=size_mm, axis=Axis.Z)
body = body - (hole_x + hole_y + hole_z)
"""
    )
    (root,) = model.objects
    assert root.name == "CsgCube"
    assert root.geometry.operation == "cut"
    assert [parameter.name for parameter in model.parameters] == ["size_mm"]
