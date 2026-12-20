"""Engine lifecycle against an explicit mock of its backend contract."""

from unittest.mock import Mock, call

import pytest

from cbpf.backend import Backend, ExecutionResult
from cbpf.forge import Forge
from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.shared.diagnostics import ForgeError


def test_lifecycle_and_reopen():
    """Keep engine session ownership separate from native adapter behavior.

    Given: A neutral model and controlled Backend returning one known result.
    When: Forge executes before configuration/opening and across two sessions.
    Then: Invalid transitions fail, the adapter opens/closes once per session
          and the same neutral model/result crosses the boundary unchanged.
    """
    model = ModelIR((Shape3DIR(BoxIR(60, 40, 10)),))
    backend = Mock(spec=Backend)
    expected = ExecutionResult("test-execution", "fixture", ("FixtureBody",), True)
    backend.execute.return_value = expected
    forge = Forge()

    with pytest.raises(ForgeError) as caught:
        forge.execute(model)
    assert caught.value.code == "BACKEND_NOT_CONFIGURED"
    forge.configure_backend(backend)
    with pytest.raises(ForgeError) as caught:
        forge.execute(model)
    assert caught.value.code == "BACKEND_NOT_OPEN"
    backend.open.assert_not_called()
    backend.execute.assert_not_called()

    for _ in range(2):
        with forge:
            forge.open()
            with pytest.raises(ForgeError) as caught:
                forge.configure_backend(backend)
            assert caught.value.code == "BACKEND_ALREADY_OPEN"
            assert forge.execute(model) is expected
        forge.close()

    assert backend.open.call_count == backend.close.call_count == 2
    assert backend.execute.call_args_list == [call(model), call(model)]


def test_original_error_survives_cleanup_failure():
    """Keep a primary execution error when cleanup also fails.

    Given: A backend that raises during execute and again during close.
    When: The engine's context manager releases the failed session.
    Then: The execution error is propagated with cleanup retained as a note.
    """
    model = ModelIR((Shape3DIR(BoxIR(60, 40, 10)),))
    backend = Mock(spec=Backend)
    failure = ForgeError("BACKEND_COMMAND_FAILED", "command", "backend_execution")
    backend.execute.side_effect = failure
    backend.close.side_effect = RuntimeError("cleanup failed")
    forge = Forge()
    forge.configure_backend(backend)

    with pytest.raises(ForgeError) as caught, forge:
        forge.execute(model)

    assert caught.value is failure
    assert caught.value.code == "BACKEND_COMMAND_FAILED"
    assert any("cleanup failed" in note for note in caught.value.__notes__)
    backend.close.assert_called_once()
