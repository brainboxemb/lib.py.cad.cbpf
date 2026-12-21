"""Authoring an occurrence pattern preserves exact root and scalar identities."""

import pytest

from cbpf import Axis, Box, Component, ForgeError, OccurrencePattern, Parameter, Vector
from cbpf.frontend.authoring import collect_roots
from cbpf.ir import ModelIR, OccurrencePatternIR


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-INTENT", id="TEST-OCCURRENCE-PATTERN-INTENT"
)
def test_terminal_pattern_preserves_source_and_parameters():
    """Given: A completed root component and editable count and pitch.
    When: Author a linear occurrence pattern.
    Then: Preserve the original root, exact source and dimension roles.
    """
    with collect_roots() as roots:
        with Component("Part") as part:
            Box(6, 4, 4)
        count = Parameter("count_n", 3, unit="")
        pitch = Parameter("pitch_mm", 15, unit="mm")
        row = part.linear_pattern(count=count, spacing=pitch, direction=-Axis.Y)
        assert tuple(roots.values()) == (part, row)
        assert isinstance(row, OccurrencePattern)
        intent = row.to_ir()
        assert isinstance(intent, OccurrencePatternIR)
        assert intent.source is part.to_ir()
        assert intent.count is count.ir
        assert intent.spacing is pitch.ir
        assert intent.direction == (0, -1, 0)
        model = ModelIR((part.to_ir(), intent))
        assert {p.name: p.unit for p in model.parameters} == {
            "count_n": "",
            "pitch_mm": "mm",
        }
        assert model.to_dict()["objects"][1]["source"] == 0


@pytest.mark.parametrize(
    ("count", "spacing", "direction"),
    [
        (True, 15, Axis.X),
        (0, 15, Axis.X),
        (-1, 15, Axis.X),
        (1.5, 15, Axis.X),
        (501, 15, Axis.X),
        (float("inf"), 15, Axis.X),
        (3, 0, Axis.X),
        (3, True, Axis.X),
        (3, 15, Vector(0, 0, 0)),
        (3, 15, "X"),
    ],
)
def test_invalid_pattern_leaves_authoring_scope_unchanged(count, spacing, direction):
    """Given: A completed component.
    When: Author an invalid pattern.
    Then: Reject it without consuming or adding roots.
    """
    with collect_roots() as roots:
        with Component("Part") as part:
            Box(6, 4, 4)
        before = tuple(roots.values())
        with pytest.raises(ForgeError):
            part.linear_pattern(count=count, spacing=spacing, direction=direction)
        assert tuple(roots.values()) == before
        row = part.linear_pattern(count=1, spacing=15)
        assert tuple(roots.values()) == (part, row)


def test_pattern_rejects_repeated_and_escaped_component_sources():
    """Given: A completed root and a component in a different owner.
    When: Repeat the same root twice or select the escaped source.
    Then: Reject without altering current roots.
    """
    with collect_roots():
        with Component("Foreign") as foreign:
            Box(6, 4, 4)
    with collect_roots() as roots:
        with Component("Part") as part:
            Box(6, 4, 4)
        row = part.linear_pattern(count=3, spacing=15)
        with pytest.raises(ForgeError, match="terminal occurrence pattern"):
            part.linear_pattern(count=2, spacing=10)
        with pytest.raises(ForgeError, match="design root"):
            foreign.linear_pattern(count=2, spacing=10)
        assert tuple(roots.values()) == (part, row)


@pytest.mark.parametrize("operation", ["move", "copy"])
def test_source_actions_after_pattern_are_atomic(operation):
    """Given: A completed root with a terminal occurrence pattern.
    When: Try to move or copy its original source afterward.
    Then: Reject immediately and retain the same authored roots.
    """
    with collect_roots() as roots:
        with Component("Part") as part:
            Box(6, 4, 4)
        row = part.linear_pattern(count=3, spacing=15)
        with pytest.raises(ForgeError, match="before its terminal pattern"):
            if operation == "move":
                part.move(x=5)
            else:
                part.copy()
        assert tuple(roots.values()) == (part, row)


@pytest.mark.parametrize("symbolic", [False, True])
def test_negative_pitch_retains_occurrence_identity(symbolic):
    """Given: A root component and a negative literal or named pitch.
    When: Author the existing linear pattern.
    Then: Keep its exact source, authored direction and signed quantity.
    """
    with collect_roots() as roots:
        with Component("Part") as part:
            Box(6, 4, 4)
        pitch = Parameter("pitch_mm", -15, unit="mm") if symbolic else -15
        row = part.linear_pattern(count=3, spacing=pitch)
        assert tuple(roots.values()) == (part, row)
        intent = row.to_ir()
        assert intent.source is part.to_ir()
        assert intent.direction == (1, 0, 0)
        if symbolic:
            assert intent.spacing is pitch.ir
        else:
            assert intent.spacing == -15
