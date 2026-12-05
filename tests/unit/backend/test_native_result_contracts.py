"""Pure native body response rules with independently supplied evidence."""

import pytest

from forge.backend.solidcraft.results import result_bodies
from forge.shared.diagnostics import ForgeError


@pytest.mark.parametrize(
    ("target", "tool", "live", "move", "dependent", "response", "expected"),
    [
        (
            None,
            None,
            {"Existing"},
            False,
            None,
            {
                "created_bodies": ["New"],
                "changed_bodies": [],
                "removed_bodies": [],
                "bodies": ["Existing", "New", "OtherOwner"],
            },
            ("New",),
        ),
        (
            "Target",
            "Tool",
            {"Target", "Tool"},
            False,
            None,
            {
                "created_bodies": [],
                "changed_bodies": ["Target"],
                "removed_bodies": ["Tool"],
                "bodies": ["Target", "OtherOwner"],
            },
            ("Target",),
        ),
        (
            "Source",
            None,
            {"Source", "Mirror"},
            False,
            "Mirror",
            {
                "created_bodies": [],
                "changed_bodies": ["Mirror"],
                "removed_bodies": ["Source"],
                "bodies": ["Mirror", "OtherOwner"],
            },
            (),
        ),
        (
            "Target",
            None,
            {"Target"},
            True,
            None,
            {
                "created_bodies": [],
                "changed_bodies": ["Target"],
                "removed_bodies": [],
                "bodies": ["Target", "OtherOwner"],
            },
            ("Target",),
        ),
    ],
)
def test_result_bodies_accept_exact_effects(
    target, tool, live, move, dependent, response, expected
):
    """Given: A native new, combine, mirror removal or move response.
    When: Validate it against the earlier owner-local handles.
    Then: Retain the expected result without treating other owners as live.
    """
    assert (
        result_bodies(response, target, tool, live, move, dependent=dependent)
        == expected
    )


@pytest.mark.parametrize(
    ("patch", "message"),
    [
        ({"created_bodies": None}, "Missing body identity lists"),
        ({"bodies": ["Target", "Target"]}, "Missing body identity lists"),
        ({"changed_bodies": ["Alien"]}, "update its target"),
        ({"removed_bodies": []}, "consume only its tool"),
        ({"removed_bodies": ["Tool", "Alien"]}, "consume only its tool"),
        ({"created_bodies": ["Target"]}, "Inconsistent observed"),
        ({"bodies": ["Target", "Tool"]}, "Inconsistent observed"),
        ({"bodies": []}, "Inconsistent observed"),
    ],
)
def test_result_bodies_reject_invalid_combine_effect(patch, message):
    """Given: A corrupted native response to a combine.
    When: Validate the complete effect against the live target and tool.
    Then: Reject with the same stable execution diagnostic.
    """
    response = {
        "created_bodies": [],
        "changed_bodies": ["Target"],
        "removed_bodies": ["Tool"],
        "bodies": ["Target"],
        **patch,
    }
    with pytest.raises(ForgeError, match=message) as caught:
        result_bodies(response, "Target", "Tool", {"Target", "Tool"}, False)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert caught.value.phase == "backend_execution"


def test_dependent_mirror_removal_cannot_change_an_unrelated_body():
    """Given: A known mirrored survivor and a response changing a third body.
    When: Validate removal of the mirrored source.
    Then: Reject the unrelated native effect.
    """
    response = {
        "created_bodies": [],
        "changed_bodies": ["Alien"],
        "removed_bodies": ["Source"],
        "bodies": ["Mirror", "Alien"],
    }
    with pytest.raises(ForgeError, match="update its target"):
        result_bodies(
            response,
            "Source",
            None,
            {"Source", "Mirror", "Alien"},
            False,
            dependent="Mirror",
        )
