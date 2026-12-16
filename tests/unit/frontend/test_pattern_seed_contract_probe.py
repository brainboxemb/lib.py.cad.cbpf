"""Research only: compare the existing public seed-omission prohibition."""

import pytest

from cbpf import Box, Circle2D, ForgeError, Hole, Parameter, Sketch


@pytest.mark.parametrize("domain", ["applied", "sketch"])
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
def test_original_is_refused_at_authoring(domain, count, alignment, reverse, seed):
    """Given: The original physical grid position in either applied domain.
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
        if domain == "applied":
            base = Box(120, 100, 8)
            hole = Hole(d=6).on(base.top)
            (base + hole).rectangular_pattern(hole, **kwargs)
        else:
            with Sketch() as sketch:
                circle = Circle2D(d=6)
                sketch.rectangular_pattern(circle, **kwargs)
    assert caught.value.phase == "model_definition"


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
def test_signed_sketch_original_is_refused_at_authoring(
    symbolic, alignment, reverse, seed
):
    """Given: A signed literal or expression and the initial original position.
    When: Suppress that position in an already supported sketch grid.
    Then: Reject at the same boundary as for a positive pitch.
    """
    pitch = Parameter("pitch_mm", -12) if symbolic else -12
    with pytest.raises(ForgeError, match="original seed") as caught:
        with Sketch() as sketch:
            circle = Circle2D(d=6)
            sketch.rectangular_pattern(
                circle,
                count=(4, 3),
                spacing=pitch,
                alignment=alignment,
                reversed=reverse,
                suppress=[seed],
            )
    assert caught.value.phase == "model_definition"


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
