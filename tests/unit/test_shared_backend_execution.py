import pytest

from forge import ForgeError
from forge.backend.execution import BodyExecution


def test_opaque_identity_lifecycle_and_owner_scope():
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
    execution: BodyExecution[str, str] = BodyExecution()
    execution.record(("source",))
    execution.record(("copy",))
    execution.record(("left", "right"), consumed=("copy",))
    assert execution.final((0, 2)) == ("source", "left", "right")
    with pytest.raises(ForgeError, match="exactly one"):
        execution.operand(2)


def test_reject_stale_duplicate_and_missing_results():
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
