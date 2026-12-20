"""Check independent extrusion wire fields from neutral intent."""

import pytest

from cbpf.backend.solidcraft.translators.extrude import ExtrudeTranslator
from cbpf.ir import BoxIR, Circle2DIR, Shape3DIR, SketchIR
from cbpf.ir.construction_plane import ConstructionPlaneIR
from cbpf.ir.extrude import ExtrudeIR, ToObjectIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR, scale_scalar
from cbpf.ir.shape import Face
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Direction, Faces, Plane


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-LOWERING", id="TEST-EXTRUDE-EXTENT-LOWERING"
)
@pytest.mark.parametrize("side", ["finite", "lower", "upper", "both"])
def test_independent_extent_lowering(side):
    """Given: Neutral signed intervals with finite or open endpoints.
    When: Translate the selected extent and bind a sketch identity.
    Then: Preserve the independent expressions and primary open direction.
    """
    finite = ParameterIR("finite_mm", LiteralIR(0), "mm")
    stock = Shape3DIR(BoxIR(40, 40, 20))
    source = SketchIR("Bore", Face(stock, Faces.TOP), (Circle2DIR(10),))
    bounds = {
        "finite": (scale_scalar(finite, -1), 10),
        "lower": (None, finite),
        "upper": (scale_scalar(finite, -1), None),
        "both": (None, None),
    }[side]
    plan = ExtrudeTranslator().translate(ExtrudeIR(source, bounds))
    command = plan.command
    assert command.through_all == (side != "finite")
    assert command.direction == (
        "positive" if side in {"finite", "upper"} else "negative"
    )
    assert command.through_all2 == (side == "both")
    if side != "both":
        assert isinstance(command.distance2, str)
        assert "finite_mm" in command.distance2
        assert (
            command.bind_sketch(7, ()).to_dict()["params"]["distance2"]
            == command.distance2
        )


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-LOWERING", id="TEST-EXTRUDE-REFERENCE-LOWERING"
)
def test_reference_start_and_next_lowering():
    """Given: Neutral plane endpoints, starts and one-sided next termination.
    When: Translate each operation without resolving a fixed distance.
    Then: Retain the selected plane and independent offset or next direction.
    """
    source = SketchIR("Profile", Plane.XY, (Circle2DIR(10),))
    offset = ParameterIR("offset_mm", LiteralIR(3), "mm")
    upper = ConstructionPlaneIR(Plane.XY, moves=((0, 0, 20),))
    translator = ExtrudeTranslator()
    plan = translator.translate(ExtrudeIR(source, (0, ToObjectIR(upper, offset))))
    assert plan.to_plane is upper
    assert plan.command.distance is None
    assert plan.command.to_offset == "offset_mm"
    plan = translator.translate(
        ExtrudeIR(source, 10, start_offset=offset, from_object=upper)
    )
    assert plan.from_plane is upper
    assert plan.command.distance == 10
    assert plan.command.start_offset == "offset_mm"
    plan = translator.translate(
        ExtrudeIR(source, None, Direction.NEGATIVE, to_next=True)
    )
    assert plan.command.to_next and plan.command.direction == "negative"
    assert plan.command.distance is None


@pytest.mark.verifies(
    "VER-EXTRUDE-INDEPENDENT-EXTENTS-LOWERING", id="TEST-REFERENCE-PLANE-PARALLEL"
)
@pytest.mark.parametrize(
    "reference", [Plane.XZ, ConstructionPlaneIR(Plane.XY, rotations=((20, 0, 0),))]
)
def test_reference_plane_must_be_parallel(reference):
    """Given: A standard XY sketch and a nonparallel reference plane.
    When: Translate the extent and validate the selected plane.
    Then: The incompatible reference plane is rejected.
    """
    source = SketchIR("Profile", Plane.XY, (Circle2DIR(10),))
    plan = ExtrudeTranslator().translate(ExtrudeIR(source, (0, ToObjectIR(reference))))
    with pytest.raises(ForgeError, match="parallel"):
        plan.validate_reference_planes()
