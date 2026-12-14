"""Verify the body and feature execution ledger with opaque identities."""

import pytest

from cbpf.backend.execution import BodyExecution
from cbpf.shared.diagnostics import ForgeError


def test_opaque_identity_lifecycle_and_owner_scope():
    """Given: Two opaque body identities and one feature identity.
    When: Record and consume the bodies, then use an independent ledger.
    Then: Only the surviving body and correct feature remain; owners stay separate.
    """
    execution: BodyExecution[tuple[str, int], int] = BodyExecution()
    first = ("body", 1)
    second = ("body", 2)
    execution.record((first,))
    assert execution.operand(0) == first
    execution.record((second,))
    execution.record_feature(2, 73)
    execution.record((first,), consumed=(first, second))
    assert execution.feature(2) == 73
    assert execution.final((2,)) == (first,)
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(1)
    other: BodyExecution[tuple[str, int], int] = BodyExecution()
    other.record((first,))
    assert other.final((0,)) == (first,)


def test_copy_retains_source_and_split_requires_single_operand():
    """Given: One original body, a copy and two results of splitting the copy.
    When: Record the split and resolve the surviving roots.
    Then: Original and split parts survive, but the split has no single operand.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("source",))
    execution.record(("copy",))
    execution.record(("left", "right"), consumed=("copy",))
    assert execution.final((0, 2)) == ("source", "left", "right")
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(2)


def test_reject_stale_duplicate_and_missing_results():
    """Given: One live body and three inconsistent transitions.
    When: Attempt each transition and request missing final or feature identities.
    Then: All invalid requests raise ForgeError without changing the live body.
    """
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record(("source",))
    for result, consumed in [
        (("source",), ()),
        (("duplicate", "duplicate"), ()),
        (("new",), ("missing",)),
    ]:
        with pytest.raises(ForgeError, match="Inconsistent"):
            execution.record(result, consumed=consumed)
    assert execution.live == {"source"}
    with pytest.raises(ForgeError, match="surviving"):
        execution.final(())
    with pytest.raises(ForgeError, match="Missing"):
        execution.feature(0)


@pytest.mark.parametrize("recreated", [False, True])
def test_stale_scalar_result_does_not_resolve(recreated):
    """Given: A result whose observed name is transferred or reused.
    When: Resolve the old operation after a later operation owns the name.
    Then: Reject the old operand while retaining its feature history.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",), feature="Original")
    if recreated:
        execution.record((), consumed=("A",))
        execution.record(("A",), feature="Replacement")
    else:
        execution.record(("A",), consumed=("A",), feature="Replacement")
    current = 2 if recreated else 1
    assert execution.operand(current) == "A"
    assert execution.feature(0) == "Original"
    assert execution.feature(current) == "Replacement"
    assert execution.final((current,)) == ("A",)
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(0)


@pytest.mark.parametrize("recreated", [False, True])
def test_stale_result_cannot_be_a_final_root(recreated):
    """Given: A later operation owns the only live body handle.
    When: Request the old result instead as the sole final root.
    Then: Reject it even though the document inventory has the same name.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",))
    if recreated:
        execution.record((), consumed=("A",))
        execution.record(("A",))
    else:
        execution.record(("A",), consumed=("A",))
    current = 2 if recreated else 1
    assert execution.final((current,)) == ("A",)
    with pytest.raises(ForgeError):
        execution.final((0,))


def test_duplicate_empty_root_is_not_two_authored_results():
    """Given: One recorded empty result after complete consumption.
    When: Request the same result twice as final roots.
    Then: Reject the duplicate despite its empty physical inventory.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",))
    execution.record((), consumed=("A",), feature="Cut")
    assert execution.final((1,)) == ()
    assert execution.feature(1) == "Cut"
    with pytest.raises(ForgeError):
        execution.final((1, 1))


def test_independent_copy_preserves_both_current_roots():
    """Given: A body and an independent nonconsuming copy.
    When: Resolve both root results and the original feature.
    Then: Both bodies remain current and their history is independent.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",), feature="Original")
    execution.record(("B",), feature="Copy")
    assert execution.operand(0) == "A"
    assert execution.operand(1) == "B"
    assert execution.feature(0) == "Original"
    assert execution.final((0, 1)) == ("A", "B")


def test_complete_result_transfer_and_partial_loss():
    """Given: A multi-body result and an independent root.
    When: Transfer the full set and then consume one member.
    Then: Reject old and partial roots without invalidating feature history.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A", "B"), feature="Producer")
    execution.record(("Other",))
    execution.record(("B", "A", "C"), consumed=("A", "B"), feature="Repeat")
    assert execution.final((2, 1)) == ("B", "A", "C", "Other")
    with pytest.raises(ForgeError, match="current material"):
        execution.final((0, 1, 2))
    execution.record(("D",), consumed=("B",))
    assert execution.live == {"A", "C", "D", "Other"}
    with pytest.raises(ForgeError, match="current material"):
        execution.final((2, 3, 1))
    assert execution.feature(0) == "Producer"
    assert execution.feature(2) == "Repeat"


def test_empty_material_and_no_material_result_are_distinct():
    """Given: A fully consumed material result and an internal removal.
    When: Resolve the final roots after both operations.
    Then: Only the explicitly empty material result is a valid final root.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",))
    execution.record(("B",))
    execution.record((), consumed=("A",), feature="Cut")
    execution.record(None, consumed=("B",), feature="Remove")
    assert execution.final((2,)) == ()
    assert execution.feature(3) == "Remove"
    with pytest.raises(ForgeError, match="current material"):
        execution.final((3,))
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(2)
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(3)


def test_failed_transfer_preserves_current_result_ownership():
    """Given: Two independent current bodies and their feature identities.
    When: An invalid transition attempts to take an unrelated body.
    Then: Preserve both result owners and leave the new index uncommitted.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",), feature="First")
    execution.record(("B",), feature="Second")
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(("B",), consumed=("A",), feature="Rejected")
    assert execution.operand(0) == "A"
    assert execution.operand(1) == "B"
    assert execution.final((0, 1)) == ("A", "B")
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(2)
    execution.record(("A",), consumed=("A",), feature="Accepted")
    assert execution.final((2, 1)) == ("A", "B")
    assert execution.feature(2) == "Accepted"
