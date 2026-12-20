"""Direct validation of sketch pattern authoring and count expressions."""

import pytest

from cbpf import Axis, Box, Circle2D, ForgeError, Hole, Parameter, Sketch, Vector
from cbpf.ir.model import ModelIR
from cbpf.ir.operations.profile import Move2DIR
from cbpf.ir.primitives2d.circle import Circle2DIR


@pytest.mark.parametrize("count", [0, -1, 2.5, True, 501])
@pytest.mark.verifies("VER-SKPAT-INVALID-COUNT", id="TEST-SKPAT-INVALID-COUNT")
def test_invalid_count(count):
    """Given: A circle seed and five invalid original-inclusive counts.
    When: Author a linear sketch pattern.
    Then: Reject every invalid count with ForgeError.
    """
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.linear_pattern(seed, count=count, spacing=20)


@pytest.mark.verifies("VER-SKPAT-INVALID-OWNER", id="TEST-SKPAT-INVALID-OWNER")
def test_wrong_owner_and_closed_scope():
    """Given: A seed owned by a different, completed sketch.
    When: Use it in another sketch and attempt a pattern on the closed sketch.
    Then: Both authoring operations raise ForgeError.
    """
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
    """Given: A length parameter used as a pattern count.
    When: Construct the final model representation.
    Then: Reject the incompatible dimension with the expected diagnostic.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.linear_pattern(seed, count=Parameter("length_mm", 3), spacing=20)
    with pytest.raises(ForgeError, match="requires"):
        ModelIR((sketch.to_ir(),))


@pytest.mark.verifies(
    "VER-SKPAT-INVALID-COUNT-RATIO", id="TEST-SKPAT-INVALID-COUNT-RATIO"
)
def test_incompatible_ratio_rejected():
    """Given: A count formed from a length divided by an angle.
    When: Resolve the authored sketch pattern in a model.
    Then: Reject the incompatible ratio with ForgeError.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.linear_pattern(
            seed,
            count=Parameter("length_mm", 60) / Parameter("angle_deg", 20),
            spacing=20,
        )
    with pytest.raises(ForgeError):
        ModelIR((sketch.to_ir(),))


@pytest.mark.parametrize("indices", [[(1, 1)], [(0, 0), (0, 0)], [(3, 0)], [(-1, 0)]])
@pytest.mark.verifies(
    "VER-SKPAT-INVALID-SUPPRESSION", id="TEST-SKPAT-INVALID-SUPPRESSION"
)
def test_invalid_suppression(indices):
    """Given: A centered three-by-three grid and invalid suppression indices.
    When: Request suppression of the seed, duplicates or out-of-range positions.
    Then: Reject each request with ForgeError.
    """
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


@pytest.mark.parametrize("direction", [Axis.Z, Vector(1, 0, 1), Vector(0, 0, 0)])
@pytest.mark.verifies("VER-SKPAT-INVALID-DIRECTION", id="TEST-SKPAT-INVALID-DIRECTION")
def test_invalid_linear_direction(direction):
    """Given: A circle seed and a zero or out-of-plane direction.
    When: Author a linear pattern in the sketch plane.
    Then: Reject all three invalid directions.
    """
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.linear_pattern(seed, count=5, spacing=40, direction=direction)


@pytest.mark.verifies("VER-SKPAT-GRID-COUNT-PAIR", id="TEST-SKPAT-GRID-COUNT-PAIR")
def test_rectangular_requires_two_counts():
    """Given: A rectangular pattern with only a scalar count.
    When: Author the pattern with one seed.
    Then: Reject the count with the expected diagnostic.
    """
    with pytest.raises(ForgeError, match="count"):
        with Sketch() as sketch:
            seed = Circle2D(d=8)
            sketch.rectangular_pattern(seed, count=5, spacing=40)


@pytest.mark.parametrize("old", ["left", "right", "invalid"])
@pytest.mark.verifies("VER-SKPAT-INVALID-ALIGNMENT", id="TEST-SKPAT-INVALID-ALIGNMENT")
def test_old_public_alignment_is_rejected(old):
    """Given: A circle seed and two obsolete or one invalid alignment value.
    When: Author a linear pattern.
    Then: Reject each unsupported alignment.
    """
    with pytest.raises(ForgeError):
        with Sketch() as sketch:
            seed = Circle2D(d=4)
            sketch.linear_pattern(seed, count=4, spacing=10, alignment=old)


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


@pytest.mark.parametrize(
    "count, alignment, reverse, seed",
    [
        ((4, 3), "start", False, (0, 0)),
        ((4, 3), "start", True, (3, 2)),
        ((4, 3), "end", False, (3, 2)),
        ((4, 3), "end", True, (0, 0)),
        ((4, 3), "center", False, (1, 1)),
        ((4, 3), "center", True, (2, 1)),
        ((4, 3), ("center", "end"), (True, False), (2, 2)),
        ((3, 3), "center", False, (1, 1)),
    ],
)
def test_original_is_refused_at_authoring(count, alignment, reverse, seed):
    """Given: The original physical grid position of a sketch pattern.
    When: Author suppression of that original position.
    Then: Reject during model definition, before adding a pattern.
    """
    kwargs = {
        "count": count,
        "spacing": 12,
        "alignment": alignment,
        "reversed": reverse,
        "suppress": [seed],
    }
    with pytest.raises(ForgeError, match="original seed") as caught:
        with Sketch() as sketch:
            circle = Circle2D(d=6)
            sketch.rectangular_pattern(circle, **kwargs)
    assert caught.value.code == "INVALID_SKETCH_PATTERN"
    assert caught.value.phase == "model_definition"


@pytest.mark.parametrize("domain", ["applied", "sketch"])
@pytest.mark.parametrize("symbolic", [False, True])
@pytest.mark.parametrize(
    "alignment, reverse, seed",
    [
        ("start", False, (3, 2)),
        ("end", False, (0, 0)),
        ("center", False, (2, 1)),
        ("center", True, (1, 1)),
    ],
)
def test_signed_original_is_refused_at_authoring(
    domain, symbolic, alignment, reverse, seed
):
    """Given: A signed literal or expression and the initial original position.
    When: Suppress that position in an existing applied or sketch grid.
    Then: Reject both domains at the same boundary as for positive pitch.
    """
    pitch = Parameter("pitch_mm", -12) if symbolic else -12
    kwargs = {
        "count": (4, 3),
        "spacing": pitch,
        "alignment": alignment,
        "reversed": reverse,
        "suppress": [seed],
    }
    with pytest.raises(ForgeError, match="original seed") as caught:
        if domain == "applied":
            base = Box(120, 100, 8)
            hole = Hole(d=6).on(base.top)
            (base + hole).rectangular_pattern(hole, **kwargs)
        else:
            with Sketch() as sketch:
                circle = Circle2D(d=6)
                sketch.rectangular_pattern(circle, **kwargs)
    assert caught.value.phase == "model_definition"
    assert caught.value.code == (
        "INVALID_SHAPE_PATTERN" if domain == "applied" else "INVALID_SKETCH_PATTERN"
    )


@pytest.mark.parametrize("domain", ["applied", "sketch"])
def test_generated_position_remains_authorable(domain):
    """Given: A centered even grid whose original is at (1, 1).
    When: Suppress a different initial position, (2, 1).
    Then: Preserve the existing valid omission.
    """
    if domain == "applied":
        base = Box(120, 100, 8)
        hole = Hole(d=6).on(base.top)
        pattern = (base + hole).rectangular_pattern(
            hole, count=(4, 3), spacing=12, alignment="center", suppress=[(2, 1)]
        )
        assert pattern.to_ir().geometry.suppress == ((2, 1),)
    else:
        with Sketch() as sketch:
            circle = Circle2D(d=6)
            sketch.rectangular_pattern(
                circle, count=(4, 3), spacing=12, alignment="center", suppress=[(2, 1)]
            )
        assert sketch.to_ir().patterns[0].suppress == ((2, 1),)


def test_pattern_retains_local_address_after_source_move():
    """Given: A circle and an associative grid with one omitted position.
    When: Move the circle after authoring the grid.
    Then: The grid resolves the current expression and its evaluated circle.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8)
        sketch.rectangular_pattern(seed, count=(3, 3), spacing=20, suppress=[(1, 1)])
        seed.move(x=5)
        seed.move(y=3)
    intent = sketch.to_ir()
    (pattern,) = intent.operations
    moved = intent.entity_source(0)
    assert isinstance(moved, Move2DIR)
    assert isinstance(moved.source, Move2DIR)
    assert intent.operation_source(pattern) is moved
    assert pattern.source.index == 0
    assert pattern.source.kind == "entity"
    assert intent.entity_geometry(0) == Circle2DIR(8, (5, 3))


def test_chained_pattern_keeps_operation_indices_after_entity_moves():
    """Given: A circle and an associative circular pattern followed by a mirror.
    When: Move the seed again and append another independent entity.
    Then: Preserve the entity address, pattern address and exact history.
    """
    with Sketch() as sketch:
        seed = Circle2D(d=8).move(x=30)
        row = sketch.circular_pattern(seed, count=3, angle=180)
        sketch.mirror(row, Axis.X)
        seed.move(y=5)
        Circle2D(d=4).move(x=-20)
    intent = sketch.to_ir()
    pattern, mirror = intent.operations
    moved = intent.entity_source(0)
    assert isinstance(moved, Move2DIR)
    assert isinstance(moved.source, Move2DIR)
    assert moved.source.offset == (30, 0)
    assert moved.offset == (0, 5)
    assert moved.operations[0] is moved.source
    assert moved.operations[1] is moved
    assert seed.to_ir() is moved
    assert intent.entity_source(1) is not moved
    assert intent.operation_source(pattern) is moved
    assert intent.operation_source(mirror) is pattern
    assert pattern.source.to_dict() == {"kind": "entity", "index": 0}
    assert mirror.source.to_dict() == {"kind": "operation", "index": 0}
    assert intent.entity_geometry(0) == Circle2DIR(8, (30, 5))
