"""Research fixed-participant ownership using the existing shared ledger."""

import pytest

from cbpf.backend.execution import BodyExecution
from cbpf.shared.diagnostics import ForgeError


@pytest.mark.parametrize(
    "result",
    [
        pytest.param((10, 20), id="unchanged"),
        pytest.param((10, 11), id="split-and-consume"),
        pytest.param((), id="empty"),
        pytest.param((20,), id="one-survivor"),
    ],
)
def test_joint_material_transfer(result):
    """Given: Two independent material results and one unrelated result.
    When: Transfer both selected operands to one joint material result.
    Then: Retire both old operands, preserve history and retain the sentinel.
    """
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10,), feature=100)
    execution.record((20,), feature=200)
    execution.record((90,), feature=900)
    assert execution.operand(0) == 10
    assert execution.operand(1) == 20
    execution.record(result, consumed=(10, 20), feature=300)
    assert execution.final((2, 3)) == (90, *result)
    assert execution.live == {90, *result}
    assert execution.operand(2) == 90
    assert tuple(execution.feature(i) for i in range(4)) == (100, 200, 900, 300)
    for index in (0, 1):
        with pytest.raises(ForgeError, match="live operand"):
            execution.operand(index)
        with pytest.raises(ForgeError, match="complete live operand"):
            execution.operands(index)
    if result:
        assert execution.operands(3) == result
    else:
        with pytest.raises(ForgeError, match="complete live operand"):
            execution.operands(3)
    if len(result) != 1:
        with pytest.raises(ForgeError, match="exactly one"):
            execution.operand(3)


@pytest.mark.parametrize(
    ("result", "consumed"),
    [
        ((90,), (10, 20)),
        ((10, 10), (10, 20)),
        ((10,), (10, 10)),
        ((10,), (10, 30)),
    ],
)
def test_invalid_joint_material_transfer_is_atomic(result, consumed):
    """Given: Two selected roots and an unrelated sentinel.
    When: Submit an inconsistent joint transfer, then a valid one.
    Then: Reject the first without changing any result or feature binding.
    """
    execution: BodyExecution[int, int] = BodyExecution()
    execution.record((10,), feature=100)
    execution.record((20,), feature=200)
    execution.record((90,), feature=900)
    with pytest.raises(ForgeError, match="Inconsistent"):
        execution.record(result, consumed=consumed, feature=300)
    assert execution.final((0, 1, 2)) == (10, 20, 90)
    assert tuple(execution.feature(i) for i in range(3)) == (100, 200, 900)
    with pytest.raises(ForgeError, match="Missing named feature"):
        execution.feature(3)
    execution.record((20, 10), consumed=(20, 10), feature=300)
    assert execution.final((2, 3)) == (90, 20, 10)
    assert execution.operands(3) == (20, 10)
    assert execution.feature(3) == 300
