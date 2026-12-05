"""Neutral execution ledger commits body and feature identities atomically."""

import pytest

from forge.backend.core.execution import BodyExecution
from forge.shared.diagnostics import ForgeError


def test_rejected_body_transition_leaves_no_feature_binding():
    """Given: A live source and an operation returning a colliding body.
    When: Attempt one body/feature commit and then a valid one at its index.
    Then: The rejected feature never occupies the operation's identity.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Source",))
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(("Source",), feature="Rejected")
    assert execution.live == {"Source"}
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(1)
    execution.record(("New",), feature="Accepted")
    assert execution.feature(1) == "Accepted"
    assert execution.final((0, 1)) == ("Source", "New")


def test_conflicting_feature_commit_leaves_body_ledger_unchanged():
    """Given: A legacy staged feature on the next operation index.
    When: Attempt a combined transition with a second feature identity.
    Then: Reject before body mutation and preserve the original staged binding.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Source",))
    execution.record_feature(1, "Staged")
    with pytest.raises(ForgeError, match="Invalid named feature"):
        execution.record(("New",), consumed=("Source",), feature="Other")
    assert execution.live == {"Source"}
    assert execution.operand(0) == "Source"
    execution.record(("New",), consumed=("Source",))
    assert execution.feature(1) == "Staged"
    assert execution.final((1,)) == ("New",)
