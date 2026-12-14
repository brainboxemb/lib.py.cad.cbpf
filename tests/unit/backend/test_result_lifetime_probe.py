"""Research the difference between live handles and current result ownership."""

import pytest

from cbpf.backend.execution import BodyExecution
from cbpf.shared.diagnostics import ForgeError


def test_result_lifetime_review_matrix():
    """Given: Independent result lifetime and copy-control scenarios.
    When: Evaluate all the oracles despite the fail-fast test runner.
    Then: Report every failed contract without weakening individual assertions.
    """
    failures = []
    for label, probe, args in (
        (
            "retained handle / operand",
            test_stale_scalar_result_does_not_resolve,
            (False,),
        ),
        (
            "recreated handle / operand",
            test_stale_scalar_result_does_not_resolve,
            (True,),
        ),
        (
            "retained handle / final root",
            test_stale_result_cannot_be_a_final_root,
            (False,),
        ),
        (
            "recreated handle / final root",
            test_stale_result_cannot_be_a_final_root,
            (True,),
        ),
        (
            "duplicate empty root",
            test_duplicate_empty_root_is_not_two_authored_results,
            (),
        ),
        (
            "independent copy control",
            test_independent_copy_preserves_both_current_roots,
            (),
        ),
    ):
        try:
            probe(*args)
        except (AssertionError, pytest.fail.Exception) as error:
            failures.append(f"{label}: {error}")
    if failures:
        pytest.fail("\n".join(failures))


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
