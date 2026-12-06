"""Neutral patterns and named-cut history contracts."""

import pytest

from cbpf import Axis, Box, Cylinder, ForgeError, Parameter, Plane, feature
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator


@pytest.mark.verifies("VER-SOLPAT-GRID-PLANE", id="TEST-SOLPAT-GRID-PLANE")
def test_grid_plane_and_count():
    model = Box(10, 6, 4).rectangular_pattern(
        count=(3, 2), spacing=(30, 20), plane=Plane.XZ
    )
    plan = ShapeTranslator().translate_shape(model.to_ir())
    command = plan[-1].command.bind("seed", None).to_dict()
    assert command["params"]["dir1"] == [1, 0, 0]
    assert command["params"]["dir2"] == [0, 0, 1]
    assert command["params"]["count2"] == 2


@pytest.mark.verifies("VER-SOLPAT-NAMED-CUT", id="TEST-SOLPAT-NAMED-CUT")
def test_named_cut_is_distinct_from_body():
    plate = Box(200, 80, 10)
    cutter = Cylinder(d=8, h=20).move(x=-60)
    with feature("hole") as hole:
        plate = plate - cutter
    result = plate.linear_pattern(feature=hole, count=4, spacing=30, direction=Axis.X)
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert plan[1].named_feature == "hole"
    assert plan[-1].command.feature_sources == (1,)
    bound = plan[-1].command.bind("plate", None).bind_features(("ObservedCut",))
    assert bound.to_dict()["params"]["features"] == ["ObservedCut"]
    assert "bodies" not in bound.to_dict()["params"]


@pytest.mark.verifies("VER-SOLPAT-FOREIGN-FEATURE", id="TEST-SOLPAT-FOREIGN-FEATURE")
def test_wrong_feature_owner():
    plate = Box(200, 80, 10)
    cutter = Cylinder(d=8, h=20)
    with feature("hole") as hole:
        plate = plate - cutter
    with pytest.raises(ForgeError):
        Box(20, 10, 5).linear_pattern(feature=hole, count=4, spacing=30)


@pytest.mark.verifies("VER-SOLPAT-EMPTY-FEATURE", id="TEST-SOLPAT-EMPTY-FEATURE")
def test_empty_feature():
    with pytest.raises(ForgeError):
        with feature("empty"):
            pass


@pytest.mark.verifies("VER-SOLPAT-TERMINAL-BODY", id="TEST-SOLPAT-TERMINAL-BODY")
def test_terminal_body_pattern():
    model = Box(10, 6, 4).linear_pattern(count=4, spacing=30, direction=Axis.Y)
    with pytest.raises(ForgeError):
        ShapeTranslator().translate_shape(model.move(x=2).to_ir())


@pytest.mark.parametrize(
    "public,native", [("start", "right"), ("center", "center"), ("end", "left")]
)
@pytest.mark.verifies("VER-SOLPAT-ALIGNMENT", id="TEST-SOLPAT-ALIGNMENT")
def test_solid_alignment_is_neutral_until_native_lowering(public, native):
    body = Box(10, 6, 4)
    for model in (
        body.linear_pattern(count=4, spacing=30, alignment=public),
        body.rectangular_pattern(count=(4, 3), spacing=30, alignment=(public, "end")),
        body.circular_pattern(count=4, angle=120, alignment=public),
    ):
        ir = model.to_ir()
        assert ir.geometry.alignment[0] == public
        command = ShapeTranslator().translate_shape(ir)[-1].command
        assert command.params["alignment"] == native
        if ir.geometry.kind == "rectangular":
            assert command.params["alignment2"] == "left"


@pytest.mark.parametrize("old", ["left", "right", "invalid"])
@pytest.mark.verifies(
    "VER-SOLPAT-INVALID-ALIGNMENT", id="TEST-SOLPAT-INVALID-ALIGNMENT"
)
def test_old_solid_alignment_is_rejected(old):
    with pytest.raises(ForgeError):
        Box(10, 6, 4).linear_pattern(count=4, spacing=30, alignment=old)


@pytest.mark.parametrize("kind", ["linear", "rectangular"])
@pytest.mark.parametrize("symbolic", [False, True])
def test_one_original_retains_exact_applied_pattern(kind, symbolic):
    """Given: A cut and original-inclusive count one.
    When: Author a linear or rectangular pattern.
    Then: Retain the native pattern and its exact source, not a no-op.
    """
    count = Parameter("copies_count", 1) if symbolic else 1
    plate = Box(60, 40, 8)
    tool = Cylinder(d=4, h=20).move(x=-15)
    cut = plate - tool
    if kind == "linear":
        result = cut.linear_pattern(tool, count=count, spacing=20)
    else:
        result = cut.rectangular_pattern(tool, count=(count, 1), spacing=20)
    plan = ShapeTranslator().translate_shape(result.to_ir())
    assert len(plan) == 3
    assert plan[-1].target == 1
    command = plan[-1].command
    assert command.count == 1
    assert command.feature_sources == (1,)
    assert command.params["count1"] == ("copies_count" if symbolic else 1)


@pytest.mark.parametrize("count", [0, -1, 1.5, 501])
def test_pattern_count_one_does_not_relax_other_cardinality_checks(count):
    """Reject invalid total cardinality in both rectangular directions."""
    with pytest.raises(ForgeError):
        Box(10, 6, 4).linear_pattern(count=count, spacing=20)
    with pytest.raises(ForgeError):
        Box(10, 6, 4).rectangular_pattern(count=(1, count), spacing=20)
