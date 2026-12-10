"""Direct validation of sketch pattern authoring and count expressions."""

import pytest

from cbpf import Axis, Box, Circle2D, ForgeError, Parameter, Sketch, Vector
from cbpf.ir.model import ModelIR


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
