"""Source-only verification of the shared native Forge session fixture."""

import json

import pytest

from forge.backend import solidcraft
from forge.forge import Forge


@pytest.fixture
def controlled_forge_session(monkeypatch, request):
    monkeypatch.setattr(solidcraft, "SolidCraftBackend", _LifecycleBackend)
    return request.getfixturevalue("forge_session")


def test_forge_session_closes_and_reopens_fresh(controlled_forge_session, tmp_path):
    """Preserve lifecycle and phase identity with no real CAD process.

    Given: The actual Forge engine and a controlled lifecycle-only adapter.
    When: Two sessions use the same workspace with separate trace names.
    Then: Each session opens/closes once, is independent, and writes its trace.
    """
    with controlled_forge_session(tmp_path, ("unused",)) as (forge, backend):
        assert isinstance(forge, Forge)
        assert backend.trace == ["open"]
    assert backend.trace == ["open", "close"]
    assert json.loads((tmp_path / "session.json").read_text()) == backend.trace

    with controlled_forge_session(tmp_path, ("unused",), "reopen-session.json") as (
        fresh,
        reopened,
    ):
        assert fresh is not forge
        assert reopened is not backend
        assert reopened.trace == ["open"]
    assert reopened.trace == ["open", "close"]
    assert json.loads((tmp_path / "reopen-session.json").read_text()) == reopened.trace
    assert json.loads((tmp_path / "session.json").read_text()) == backend.trace


def test_forge_session_preserves_trace_on_test_failure(
    controlled_forge_session, tmp_path
):
    """Close the engine and retain diagnostics when a test body fails.

    Given: A configured Forge session using a controlled adapter.
    When: The test raises a sentinel exception inside the context.
    Then: The same exception propagates, the adapter closes and trace remains.
    """
    with pytest.raises(RuntimeError, match="sentinel"):
        with controlled_forge_session(tmp_path, ("unused",)) as (_, backend):
            assert backend.trace == ["open"]
            raise RuntimeError("sentinel")
    assert backend.trace == ["open", "close"]
    assert json.loads((tmp_path / "session.json").read_text()) == backend.trace


class _LifecycleBackend:
    def __init__(self, command, workspace):
        self.trace = []

    def open(self):
        self.trace.append("open")

    def close(self):
        self.trace.append("close")
