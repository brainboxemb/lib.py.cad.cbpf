"""Pattern source ownership, typed scalar roles and lowering."""

from dataclasses import dataclass

import pytest

from cbpf import (
    Axis,
    Box,
    Circle2D,
    Faces,
    ForgeError,
    Parameter,
    Plane,
    Rectangle2D,
    Sketch,
    Vector,
    cadmath,
)
from cbpf.backend.solidcraft.translators.sketch import SketchTranslator
from cbpf.backend.solidcraft.translators.sketch_pattern import translate_pattern
from cbpf.ir.model import ModelIR
from cbpf.ir.primitives2d.circle import Circle2DIR
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_pattern import PatternSourceIR, SketchMirrorIR, SketchOperationIR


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


def test_sketch_operation_contract_accepts_an_independent_neutral_subtype():
    """Given: A new neutral sketch operation and a later mirror.
    When: Inspect the owner and attempt backend translation.
    Then: Preserve exact sources while refusing an unsupported backend command.
    """

    @dataclass(frozen=True)
    class IndependentOperation(SketchOperationIR):
        source: PatternSourceIR

        def to_dict(self):
            return {"type": "independent", "source": self.source.to_dict()}

    seed = Circle2DIR(10)
    first = IndependentOperation(PatternSourceIR(0))
    second = SketchMirrorIR(PatternSourceIR(0, True), "X")
    sketch = SketchIR("Owner", Plane.XY, (seed,), (first, second))
    assert sketch.operations[0] is first and sketch.operations[1] is second
    assert sketch.operation_source(first) is seed
    assert sketch.operation_source(second) is first
    with pytest.raises(ForgeError, match="exact operation"):
        sketch.operation_source(IndependentOperation(PatternSourceIR(0)))
    with pytest.raises(ForgeError, match="No SolidCraft translation"):
        translate_pattern(first)


@pytest.mark.parametrize("source", [PatternSourceIR(1), PatternSourceIR(0, True)])
def test_sketch_operation_source_requires_an_earlier_local_participant(source):
    """Given: An invalid entity address or a forward operation address.
    When: Construct the immutable owner.
    Then: Refuse the unresolved source before backend translation.
    """
    operation = SketchMirrorIR(source, "X")
    with pytest.raises(ForgeError, match="source must precede operation"):
        SketchIR("Owner", Plane.XY, (Circle2DIR(10),), (operation,))


def test_sketch_operation_owns_existing_suppression_source_restrictions():
    """Given: A rectangle seed or a circle grid with omitted positions.
    When: Suppress a position or reuse the omitted grid as a source.
    Then: Preserve the existing operation-specific refusals.
    """
    with pytest.raises(ForgeError, match="requires one circle seed"):
        with Sketch() as sketch:
            seed = Rectangle2D(4, 6)
            sketch.rectangular_pattern(
                seed, count=(2, 1), spacing=20, suppress=[(1, 0)]
            )
    with pytest.raises(ForgeError, match="Copying a suppressed grid"):
        with Sketch() as sketch:
            seed = Circle2D(r=2)
            grid = sketch.rectangular_pattern(
                seed, count=(2, 1), spacing=20, suppress=[(1, 0)]
            )
            sketch.mirror(grid, Axis.X)
