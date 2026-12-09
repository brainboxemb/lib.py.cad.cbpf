"""Native fixtures activate only when a native test requests them."""

import json
import os
from contextlib import ExitStack, contextmanager
from dataclasses import asdict
from pathlib import Path

import pytest

from forge_dev_tools.native_batch import native_batch, native_command


@pytest.fixture(scope="session")
def runtime_batch():
    """Own one container for the requesting pytest worker."""
    with native_batch(
        Path(os.environ["FORGE_STEP"]),
        Path(os.environ["FORGE_EVIDENCE"]),
        mode=os.environ.get("FORGE_NATIVE_BATCH_MODE", "batch"),
    ):
        yield


@pytest.fixture
def native_workspace(runtime_batch, request):
    """Provide one independently named model evidence directory."""
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / request.node.name
    output.mkdir(parents=True, exist_ok=True)
    return output, native_command(output)


@pytest.fixture
def native_backend(native_workspace):
    """Expose the real backend without a public Forge instance."""
    from cbpf.backend.solidcraft import SolidCraftBackend

    output, command = native_workspace
    backend = SolidCraftBackend(command, workspace=output)
    backend.open()
    try:
        yield backend
    finally:
        backend.close()
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))


@pytest.fixture
def native_case(runtime_batch):
    """Provide an explicitly named evidence workspace and native command."""

    def create(case):
        output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / case
        output.mkdir(parents=True, exist_ok=True)
        return output, native_command(output)

    return create


@pytest.fixture(scope="session")
def persistent_native_roles(runtime_batch):
    """Own only explicitly requested trusted build/verify roles for one worker."""
    with ExitStack() as cleanup:
        yield {}, cleanup


@pytest.fixture
def native_session(request, native_query):
    """Preserve cold sessions by default; opt in to independent persistent roles."""
    from cbpf.backend.solidcraft import SolidCraftBackend

    @contextmanager
    def open_session(output, command, trace="session.json", *, role=None):
        if role not in (None, "build", "verify"):
            raise ValueError(f"Unknown native session role: {role}")
        if role is None or os.environ.get("FORGE_NATIVE_BATCH_MODE") == "isolated":
            backend = SolidCraftBackend(command, workspace=output)
            backend.open()
            try:
                yield backend
            finally:
                backend.close()
                (output / trace).write_text(json.dumps(backend.trace, indent=2))
            return

        # These roles are restricted to trusted tests. Native paths are
        # authorized only within this worker's evidence tree.
        root = Path(os.environ["FORGE_EVIDENCE"]).resolve() / "examples"
        if not output.resolve().is_relative_to(root) or output.resolve() == root:
            raise ValueError("Persistent native case outside worker evidence")
        roles, cleanup = request.getfixturevalue("persistent_native_roles")
        if role not in roles:
            launch = root / f"_persistent_native_{role}"
            launch.mkdir(parents=True, exist_ok=True)
            backend = SolidCraftBackend(native_command(launch), workspace=root)
            backend.open()
            cleanup.callback(backend.close)
            roles[role] = backend
        backend = roles[role]
        try:
            session = backend._require_session()
            try:
                _reset_native_document(backend, native_query)
                yield backend
                backend._require_session()
            finally:
                # The actual negotiation belongs only to the first phase.
                # Preserve monotonic wire IDs; never copy earlier case traces.
                (output / trace).write_text(json.dumps(backend.trace, indent=2))
                session.trace.clear()
        except BaseException as error:
            del roles[role]
            try:
                backend.close()
            except Exception as cleanup_error:
                error.add_note(str(cleanup_error))
            raise

    return open_session


@pytest.fixture
def forge_session():
    """Open and close the public Forge chain; retain each phase's wire trace."""
    from cbpf.backend.solidcraft import SolidCraftBackend
    from cbpf.forge import Forge

    @contextmanager
    def open_session(output, command, trace="session.json"):
        forge = Forge()
        backend = SolidCraftBackend(command, workspace=output)
        forge.configure_backend(backend)
        try:
            with forge:
                yield forge, backend
        finally:
            (output / trace).write_text(json.dumps(backend.trace, indent=2))

    return open_session


@pytest.fixture
def native_query():
    """Send an explicit native command without adding frontend/engine behavior."""

    def query(backend, command, params):
        return backend._payload(
            backend._require_session().call(
                "execute", {"command": command, "params": params}
            )
        )

    return query


@pytest.fixture
def snapshot_examples():
    """Use the accepted snapshot's executable documentation sources."""
    return Path(os.environ["FORGE_STEP"]) / "examples"


@pytest.fixture
def write_model_evidence():
    """Serialize observed model, execution and measurement, never assert them."""

    def write(output, model, result, body, backend):
        data = {
            "ir.json": model.to_dict(),
            "execution.json": {**asdict(result), "status": "passed"},
            "verification.json": {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body)],
            },
            "session.json": backend.trace,
        }
        for name, value in data.items():
            (output / name).write_text(json.dumps(value, indent=2))

    return write


def _reset_native_document(backend, query):
    """Observe the catalog's fail-closed reset before a trusted case."""
    before = query(backend, "document.revision", {})["document_id"]
    query(backend, "file.new", {})
    after = query(backend, "document.revision", {})["document_id"]
    if not after or before == after:
        raise RuntimeError("SolidCraft did not create a new document identity")
    if backend.measure():
        raise RuntimeError("New SolidCraft document contains bodies")
    parameters = query(backend, "parameters.list", {"filter": "all"})
    if parameters["parameters"] or parameters["cycles"]:
        raise RuntimeError("New SolidCraft document contains parameters")
    document = query(
        backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
    )
    if any(
        document[key]
        for key in ("bodies", "params", "sketches", "selection", "timeline")
    ):
        raise RuntimeError("New SolidCraft document contains residual design state")
    if document["active_sketch"] is not None or document["path"] is not None:
        raise RuntimeError("New SolidCraft document has an active sketch or file")
    components = query(backend, "component.list", {"compact": True})
    roots = components["components"]
    if (
        components["active"] != 0
        or components["active_path"]
        or components["pending_moves"]
        or len(roots) != 1
        or roots[0]["id"] != 0
        or any(
            roots[0][key]
            for key in (
                "bodies",
                "features",
                "sketches",
                "construction",
                "occurrences",
                "children",
            )
        )
    ):
        raise RuntimeError("New SolidCraft document contains residual component state")


@pytest.fixture(autouse=True)
def _research_native_command_profile(request, monkeypatch):
    """I040 research only: measure existing calls without changing their results."""
    modules = {
        "test_hole_composition_native.py",
        "test_composed_cut_pattern_native.py",
        "test_shell_face_references_native.py",
        "test_mounting_rail_native.py",
        "test_hub75_seam_loft_native.py",
    }
    if request.node.path.name not in modules or "FORGE_EVIDENCE" not in os.environ:
        yield
        return

    from time import perf_counter_ns

    from cbpf.backend.solidcraft.session import SolidCraftSession

    original_call = SolidCraftSession.call
    original_open = SolidCraftSession.open
    original_close = SolidCraftSession.close
    rows = []
    sessions = {}

    def record(session, operation, started, ok):
        rows.append(
            {
                "session": sessions.setdefault(session, len(sessions) + 1),
                "operation": operation,
                "request_id": session._id,
                "duration_ns": perf_counter_ns() - started,
                "ok": ok,
            }
        )

    def timed_call(session, name, arguments):
        started = perf_counter_ns()
        ok = False
        try:
            result = original_call(session, name, arguments)
            ok = True
            return result
        finally:
            record(session, arguments.get("command", name), started, ok)

    def timed_open(session):
        started = perf_counter_ns()
        ok = False
        try:
            original_open(session)
            ok = True
        finally:
            record(session, "<session.open>", started, ok)

    def timed_close(session):
        started = perf_counter_ns()
        ok = False
        try:
            original_close(session)
            ok = True
        finally:
            record(session, "<session.close>", started, ok)

    monkeypatch.setattr(SolidCraftSession, "call", timed_call)
    monkeypatch.setattr(SolidCraftSession, "open", timed_open)
    monkeypatch.setattr(SolidCraftSession, "close", timed_close)
    started = perf_counter_ns()
    try:
        yield
    finally:
        elapsed = perf_counter_ns() - started
        output = (
            Path(os.environ["FORGE_EVIDENCE"])
            / "profiles"
            / request.node.path.stem
        )
        output.mkdir(parents=True, exist_ok=True)
        (output / (request.node.name + ".json")).write_text(
            json.dumps(
                {
                    "nodeid": request.node.nodeid,
                    "elapsed_ns": elapsed,
                    "calls": rows,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
