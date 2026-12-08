"""Pattern source ownership, typed scalar roles and lowering."""

import pytest

from cbpf import (
    Axis,
    Box,
    Circle2D,
    Faces,
    ForgeError,
    Parameter,
    Sketch,
    Vector,
    cadmath,
)
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-SKPAT-GRID-COUNT", id="TEST-SKPAT-GRID-COUNT")
def test_typed_grid_and_derived_count():
    width = Parameter("width_cm", 70)
    margin = Parameter("margin_mm", 40)
    pitch = Parameter("pitch_mm", 76)
    count = Parameter("count_count", cadmath.floor((width - 2 * margin) / pitch) + 1)
    with Sketch() as sketch:
        seed = Circle2D(d=20)
        sketch.rectangular_pattern(seed, count=(count, 7), spacing=pitch)
    model = ModelIR((sketch.to_ir(),))
    assert {p.name: (p.unit, p.evaluate()) for p in model.parameters} == {
        "width_cm": ("cm", 700),
        "margin_mm": ("mm", 40),
        "pitch_mm": ("mm", 76),
        "count_count": ("", 9),
    }
    ir = sketch.to_ir()
    assert len(ir.entities) == 1
    assert len(ir.patterns) == 1
    command = translate_pattern(ir.patterns[0]).bind_source([["seed"]], [])
    assert command.copies == 62
    assert command.to_dict()["params"]["entities"] == ["seed"]
    assert command.to_dict()["params"]["count"] == "count_count"
    assert command.to_dict()["params"]["spacing"] == "pitch_mm"
    assert len(SketchTranslator().translate(ir)) == 4


@pytest.mark.verifies("VER-SKPAT-CHAIN-SOURCE", id="TEST-SKPAT-CHAIN-SOURCE")
def test_circular_and_mirror_chain_retains_source():
    angle = Parameter("angle_deg", 180)
    with Sketch() as sketch:
        seed = Circle2D(d=8).move(x=30)
        row = sketch.circular_pattern(seed, count=3, angle=angle)
        sketch.mirror(row, Axis.X)
    ir = sketch.to_ir()
    assert ir.patterns[1].source.pattern
    assert ir.patterns[1].source.index == 0
    assert ModelIR((ir,)).parameters[0].unit == "deg"
    mirror = translate_pattern(ir.patterns[1]).bind_source([["a"]], [("a", "b", "c")])
    assert mirror.to_dict()["params"]["entities"] == ["a", "b", "c"]


@pytest.mark.parametrize("count", [0, -1, 2.5, True, 501])
@pytest.mark.verifies("VER-SKPAT-INVALID-COUNT", id="TEST-SKPAT-INVALID-COUNT")
def test_invalid_count(count):
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.linear_pattern(seed, count=count, spacing=20)


@pytest.mark.verifies("VER-SKPAT-INVALID-OWNER", id="TEST-SKPAT-INVALID-OWNER")
def test_wrong_owner_and_closed_scope():
    with Sketch() as other:
        seed = Circle2D(d=8)
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            sketch.linear_pattern(seed, count=3, spacing=20)
    with pytest.raises(ForgeError):
        other.circular_pattern(seed, count=3)


@pytest.mark.verifies(
    "VER-SKPAT-INVALID-COUNT-UNIT", id="TEST-SKPAT-INVALID-COUNT-UNIT"
)
def test_dimension_mismatch_rejected():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.linear_pattern(seed, count=Parameter("length_mm", 3), spacing=20)
    with pytest.raises(ForgeError, match="requires"):
        ModelIR((sketch.to_ir(),))


@pytest.mark.verifies(
    "VER-SKPAT-INVALID-COUNT-RATIO", id="TEST-SKPAT-INVALID-COUNT-RATIO"
)
def test_incompatible_ratio_rejected():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.linear_pattern(
            seed,
            count=Parameter("length_mm", 60) / Parameter("angle_deg", 20),
            spacing=20,
        )
    with pytest.raises(ForgeError):
        ModelIR((sketch.to_ir(),))


@pytest.mark.verifies("VER-SKPAT-GRID-BINDING", id="TEST-SKPAT-GRID-BINDING")
def test_grid_binding_uses_observed_positions_not_return_order():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.rectangular_pattern(
            seed,
            count=(3, 3),
            spacing=20,
            alignment="center",
            suppress=[(0, 0), (2, 2)],
        )
    pattern = sketch.to_ir().patterns[0]
    command = translate_pattern(pattern)
    records = [
        {"id": f"c{i}{j}", "type": "circle", "center_at": [i * 20, j * 20]}
        for i in (0, 1, -1)
        for j in (0, 1, -1)
    ]
    assert command.grid is not None
    ids = tuple(record["id"] for record in reversed(records))
    mapping = command.grid.resolve("c00", ids, {"curves": records})
    assert mapping[0, 0] == "c-1-1"
    assert mapping[2, 2] == "c11"
    assert mapping[1, 1] == "c00"


@pytest.mark.parametrize("indices", [[(1, 1)], [(0, 0), (0, 0)], [(3, 0)], [(-1, 0)]])
@pytest.mark.verifies(
    "VER-SKPAT-INVALID-SUPPRESSION", id="TEST-SKPAT-INVALID-SUPPRESSION"
)
def test_invalid_suppression(indices):
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.rectangular_pattern(
                seed,
                count=(3, 3),
                spacing=20,
                alignment="center",
                suppress=indices,
            )


@pytest.mark.verifies("VER-SKPAT-GRID-PAIRS", id="TEST-SKPAT-GRID-PAIRS")
def test_rectangular_pairs_and_shared_spacing():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.rectangular_pattern(
            seed,
            count=(5, 3),
            spacing=(40, 30),
            alignment=("center", "start"),
            reversed=(False, True),
        )
    operation = sketch.to_ir().patterns[0]
    command = translate_pattern(operation).bind_source([["seed"]], [])
    assert command.copies == 14
    params = command.to_dict()["params"]
    assert params["spacing"] == 40
    assert params["spacing2"] == 30
    assert params["alignment"] == "center"
    assert params["alignment2"] == "right"
    assert params["reversed2"] is True


@pytest.mark.verifies("VER-SKPAT-LINEAR-VECTOR", id="TEST-SKPAT-LINEAR-VECTOR")
def test_linear_vector_and_local_direction():
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.linear_pattern(seed, count=5, spacing=40, direction=Vector(1, 1, 0))
    command = translate_pattern(sketch.to_ir().patterns[0]).bind_source([["seed"]], [])
    assert command.copies == 4
    params = command.to_dict()["params"]
    assert params["dir"] == pytest.approx([2**-0.5, 2**-0.5])
    assert params["count2"] == 1


@pytest.mark.parametrize("direction", [Axis.Z, Vector(1, 0, 1), Vector(0, 0, 0)])
@pytest.mark.verifies("VER-SKPAT-INVALID-DIRECTION", id="TEST-SKPAT-INVALID-DIRECTION")
def test_invalid_linear_direction(direction):
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.linear_pattern(seed, count=5, spacing=40, direction=direction)


@pytest.mark.verifies("VER-SKPAT-GRID-COUNT-PAIR", id="TEST-SKPAT-GRID-COUNT-PAIR")
def test_rectangular_requires_two_counts():
    with pytest.raises(ForgeError, match="count"):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.rectangular_pattern(seed, count=5, spacing=40)


@pytest.mark.parametrize(
    "public,native", [("start", "right"), ("center", "center"), ("end", "left")]
)
@pytest.mark.verifies(
    "VER-SKPAT-ALIGNMENT-LOWERING", id="TEST-SKPAT-ALIGNMENT-LOWERING"
)
def test_alignment_is_neutral_until_native_lowering(public, native):
    with Sketch() as sketch:
        seed = Circle2D(d=4).move(x=20)
        sketch.linear_pattern(seed, count=4, spacing=10, alignment=public)
        sketch.circular_pattern(seed, count=3, angle=90, alignment=public)
    for pattern in sketch.to_ir().patterns:
        assert pattern.alignment == public
        assert translate_pattern(pattern).params["alignment"] == native


@pytest.mark.parametrize("old", ["left", "right", "invalid"])
@pytest.mark.verifies("VER-SKPAT-INVALID-ALIGNMENT", id="TEST-SKPAT-INVALID-ALIGNMENT")
def test_old_public_alignment_is_rejected(old):
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, count=4, spacing=10, alignment=old)


@pytest.mark.verifies("VER-SKPAT-AUTO-IR", id="TEST-SKPAT-AUTO-IR")
def test_automatic_pattern_binds_exclusive_cut():
    """Given: One opted-in row with an inline length-driven count.
    When: Resolve the final applied cut and lower the pattern.
    Then: Keep the exact expression and driver and derive one switch.
    """
    length = Parameter("length_mm", 250)
    count = cadmath.max(0, cadmath.floor((length - 91.7) / 100) + 1)
    plate = Box(80, length, 4)
    with Sketch("Optional", plane=plate.face(Faces.TOP)) as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, count=count, spacing=100, auto_suppress=True)
    shape = plate - sketch.extrude(through_all=True)
    model = ModelIR((shape.to_ir(),))
    assert model.configuration is not None
    (switch,) = model.configuration.switches
    assert switch.feature is shape.to_ir()
    assert switch.parameter is length.ir
    assert switch.count_expression is count.ir
    assert not switch.initially_suppressed
    assert [p.name for p in model.parameters] == ["length_mm"]
    pattern = sketch.to_ir().patterns[0]
    assert pattern.to_dict()["auto_suppress"] is True
    command = translate_pattern(pattern).bind_source([["seed"]], [])
    native_count = command.to_dict()["params"]["count"]
    assert isinstance(native_count, str) and native_count.startswith("if(")
    assert native_count.count("length_mm") == 2


@pytest.mark.verifies("VER-SKPAT-AUTO-INVALID", id="TEST-SKPAT-AUTO-INVALID")
@pytest.mark.parametrize("count", [0, -1, 0.5, 2.5, 501])
def test_automatic_pattern_rejects_invalid_initial_count(count):
    """Given: An invalid nominal count.
    When: Construct an opted-in row.
    Then: Reject it before execution.
    """
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, count=count, spacing=20, auto_suppress=True)


@pytest.mark.verifies("VER-SKPAT-AUTO-INVALID", id="TEST-SKPAT-AUTO-CONTEXT")
@pytest.mark.parametrize("kind", ["mixed", "selection", "unapplied", "join"])
def test_automatic_pattern_rejects_unsupported_context(kind):
    """Given: An opted-in row without exclusive cut ownership.
    When: Resolve the final model.
    Then: Reject the unsupported use before execution.
    """
    count = Parameter("count_count", 2)
    plate = Box(80, 80, 4)
    with Sketch() as sketch:
        seed = Circle2D(d=4)
        sketch.linear_pattern(seed, count=count, spacing=10, auto_suppress=True)
        if kind == "mixed":
            Circle2D(d=4).move(x=-20)
    tool = sketch.extrude(4, profiles=[(0, 0)] if kind == "selection" else None)
    root = (
        tool
        if kind == "unapplied"
        else plate + tool
        if kind == "join"
        else plate - tool
    )
    with pytest.raises(ForgeError, match="exclusive"):
        ModelIR((root.to_ir(),))
