"""Verify the body and feature execution ledger with opaque identities."""

import pytest

from cbpf.backend.core.execution import (
    BodyExecution,
    ResultRef,
    result_keys_overlap,
    result_producer,
)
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
    Then: Reject the old operand and final root while retaining feature history.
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


@pytest.mark.parametrize("consumed", [(), ("A",)], ids=["collision", "transfer"])
def test_failed_transfer_preserves_current_result_ownership(consumed):
    """Given: Two independent current bodies and their feature identities.
    When: A new or consuming operation attempts to take an already owned body.
    Then: Preserve both result owners and allow a valid retry at the same index.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A",), feature="First")
    execution.record(("B",), feature="Second")
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(("B",), consumed=consumed, feature="Rejected")
    assert execution.live == {"A", "B"}
    assert execution.operand(0) == "A"
    assert execution.operand(1) == "B"
    assert execution.final((0, 1)) == ("A", "B")
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(2)
    replacement = "A" if consumed else "C"
    execution.record((replacement,), consumed=consumed, feature="Accepted")
    if consumed:
        assert execution.final((2, 1)) == ("A", "B")
    else:
        assert execution.final((0, 1, 2)) == ("A", "B", "C")
    assert execution.feature(2) == "Accepted"


def test_disjoint_roles_of_one_producer():
    """Given: A stock and unrelated witness in one owner.
    When: Record both oriented output roles from one producer.
    Then: Resolve the roles or whole set without overlapping roots.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record(("Witness",))
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
        feature="Partition",
    )
    positive, negative = ResultRef(2, "positive"), ResultRef(2, "negative")
    assert execution.operand(positive) == "A"
    assert execution.operand(negative) == "B"
    assert execution.operands(2) == ("A", "B")
    assert execution.final((2, 1)) == ("A", "B", "Witness")
    assert execution.final((positive, negative, 1)) == ("A", "B", "Witness")
    assert execution.feature(2) == "Partition"
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(2)
    with pytest.raises(ForgeError, match="Overlapping"):
        execution.final((2, positive, 1))
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(0)


def test_disjoint_role_transfer_preserves_sibling():
    """Given: One partition with two independently owned roles.
    When: Transfer each role to a later ordinary operation.
    Then: Preserve the sibling until consumed and keep feature identity.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record(("Witness",))
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
        feature="Partition",
    )
    positive, negative = ResultRef(2, "positive"), ResultRef(2, "negative")
    execution.record(("A",), consumed=("A",), feature="MoveA")
    assert execution.operand(3) == "A"
    assert execution.operand(negative) == "B"
    assert execution.final((3, negative, 1)) == ("A", "B", "Witness")
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(positive)
    with pytest.raises(ForgeError, match="complete live operand"):
        execution.operands(2)
    with pytest.raises(ForgeError, match="current material"):
        execution.final((2, 3, 1))
    execution.record(("B",), consumed=("B",), feature="MoveB")
    assert execution.final((3, 4, 1)) == ("A", "B", "Witness")
    assert execution.feature(2) == "Partition"
    assert execution.feature(3) == "MoveA"
    assert execution.feature(4) == "MoveB"


def test_multibody_role_partial_loss_is_not_scalar_selection():
    """Given: One role containing two bodies and its separate sibling.
    When: Consume only one member of the first role.
    Then: Reject that partial role and preserve its sibling.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record_roles(
        (("positive", ("A", "C")), ("negative", ("B",))),
        consumed=("Stock",),
    )
    positive, negative = ResultRef(1, "positive"), ResultRef(1, "negative")
    assert execution.operands(positive) == ("A", "C")
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(positive)
    execution.record(("D",), consumed=("A",))
    assert execution.operand(negative) == "B"
    with pytest.raises(ForgeError, match="complete live operand"):
        execution.operands(positive)
    with pytest.raises(ForgeError, match="current material"):
        execution.final((positive, negative, 2))


def test_invalid_role_record_is_atomic():
    """Given: One source and a foreign-to-partition current body.
    When: Attempt invalid disjoint-role transitions.
    Then: Keep the old result and permit a valid commit at the same index.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",), feature="StockFeature")
    execution.record(("Witness",))
    for roles in (
        (("positive", ("A",)), ("negative", ("A",))),
        (("positive", ("A",)), ("positive", ("B",))),
        (("positive", ("A",)), ("negative", ("Witness",))),
        (("positive", ("A",)), ("negative", ())),
    ):
        with pytest.raises(ForgeError):
            execution.record_roles(roles, consumed=("Stock",), feature="Rejected")
        assert execution.final((0, 1)) == ("Stock", "Witness")
        with pytest.raises(ForgeError, match="Missing named feature"):
            execution.feature(2)
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
        feature="Partition",
    )
    assert execution.final((2, 1)) == ("A", "B", "Witness")
    assert execution.feature(2) == "Partition"


@pytest.mark.parametrize("reverse", [False, True])
def test_equal_role_names_from_distinct_producers(reverse):
    """Given: Two partitions in one execution owner with equal role labels.
    When: Transfer one role from each producer in either order.
    Then: Resolve each exact producer, preserve siblings and never alias roles.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("StockA",))
    execution.record_roles(
        (("positive", ("A1",)), ("negative", ("A2",))),
        consumed=("StockA",),
        feature="PartitionA",
    )
    execution.record(("StockB",))
    execution.record_roles(
        (("positive", ("B1",)), ("negative", ("B2",))),
        consumed=("StockB",),
        feature="PartitionB",
    )
    a = ResultRef(1, "positive")
    b = ResultRef(3, "positive")
    a_sibling = ResultRef(1, "negative")
    b_sibling = ResultRef(3, "negative")
    targets = [(a, "A1"), (b, "B1")]
    if reverse:
        targets.reverse()
    for key, name in targets:
        assert execution.operand(key) == name
        execution.record((name,), consumed=(name,))
        with pytest.raises(ForgeError, match="live operand"):
            execution.operand(key)
        assert execution.operand(a_sibling) == "A2"
        assert execution.operand(b_sibling) == "B2"
    assert execution.final((4, 5, a_sibling, b_sibling)) == (
        targets[0][1],
        targets[1][1],
        "A2",
        "B2",
    )
    assert execution.feature(1) == "PartitionA"
    assert execution.feature(3) == "PartitionB"


def test_reused_physical_name_does_not_restore_stale_role():
    """Given: A partition role removed and later recreated under the same name.
    When: Resolve the old role and the newly authored ordinary result.
    Then: Only the current result owns the reused handle.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
        feature="Partition",
    )
    positive, negative = ResultRef(1, "positive"), ResultRef(1, "negative")
    execution.record(None, consumed=("A",), feature="Remove")
    execution.record(("A",), feature="NewBody")
    assert execution.operand(3) == "A"
    assert execution.operand(negative) == "B"
    assert execution.final((3, negative)) == ("A", "B")
    with pytest.raises(ForgeError, match="live operand"):
        execution.operand(positive)
    with pytest.raises(ForgeError, match="complete live operand"):
        execution.operands(1)
    assert execution.feature(1) == "Partition"


def test_complete_role_set_transfer_is_atomic():
    """Given: Two disjoint multi-member roles and a separate witness.
    When: Transfer their complete aggregate to an ordinary result.
    Then: Both old roles are stale and the witness remains independently live.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record(("Witness",))
    execution.record_roles(
        (("positive", ("A", "C")), ("negative", ("B", "D"))),
        consumed=("Stock",),
        feature="Partition",
    )
    members = execution.operands(2)
    assert members == ("A", "C", "B", "D")
    execution.record(members, consumed=members, feature="Transform")
    for role in ("positive", "negative", "missing"):
        with pytest.raises(ForgeError, match="complete live operand"):
            execution.operands(ResultRef(2, role))
    with pytest.raises(ForgeError, match="complete live operand"):
        execution.operands(2)
    assert execution.final((3, 1)) == (*members, "Witness")
    assert execution.feature(2) == "Partition"
    assert execution.feature(3) == "Transform"


def test_exact_fixed_keys_share_scalar_resolution():
    """Given: Two distinct material roles from one producer and an independent body.
    When: Bind a fixed set of exact keys and consume one selected role.
    Then: Preserve the other role, reject stale or aggregate keys and keep identities.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("Stock",))
    execution.record_roles(
        (("positive", ("A",)), ("negative", ("B",))),
        consumed=("Stock",),
    )
    execution.record(("Witness",))
    positive = ResultRef(1, "positive")
    negative = ResultRef(1, "negative")
    assert result_producer(positive) == result_producer(negative) == 1
    assert result_keys_overlap(1, positive)
    assert result_keys_overlap(negative, 1)
    assert not result_keys_overlap(positive, negative)
    assert not result_keys_overlap(negative, 2)
    assert execution.fixed_operands((negative, 2, positive)) == ("B", "Witness", "A")
    for keys in ((1, 2), (positive, positive), (True, 2)):
        with pytest.raises(ForgeError):
            execution.fixed_operands(keys)
    assert execution.final((positive, negative, 2)) == ("A", "B", "Witness")
    execution.record(("A",), consumed=("A",))
    with pytest.raises(ForgeError, match="live operand"):
        execution.fixed_operands((positive, 2))
    assert execution.fixed_operands((negative, 3)) == ("B", "A")
    assert execution.final((3, negative, 2)) == ("A", "B", "Witness")


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-ORDER"
)
def test_complete_operand_preserves_order_and_requires_every_member():
    """Given: A prior set, another body and an empty result.
    When: Resolve the complete set and then consume one of its members.
    Then: Preserve the original order; reject absent, empty and stale results.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("B", "A", "C"), feature="Producer")
    execution.record(("Sentinel",))
    execution.record(())
    assert execution.operands(0) == ("B", "A", "C")
    assert execution.feature(0) == "Producer"
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(0)
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(2)
    for index in (-1, 3):
        with pytest.raises(ForgeError, match="Missing earlier"):
            execution.operands(index)
    execution.record(("Replacement",), consumed=("A",))
    before = execution.live
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.live == before
    assert execution.operands(1) == ("Sentinel",)
    assert execution.live == {"B", "C", "Replacement", "Sentinel"}


@pytest.mark.parametrize("transfer", ["retained", "recreated", "partial-recreated"])
@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-STALE"
)
def test_complete_operand_rejects_stale_result_with_live_names(transfer):
    """Given: A complete result and later ownership of one or more handles.
    When: Resolve the old result after the same display names are live again.
    Then: Reject its stale ownership without losing current results or history.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A", "B"), feature="Producer")
    execution.record(("Sentinel",))
    if transfer == "retained":
        execution.record(("B", "A", "C"), consumed=("A", "B"), feature="Repeat")
        current = 2
        expected = ("B", "A", "C")
    elif transfer == "recreated":
        execution.record((), consumed=("A", "B"))
        execution.record(("B", "A"), feature="Repeat")
        current = 3
        expected = ("B", "A")
    else:
        execution.record((), consumed=("A",))
        execution.record(("A",), feature="Repeat")
        current = 3
        expected = ("A",)

    before = execution.live
    assert execution.operands(current) == expected
    assert execution.operands(1) == ("Sentinel",)
    assert execution.feature(0) == "Producer"
    assert execution.feature(current) == "Repeat"
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.live == before


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-OWNER"
)
def test_complete_operand_is_independent_of_handle_type_and_owner():
    """Given: Two owner scopes with equal opaque integer body handles.
    When: Transfer the first owner's result and inspect the second owner.
    Then: The second owner and both historical feature bindings are independent.
    """
    left: BodyExecution[int, int] = BodyExecution()
    right: BodyExecution[int, int] = BodyExecution()
    left.record((10, 20), feature=100)
    right.record((10, 20), feature=200)
    left.record((20, 10), consumed=(10, 20), feature=101)

    assert left.operands(1) == (20, 10)
    assert right.operands(0) == (10, 20)
    assert left.feature(0) == 100
    assert right.feature(0) == 200
    assert left.feature(1) == 101
    with pytest.raises(ForgeError, match="complete live operand set"):
        left.operands(0)
    assert left.live == right.live == {10, 20}


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-EMPTY"
)
def test_empty_and_no_result_are_not_complete_operands():
    """Given: A valid empty material result and an operation with no result.
    When: Resolve either as a complete operand.
    Then: Reject both, while preserving their independent feature histories.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record((), feature="Empty")
    execution.record(None, feature="NoResult")
    assert execution.final((0,)) == ()
    for index in (0, 1):
        with pytest.raises(ForgeError, match="complete live operand set"):
            execution.operands(index)
    for index in (-1, 2):
        with pytest.raises(ForgeError, match="Missing earlier"):
            execution.operands(index)
    assert execution.feature(0) == "Empty"
    assert execution.feature(1) == "NoResult"


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-ATOMIC"
)
def test_failed_transfer_preserves_complete_set():
    """Given: A complete result and an independently owned body.
    When: An invalid transition attempts to take the unrelated body.
    Then: Keep both operands and do not commit a new feature binding.
    """
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("A", "B"), feature="First")
    execution.record(("C",), feature="Other")
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(("C",), consumed=("A", "B"), feature="Bad")
    assert execution.operands(0) == ("A", "B")
    assert execution.operands(1) == ("C",)
    assert execution.final((0, 1)) == ("A", "B", "C")
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(2)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-COPY"
)
def test_nonconsuming_copy_preserves_complete_source():
    """Given: An existing set and a separate copy with distinct handles.
    When: Resolve both complete operands.
    Then: Preserve the original and the independent copy in authored order.
    """
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10, 20), feature=1)
    execution.record((30, 40), feature=2)
    assert execution.operands(0) == (10, 20)
    assert execution.operands(1) == (30, 40)
    assert execution.final((0, 1)) == (10, 20, 30, 40)


@pytest.mark.verifies(
    "VER-SOLPAT-COMPLETE-SET-LIFETIME", id="TEST-SOLPAT-COMPLETE-SET-HISTORY"
)
def test_bound_feature_history_is_not_a_material_operand():
    """Given: A producer whose feature was bound before recording material.
    When: Transfer the complete material result.
    Then: Keep historical feature identity separate from current ownership.
    """
    execution: BodyExecution[str, int] = BodyExecution()
    execution.record_feature(0, 100)
    execution.record(("A", "B"))
    execution.record(("B", "A", "C"), consumed=("A", "B"), feature=101)
    assert execution.feature(0) == 100
    assert execution.feature(1) == 101
    with pytest.raises(ForgeError, match="complete live operand set"):
        execution.operands(0)
    assert execution.operands(1) == ("B", "A", "C")
    assert execution.final((1,)) == ("B", "A", "C")


def _ledger():
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10,), feature=100)
    execution.record((20,), feature=200)
    execution.record(())
    execution.record(None)
    execution.record((30, 31))
    execution.record((40,))
    execution.record((40,), consumed=(40,))
    return execution


@pytest.mark.parametrize(
    "indices",
    [
        (),
        (0,),
        (0, 0),
        (0, -1),
        (0, 7),
        (0, 2),
        (0, 3),
        (0, 4),
        (0, 5),
        (0, True),
    ],
)
def test_fixed_operand_rejection_preserves_live_results(indices):
    """Given: Distinct current, stale, empty and multi-member material results.
    When: Resolve an invalid fixed selection of result indices.
    Then: Reject it atomically and retain valid ordered operands and history.
    """
    execution = _ledger()
    with pytest.raises(ForgeError):
        execution.fixed_operands(indices)
    assert execution.fixed_operands((1, 0)) == (20, 10)
    assert execution.final((0, 1, 2, 4, 6)) == (10, 20, 30, 31, 40)
    assert execution.feature(0) == 100
    assert execution.feature(1) == 200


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
