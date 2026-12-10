"""Forge session logging, diagnostics and recorded connector evidence."""

import json
import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import pytest

from cbpf import Box, ForgeError
from cbpf.backend.solidcraft import SolidCraftBackend, StubConnector
from cbpf.forge import Forge
from cbpf.ir import ModelIR

STEP = Path(__file__).resolve().parents[3]


def test_opt_in_and_collision(tmp_path, monkeypatch):
    """Given: Two Forge sessions configured at the same fixed clock time.
    When: Configure logging concurrently and load a model in one session.
    Then: Directories are unique, logs are isolated and root handlers are unchanged.
    """
    class FixedClock:
        @staticmethod
        def now():
            return datetime(2026, 12, 1, 10, 0, 0)

    monkeypatch.setattr("cbpf.run_log.datetime", FixedClock)
    root_handlers = logging.getLogger().handlers[:]
    a, b = Forge(), Forge()
    assert a.session_directory is None
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(lambda forge: forge.configure_logging(tmp_path), (a, b)))
    assert {a.session_directory.name, b.session_directory.name} == {
        "20261201-100000",
        "20261201-100000-01",
    }
    assert a.session_directory.is_dir() and b.session_directory.is_dir()
    a.load_file_model(STEP / "examples/model.py")
    a.close()
    b.close()
    assert "Load model" in (a.session_directory / "forge.log").read_text()
    assert "Load model" not in (b.session_directory / "forge.log").read_text()
    assert logging.getLogger().handlers == root_handlers


def test_load_failure_keeps_diagnostic(tmp_path):
    """Given: A session at warning level and an unsupported Shell model.
    When: Attempt to load the model.
    Then: The error is recorded in diagnostics and the log excludes informational messages.
    """
    forge = Forge()
    forge.configure_logging(tmp_path, level="WARNING")
    with pytest.raises(ForgeError) as caught:
        forge.load_file_model(STEP / "examples/unsupported_shell/model.py")
    directory = forge.session_directory
    records = json.loads((directory / "diagnostics.json").read_text())
    assert records == [{**caught.value.to_dict(), "severity": "ERROR"}]
    log = (directory / "forge.log").read_text()
    assert "ERROR" in log and "API_SYMBOL_UNAVAILABLE" in log
    assert "INFO" not in log
    forge.close()


@pytest.mark.parametrize("reject", [False, True])
def test_native_protocol_evidence_from_scripted_connector(tmp_path, reject):
    """Given: Recorded SolidCraft replies that either succeed or reject the command.
    When: Execute a box through the scripted connector and close the session.
    Then: Trace, backend metadata and diagnostics match the observed response.
    """
    exchanges = json.loads((STEP / "examples/connector-fixture.json").read_text())
    if reject:
        exchanges[-1]["response"]["result"] = {
            "isError": True,
            "content": [{"type": "text", "text": "Native rejection"}],
        }
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_logging(tmp_path)
    forge.configure_backend(backend)
    model = ModelIR((Box(60, 40, 10).to_ir(),))
    with forge:
        if reject:
            with pytest.raises(ForgeError, match="Native rejection") as caught:
                forge.execute(model)
            assert caught.value.details["operation"] == "solid.box"
        else:
            assert forge.execute(model).simulated
    directory = forge.session_directory
    native = directory / "solidcraft"
    assert json.loads((native / "session.json").read_text()) == list(backend.trace)
    assert (native / "stderr.log").is_file()
    assert json.loads((native / "backend.json").read_text())["simulated"]
    records = json.loads((directory / "diagnostics.json").read_text())
    assert len(records) == int(reject)
    log = (directory / "forge.log").read_text()
    assert "solid.box" in log
    assert ("Native rejection" in log) == reject


def test_repeated_sessions_and_invalid_level(tmp_path):
    """Given: An unconfigured Forge session and an invalid log level.
    When: Reject the level, then open and close two valid sessions.
    Then: No invalid directory is created and each valid session closes once.
    """
    forge = Forge()
    with pytest.raises(ForgeError, match="bad"):
        forge.configure_logging(tmp_path, level="bad")
    assert not list(tmp_path.iterdir())
    forge.configure_logging(tmp_path)
    first = forge.session_directory
    forge.close()
    with forge:
        assert forge.session_directory != first
        forge.load_file_model(STEP / "examples/model.py")
    assert (first / "forge.log").read_text().count("Session closed") == 1
    log = (forge.session_directory / "forge.log").read_text()
    assert log.count("Session closed") == 1


def test_malformed_response_and_cleanup_preserve_primary_error(tmp_path):
    """Given: A malformed recorded response and an unused fixture reply.
    When: Execute a box and close the failing session.
    Then: The primary invalid-response diagnostic and malformed trace are retained.
    """
    exchanges = json.loads((STEP / "examples/connector-fixture.json").read_text())
    exchanges[-1]["response"] = "not JSON"
    exchanges.append(exchanges[-2])
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_logging(tmp_path)
    forge.configure_backend(backend)
    model = ModelIR((Box(60, 40, 10).to_ir(),))
    with pytest.raises(ForgeError) as caught, forge:
        forge.execute(model)
    assert caught.value.code == "BACKEND_INVALID_RESPONSE"
    assert any("Unused fixture" in note for note in caught.value.__notes__)
    directory = forge.session_directory
    records = json.loads((directory / "diagnostics.json").read_text())
    assert records[0]["code"] == "BACKEND_INVALID_RESPONSE"
    assert records[0]["details"]["operation"] == "solid.box"
    trace = json.loads((directory / "solidcraft/session.json").read_text())
    assert {"malformed_response": "not JSON"} in trace


def test_failed_native_session_cannot_continue(tmp_path):
    """Given: A recorded SolidCraft command rejection.
    When: Execute the box twice in the same session.
    Then: The second call reports a failed session without adding a trace entry.
    """
    exchanges = json.loads((STEP / "examples/connector-fixture.json").read_text())
    exchanges[-1]["response"]["result"] = {
        "isError": True,
        "content": [{"type": "text", "text": "Native rejection"}],
    }
    backend = SolidCraftBackend(connector=StubConnector(exchanges))
    forge = Forge()
    forge.configure_logging(tmp_path)
    forge.configure_backend(backend)
    model = ModelIR((Box(60, 40, 10).to_ir(),))
    with forge:
        with pytest.raises(ForgeError, match="Native rejection"):
            forge.execute(model)
        count = len(backend.trace)
        with pytest.raises(ForgeError) as caught:
            forge.execute(model)
        assert caught.value.code == "BACKEND_SESSION_FAILED"
        assert len(backend.trace) == count
