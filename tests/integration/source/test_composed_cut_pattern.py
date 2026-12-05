"""Native lowering of exact selected composed cuts without expanding instances."""

import pytest

from forge import Anchor, Axis, Box, Cone, Cylinder, ForgeError, Plane
from forge.backend.solidcraft.translators.shape import ShapeTranslator
from forge.forge import Forge


@pytest.mark.verifies("VER-SOLPAT-COMPOSED-BINDING", id="TEST-SOLPAT-COMPOSED-BINDING")
def test_composed_cut_binds_ordered_observed_features():
    """Given: A reusable placed cylinder/frustum union selected by identity.
    When: Translate its subtraction and rectangular feature pattern.
    Then: Two direct cuts target one body and the pattern binds both features.
    """
    body = Box(100, 10, 40)
    hole = Cylinder(d=3, h=1.5, axis=Axis.Y, anchor=Anchor.FRONT) + Cone(
        d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
    ).move(y=1.5)
    bore = hole.move(x=-30, y=-5, z=-10)
    body = body - bore
    model = body.rectangular_pattern(bore, count=(3, 2), spacing=20, plane=Plane.XZ)
    plan = ShapeTranslator().translate_shape(model.to_ir())
    assert len(plan) == 4
    assert plan[1].target == 0 and plan[2].target == 1
    assert plan[1].pattern_source and plan[2].pattern_source
    for index, name, base in (
        (1, "solid.cylinder", [-30, -5, -10]),
        (2, "solid.cone", [-30, -3.5, -10]),
    ):
        command = plan[index].command.bind("Plate", None).to_dict()
        assert command["command"] == name
        assert command["params"]["base"] == base
        assert command["params"]["operation"] == "cut"
        assert command["params"]["targets"] == ["Plate"]
    command = plan[-1].command
    assert command.feature_sources == (1, 2)
    bound = command.bind("Plate", None).bind_features(("Cylinder1", "Cone1"))
    assert bound.to_dict()["params"]["features"] == ["Cylinder1", "Cone1"]
    with pytest.raises(ValueError, match="Invalid observed"):
        command.bind_features(("Cylinder1", "Cylinder1"))


@pytest.mark.verifies(
    "VER-SOLPAT-COMPOSED-SYMBOLIC", id="TEST-SOLPAT-COMPOSED-SYMBOLIC"
)
def test_symbolic_placed_composed_cut_retains_offsets():
    """Given: A model with symbolic cutter dimensions and group placement.
    When: The exact cut is lowered to direct native features.
    Then: Both primitive centers retain the authored placement expression.
    """
    model = Forge().load_model(
        """
from forge import Anchor, Axis, Box, Cone, Cylinder, Plane

depth_mm = 5
straight_mm = 1.5
body = Box(100, 2 * depth_mm, 40)
hole = Cylinder(
    d=3, h=straight_mm, axis=Axis.Y, anchor=Anchor.FRONT
) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=straight_mm)
bore = hole.move(x=-30, y=-depth_mm, z=-10)
body = body - bore
body = body.rectangular_pattern(bore, count=(3, 2), spacing=20, plane=Plane.XZ)
"""
    )
    plan = ShapeTranslator().translate(model)
    assert len(plan) == 4
    cylinder, cone = [
        step.command.bind("Plate", None).to_dict()["params"] for step in plan[1:3]
    ]
    assert "depth_mm" in cylinder["base"][1]
    assert "depth_mm" in cone["base"][1]
    assert "straight_mm" in cone["base"][1]
    assert cylinder["height"] == "straight_mm"


@pytest.mark.verifies("VER-SOLPAT-COMPOSED-SCOPE", id="TEST-SOLPAT-COMPOSED-SCOPE")
def test_composed_cut_scope_does_not_change_other_booleans():
    """Given: An unpatterned cut, a mixed Boolean tool and a circular request.
    When: Translate their native operations.
    Then: Unpatterned composition retains Combine; unsupported groups fail early.
    """
    plate = Box(100, 10, 40)
    cylinder = Cylinder(d=3, h=1.5, axis=Axis.Y)
    cone = Cone(d=3, top_d=2, h=0.5, axis=Axis.Y).move(y=1)
    group = cylinder + cone
    cut = plate - group
    plan = ShapeTranslator().translate_shape(cut.to_ir())
    command = plan[-1].command.bind("Plate", "Tool").to_dict()
    assert command["command"] == "solid.combine"
    with pytest.raises(ForgeError, match="require a rectangular pattern"):
        ShapeTranslator().translate_shape(cut.circular_pattern(group, count=3).to_ir())
    mixed = cylinder - cone
    with pytest.raises(ForgeError, match="unnamed union"):
        ShapeTranslator().translate_shape(
            (plate - mixed).rectangular_pattern(mixed, count=(2, 2), spacing=20).to_ir()
        )
