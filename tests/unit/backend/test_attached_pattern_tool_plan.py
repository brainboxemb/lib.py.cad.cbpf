"""Plan ordinary attached extrusion tools without changing authored ownership."""

from dataclasses import replace

import pytest

from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.commands.pattern import PatternCommand
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import BoxIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR, Face, ShapeIR
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Faces, Plane


def _intent(kind, count=1):
    plate = ShapeIR(BoxIR(60, 40, 5), name="Plate")
    entities = (
        (Rectangle2DIR(4, 6, (-20, -10)),)
        if kind == "rectangle"
        else (Circle2DIR(6, (-20, -10)), Circle2DIR(2.5, (-20, -10)))
    )
    sketch = SketchIR("Post", Face(plate, Faces.TOP), entities)
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    seed = ShapeIR(ExtrudeIR(sketch, height))
    tool = ShapeIR(
        BodyPatternIR(
            seed,
            "rectangular",
            (count, count),
            (15, 20),
            (1, 0, 0),
            direction2=(0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
        )
    )
    return ShapeIR(BooleanIR(plate, tool, "join")), tool, seed


@pytest.mark.verifies(
    "VER-SHAPE-ATTACHED-PATTERN-PLAN", id="TEST-SHAPE-ATTACHED-PATTERN-PLAN"
)
@pytest.mark.parametrize("kind", ["rectangle", "annulus"])
@pytest.mark.parametrize("count", [1, 2])
def test_attached_pattern_equivalent_plan(kind, count):
    """Given: A face-attached extrusion patterned as an ordinary tool.
    When: Compare its plan to the explicit applied repeat and a later face cut.
    Then: Preserve the exact sketch and receiver, including count one.
    """
    root, tool, seed = _intent(kind, count)
    before = root.to_dict()
    plan = ShapeTranslator().translate_shape(root)
    assert root.to_dict() == before
    assert root.geometry.right is tool
    assert tool.geometry.source is seed
    assert not tool.geometry.has_feature_source
    applied = ShapeIR(BooleanIR(root.geometry.left, seed, "join"))
    equivalent = ShapeIR(replace(tool.geometry, source=applied, operation_ref=0))
    assert plan == ShapeTranslator().translate_shape(equivalent)
    assert len(plan) == 3
    assert isinstance(plan[1].command, ExtrudeCommand)
    assert plan[1].command.operation == "join"
    assert plan[1].extrusion.sketch is seed.geometry.source
    assert plan[1].target == 0 and plan[1].pattern_source
    assert plan[1].tool is None
    assert isinstance(plan[2].command, PatternCommand)
    assert plan[2].command.feature_sources == (1,)
    assert plan[2].target == 1 and plan[2].result_role == "single"
    sketch = SketchIR("Port", Face(root, Faces.FRONT), (Rectangle2DIR(2, 2),))
    later = ShapeIR(BooleanIR(root, ShapeIR(ExtrudeIR(sketch, -2)), "cut"))
    next_plan = ShapeTranslator().translate_shape(later)
    assert next_plan[:3] == plan
    assert next_plan[-1].target == 2
    assert next_plan[-1].extrusion.sketch is sketch


@pytest.mark.verifies(
    "VER-SHAPE-ATTACHED-PATTERN-PLAN", id="TEST-SHAPE-ATTACHED-PATTERN-LIMITS"
)
@pytest.mark.parametrize(
    "fault",
    [
        "foreign",
        "detached",
        "cut",
        "negative",
        "symmetric",
        "interval",
        "through-all",
        "taper",
        "offset-circles",
        "equal-circles",
        "single-circle",
        "symbolic-profile",
        "shifted-seed",
        "named-seed",
        "different-axes",
        "center",
        "reverse",
        "shared-seed",
        "shared-tool",
    ],
)
def test_attached_pattern_scope(fault):
    """Given: An attached pattern outside the approved profile and ownership scope.
    When: Plan the ordinary Boolean.
    Then: Refuse before executing rather than silently reinterpret the tool.
    """
    root, tool, seed = _intent("rectangle")
    plate = root.geometry.left
    extrusion = seed.geometry
    sketch = extrusion.source
    if fault == "foreign":
        sketch = replace(sketch, plane=Face(replace(plate), Faces.TOP))
    elif fault == "detached":
        sketch = replace(sketch, plane=Plane.XY)
    elif fault == "negative":
        extrusion = replace(extrusion, distance=-2)
    elif fault == "symmetric":
        extrusion = replace(extrusion, direction=Direction.BOTH)
    elif fault == "interval":
        extrusion = replace(extrusion, distance=(-1, 2))
    elif fault == "through-all":
        extrusion = replace(extrusion, distance=None, through_all=True)
    elif fault == "taper":
        extrusion = replace(extrusion, taper_deg=5)
    elif fault == "offset-circles":
        sketch = replace(sketch, entities=(Circle2DIR(6), Circle2DIR(2.5, (1, 0))))
    elif fault == "equal-circles":
        sketch = replace(sketch, entities=(Circle2DIR(6), Circle2DIR(6)))
    elif fault == "single-circle":
        sketch = replace(sketch, entities=(Circle2DIR(6),))
    elif fault == "symbolic-profile":
        width = ParameterIR("width_mm", LiteralIR(6), "mm")
        sketch = replace(sketch, entities=(Rectangle2DIR(4, width),))
    seed = replace(seed, geometry=replace(extrusion, source=sketch))
    if fault == "shifted-seed":
        seed = replace(seed, position=(1, 0, 0))
    elif fault == "named-seed":
        seed = replace(seed, name="Tool")
    pattern = replace(tool.geometry, source=seed)
    if fault == "different-axes":
        pattern = replace(pattern, direction=(0, 1, 0), direction2=(1, 0, 0))
    elif fault == "center":
        pattern = replace(pattern, alignment=("center", "start"))
    elif fault == "reverse":
        pattern = replace(pattern, reversed=(True, False))
    tool = replace(tool, geometry=pattern)
    root = replace(
        root, geometry=BooleanIR(plate, tool, "cut" if fault == "cut" else "join")
    )
    objects = (
        (root, seed)
        if fault == "shared-seed"
        else (root, tool)
        if fault == "shared-tool"
        else (root,)
    )
    with pytest.raises(ForgeError) as caught:
        ShapeTranslator().translate(ModelIR(objects))
    assert caught.value.phase == "backend_translation"
