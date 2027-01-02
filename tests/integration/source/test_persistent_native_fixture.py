"""Source-only checks for the native fixture's explicit persistent roles."""

import json

import pytest

from cbpf.backend import solidcraft
from forge_dev_tools import native_batch


@pytest.fixture(scope="session")
def runtime_batch():
    """Override the real container only for this controlled lifecycle test."""
    yield


@pytest.fixture
def native_query():
    return lambda backend, command, params: backend.query(command, params)


def test_persistent_native_roles_and_failure_cleanup(request, monkeypatch, tmp_path):
    """Given: A controlled native adapter and worker evidence tree.
    When: Reuse build, reopen separately, fail a phase, and request isolation.
    Then: Reset and trace ownership are per case, roles are independent,
          failures retire the role, and isolated mode always closes.
    """
    monkeypatch.setattr(solidcraft, "SolidCraftBackend", _LifecycleBackend)
    monkeypatch.setattr(native_batch, "_active", _CommandBatch())
    monkeypatch.setenv("FORGE_EVIDENCE", str(tmp_path))
    monkeypatch.setenv("FORGE_NATIVE_BATCH_MODE", "batch")
    native_session = request.getfixturevalue("native_session")

    def workspace(name):
        output = tmp_path / "examples" / name
        output.mkdir(parents=True)
        return output

    first = workspace("first")
    with native_session(first, ("cold",), role="build") as build:
        assert build.trace[0] == "open"
        build.session.trace.append("first")
    assert build.closed == 0
    assert build.trace == ()
    assert json.loads((first / "session.json").read_text())[-1] == "first"

    second = workspace("second")
    with native_session(second, ("cold",), role="build") as reused:
        assert reused is build
        assert reused.document == 2
        assert "first" not in reused.trace and "open" not in reused.trace
        reused.session.trace.append("second")
    assert json.loads((second / "session.json").read_text())[-1] == "second"

    with native_session(second, ("cold",), "reopen-session.json", role="verify") as (
        verify
    ):
        assert verify is not build
        assert verify.document == 1

    failed = workspace("failed")
    with pytest.raises(RuntimeError, match="sentinel"):
        with native_session(failed, ("cold",), role="build") as reused:
            assert reused is build
            reused.session.trace.append("failure")
            raise RuntimeError("sentinel")
    assert build.closed == 1
    assert json.loads((failed / "session.json").read_text())[-1] == "failure"

    recovered = workspace("recovered")
    with native_session(recovered, ("cold",), role="build") as replacement:
        assert replacement is not build
        replacement.leak = True
    leaked = workspace("leaked")
    with pytest.raises(RuntimeError, match="contains bodies"):
        with native_session(leaked, ("cold",), role="build"):
            pytest.fail("A failed reset must not yield the adapter")
    assert replacement.closed == 1
    assert "measure" in json.loads((leaked / "session.json").read_text())

    outside = tmp_path / "outside"
    outside.mkdir()
    with pytest.raises(ValueError, match="outside worker evidence"):
        with native_session(outside, ("cold",), role="verify"):
            pytest.fail("A case outside the worker evidence is not authorized")

    monkeypatch.setenv("FORGE_NATIVE_BATCH_MODE", "isolated")
    with native_session(workspace("isolated-one"), ("cold",), role="build") as one:
        assert one is not replacement
    with native_session(workspace("isolated-two"), ("cold",), role="build") as two:
        assert two is not one
    assert one.closed == two.closed == 1
    assert verify.closed == 0


class _CommandBatch:
    def command(self, output, *, role):
        assert output.name in (
            "_persistent_native_build",
            "_persistent_native_verify",
            "_persistent_native_forge_build",
            "_persistent_native_forge_verify",
        )
        assert role == "solidcraft"
        return ("persistent",)


class _LifecycleBackend:
    def __init__(self, command, workspace):
        self.command = command
        self.workspace = workspace
        self.session = _Trace()
        self.document = 0
        self.closed = 0
        self.leak = False

    @property
    def trace(self):
        return tuple(self.session.trace)

    def open(self):
        self.session.trace.append("open")

    def close(self):
        if not self.closed:
            self.closed += 1
            self.session.trace.append("close")

    def _require_session(self):
        assert not self.closed
        return self.session

    def measure(self):
        self.session.trace.append("measure")
        return ("residual",) if self.leak else ()

    def query(self, command, params=None):
        self.session.trace.append(command)
        if command == "document.revision":
            return {"document_id": f"document-{self.document}"}
        if command == "file.new":
            self.document += 1
            return {}
        if command == "parameters.list":
            return {"parameters": [], "cycles": []}
        if command == "document.inspect":
            return {
                "bodies": [],
                "params": [],
                "sketches": [],
                "selection": [],
                "timeline": [],
                "active_sketch": None,
                "path": None,
            }
        if command == "component.list":
            return {
                "active": 0,
                "active_path": [],
                "pending_moves": [],
                "components": [
                    {
                        "id": 0,
                        "bodies": [],
                        "features": [],
                        "sketches": [],
                        "construction": [],
                        "occurrences": [],
                        "children": [],
                    }
                ],
            }
        raise AssertionError(command)


class _Trace:
    def __init__(self):
        self.trace = []


def test_parameter_edits_preserve_checks_at_explicit_save_boundaries(
    verify_parameter_edits, tmp_path
):
    """Given: A dummy adapter and explicit edit phases.
    When: Replay edits, save checkpoints, and reject an invalid edit.
    Then: Measure every edit, reopen only phase boundaries, and propagate failure.
    """
    events = []
    values = {"count": 1, "pitch": 10}
    path = tmp_path / "model.sc"

    class Adapter:
        def save(self, target):
            assert target == path
            events.append(("save", dict(values)))

        def query(self, command, params):
            if command == "parameters.change":
                events.append(("edit", params["name"], params["expression"]))
                return {"errors": ["invalid"] if params["expression"] < 0 else []}
            assert command == "doc.open" and params == {"path": str(path)}
            events.append(("open", dict(values)))
            return {}

    adapter = Adapter()

    def verify(backend):
        assert backend is adapter
        events.append(("check", dict(values)))

    verify_parameter_edits(
        adapter,
        path,
        values,
        verify,
        ([("count", 3), ("pitch", 12)], [("count", 1)], [("count", 3)]),
    )
    assert [event[0] for event in events] == [
        "edit",
        "check",
        "edit",
        "check",
        "save",
        "open",
        "check",
        "edit",
        "check",
        "save",
        "open",
        "check",
        "edit",
        "check",
        "save",
        "open",
        "check",
    ]
    assert [event[1] for event in events if event[0] == "save"] == [
        {"count": 3, "pitch": 12},
        {"count": 1, "pitch": 12},
        {"count": 3, "pitch": 12},
    ]
    events.clear()
    with pytest.raises(AssertionError):
        verify_parameter_edits(adapter, path, values, verify, ([("count", -1)],))
    assert events == [("edit", "count", -1)]

    events.clear()

    def save_through_forge(target):
        assert target == path
        events.append(("forge-save", dict(values)))

    verify_parameter_edits(
        adapter,
        path,
        values,
        verify,
        ([("count", 2)],),
        save=save_through_forge,
    )
    assert [event[0] for event in events] == [
        "edit",
        "check",
        "forge-save",
        "open",
        "check",
    ]
    with pytest.raises(ValueError):
        verify_parameter_edits(adapter, path, values, verify, ([],))


def test_forge_roles_reuse_reset_and_retire(request, monkeypatch, tmp_path):
    """Given: A real Forge with a dummy adapter and separate role workspaces.
    When: Reuse a build, open a verify role, and fail the reused build.
    Then: Reset each case, retain independent traces, and retire failed roles.
    """
    monkeypatch.setattr(solidcraft, "SolidCraftBackend", _LifecycleBackend)
    monkeypatch.setattr(native_batch, "_active", _CommandBatch())
    monkeypatch.setenv("FORGE_EVIDENCE", str(tmp_path))
    monkeypatch.setenv("FORGE_NATIVE_BATCH_MODE", "batch")
    forge_session = request.getfixturevalue("forge_session")

    def workspace(name):
        output = tmp_path / "examples" / name
        output.mkdir(parents=True)
        return output

    first = workspace("forge-first")
    with forge_session(first, ("cold",), role="build") as (forge, backend):
        backend.session.trace.append("first")
        assert forge.measure() == ()
    assert backend.closed == 0
    second = workspace("forge-second")
    with forge_session(second, ("cold",), role="build") as (again, reused):
        assert again is forge and reused is backend
        assert reused.document == 2
        assert "first" not in reused.trace
    assert "first" in json.loads((first / "session.json").read_text())
    assert "first" not in json.loads((second / "session.json").read_text())
    with forge_session(second, ("cold",), "verify.json", role="verify") as (
        verification,
        independent,
    ):
        assert verification is not forge and independent is not backend

    with pytest.raises(RuntimeError, match="sentinel"):
        with forge_session(second, ("cold",), "failure.json", role="build"):
            raise RuntimeError("sentinel")
    assert backend.closed == 1
    with forge_session(workspace("replacement"), ("cold",), role="build") as (
        replacement,
        fresh,
    ):
        assert replacement is not forge and fresh is not backend

    monkeypatch.setenv("FORGE_NATIVE_BATCH_MODE", "isolated")
    with forge_session(workspace("isolated-forge"), ("cold",), role="verify") as (
        _,
        cold,
    ):
        assert cold is not independent
    assert cold.closed == 1
