"""Verify the exact point selector, topology and expression boundary."""

import pytest

from cbpf.backend.solidcraft.commands.scale import ScaleCommand
from cbpf.backend.solidcraft.executors.topology import scale_vertex_edges
from cbpf.backend.solidcraft.translators.shape import ShapeTranslator
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyRotateIR, ScaleIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Anchor
from cbpf.shared.geometry.scale_pivot import ScalePivot


@pytest.mark.parametrize("vertex", [False, True])
@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-PLAN", id="TEST-ASSOCIATIVE-SCALE-PLAN"
)
def test_associative_scale_plan(vertex):
    """Given: An authored scale selector and a named Box.
    When: Plan and bind the scale command.
    Then: Preserve the receiver and require the complete vertex wire binding.
    """
    source = Shape3DIR(BoxIR(6, 4, 8), name="Stock")
    pivot = ScalePivot.vertex(Anchor.BACK_TOP_RIGHT) if vertex else ScalePivot.center()
    result = Shape3DIR(ScaleIR(source, 1, pivot), name="Stock")
    commands, roots = ShapeTranslator().plan_model(ModelIR((result,)))
    assert roots == (1,)
    assert commands[-1].target == 0
    command = commands[-1].command
    assert isinstance(command, ScaleCommand) and command.identity
    bound = command.bind("Stock", None)
    if vertex:
        assert command.origin == (3, 2, 4)
        with pytest.raises(ValueError, match="complete point"):
            bound.to_dict()
    else:
        assert bound.to_dict()["params"] == {
            "bodies": ["Stock"],
            "about": "centre",
            "factor": 1,
        }


def _edges():
    return {
        "body": "Stock",
        "edges": [
            {"name": "X", "start": [0, 0, 0], "end": [1, 0, 0]},
            {"name": "Y", "start": [0, 1, 0], "end": [0, 0, 0]},
            {"name": "Z", "start": [0, 0, 0], "end": [0, 0, 1]},
            {"name": "Other", "start": [1, 1, 0], "end": [1, 1, 1]},
        ],
    }


@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-PLAN", id="TEST-ASSOCIATIVE-SCALE-EXACT-EDGES"
)
def test_scale_vertex_binding():
    """Given: Observed edges of the named receiver.
    When: Bind the selected vertex.
    Then: Use only its three incident edges.
    """
    names = scale_vertex_edges(_edges(), "Stock", (0, 0, 0))
    assert names == ("X", "Y", "Z")
    command = ScaleCommand(2, (0, 0, 0), False, "Stock", "vertex", names)
    assert command.to_dict()["params"] == {
        "bodies": ["Stock"],
        "factor": 2,
        "about": {"type": "vertex", "at": [0, 0, 0], "edges": ["X", "Y", "Z"]},
    }


@pytest.mark.parametrize(
    "failure", ["owner", "missing", "duplicate", "nan", "ambiguous"]
)
@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-PLAN", id="TEST-ASSOCIATIVE-SCALE-EDGE-REFUSAL"
)
def test_scale_vertex_invalid_observation(failure):
    """Given: Missing, invalid or ambiguous observed edges.
    When: Resolve the selected vertex.
    Then: Reject the observation without a coordinate fallback.
    """
    response = _edges()
    if failure == "owner":
        response["body"] = "Witness"
    elif failure == "missing":
        response["edges"].pop(0)
    elif failure == "duplicate":
        response["edges"][1]["name"] = "X"
    elif failure == "nan":
        response["edges"][1]["end"][0] = float("nan")
    else:
        response["edges"][0]["end"] = [0, 0, 0]
    with pytest.raises(ForgeError):
        scale_vertex_edges(response, "Stock", (0, 0, 0))


@pytest.mark.verifies(
    "VER-SC-SHAPE-ASSOCIATIVE-SCALE-PLAN", id="TEST-ASSOCIATIVE-SCALE-LENGTH-LIMIT"
)
def test_associated_origin_expression_preflight():
    """Given: An affine history with an overlength derived origin expression.
    When: Plan the next rotation.
    Then: Refuse the expression before geometry execution.
    """
    size = ParameterIR("length_mm", LiteralIR(6), "mm")
    angle = ParameterIR("angle_deg", LiteralIR(20), "deg")
    shape = Shape3DIR(BoxIR(size, 4, 8), anchor=Anchor.FRONT_BOTTOM_LEFT)
    for _ in range(5):
        shape = Shape3DIR(BodyRotateIR(shape, (angle, angle, angle)))
    shape = Shape3DIR(ScaleIR(shape, 2, ScalePivot.vertex(Anchor.BACK_TOP_RIGHT)))
    shape = Shape3DIR(BodyRotateIR(shape, (0, 0, angle)))
    with pytest.raises(ForgeError, match="4096"):
        ShapeTranslator().plan_model(ModelIR((shape,)))
