"""Direct backend plan for finite joins and cuts on historical cap datums."""

import pytest

from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import (
    BooleanIR,
    Circle2DIR,
    ExtrudeIR,
    Rectangle2DIR,
    Shape3DIR,
    SketchIR,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import Reference
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Plane


def test_historical_cap_targets_current_receiver():
    """Distinguish the historical datum owner from the native material receiver.

    Given: A base, a back guide joined to it and a cut on the base's front.
    When: The backend translates their neutral material history.
    Then: Each attached extrusion targets the current body, with the original
          front's symbolic origin and no topology selection.
    """
    depth = ParameterIR("depth_mm", LiteralIR(10), "mm")
    base = Shape3DIR(
        ExtrudeIR(SketchIR("Base", Plane.XZ, (Rectangle2DIR(60, 40),)), depth)
    )
    guide = Shape3DIR(
        ExtrudeIR(
            SketchIR("Guide", Reference(base, "back"), (Rectangle2DIR(20, 10),)), 3
        )
    )
    joined = Shape3DIR(BooleanIR(base, guide))
    cut = Shape3DIR(
        ExtrudeIR(
            SketchIR("Cut", Reference(base, "front"), (Circle2DIR(4),)),
            2,
            Direction.NEGATIVE,
        )
    )
    plan = ShapeTranslator().translate_shape(Shape3DIR(BooleanIR(joined, cut, "cut")))

    assert len(plan) == 3
    assert plan[1].target == 0
    assert plan[2].target == 1
    assert plan[2].extrusion is not None
    datum = plan[2].extrusion.datum
    assert datum is not None and datum.support is None
    assert datum.frame.point == (0, -10, 0)
    assert datum.frame.z == (0, -1, 0)
    params = datum.sketch_command("Cut").to_dict()["params"]
    assert "depth_mm" in params["plane"]["origin"][1]


def test_unrelated_historical_owner_is_rejected():
    """Reject an unrelated reference rather than rebuilding the source body.

    Given: Two independent equal extrusion IRs and a cut on the first owner.
    When: The adapter plans the cut on the second owner.
    Then: The exact receiver boundary prevents the unrelated operation.
    """
    first = Shape3DIR(ExtrudeIR(Rectangle2DIR(60, 40), 10))
    second = Shape3DIR(ExtrudeIR(Rectangle2DIR(60, 40), 10))
    cut = Shape3DIR(
        ExtrudeIR(
            SketchIR("Cut", Reference(first, "top"), (Circle2DIR(4),)),
            2,
            Direction.NEGATIVE,
        )
    )
    with pytest.raises(ForgeError, match="exact unshifted Boolean source"):
        ShapeTranslator().translate_shape(Shape3DIR(BooleanIR(second, cut, "cut")))
