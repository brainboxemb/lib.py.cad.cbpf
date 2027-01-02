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

        def create(command, workspace):
            backend = SolidCraftBackend(command, workspace=workspace)
            return backend, backend

        with _persistent_role(request, output, trace, role, native_query, create) as (
            _,
            backend,
        ):
            yield backend

    return open_session


@contextmanager
def _persistent_role(request, output, trace, role, query, create):
    """Reuse an explicitly selected role, retiring it on any failed phase."""
    # Trusted tests may access only the evidence tree of their own worker.
    root = Path(os.environ["FORGE_EVIDENCE"]).resolve() / "examples"
    if not output.resolve().is_relative_to(root) or output.resolve() == root:
        raise ValueError("Persistent native case outside worker evidence")
    roles, cleanup = request.getfixturevalue("persistent_native_roles")
    if role not in roles:
        launch = root / f"_persistent_native_{role}"
        launch.mkdir(parents=True, exist_ok=True)
        owner, backend = create(native_command(launch), root)
        owner.open()
        cleanup.callback(owner.close)
        roles[role] = (owner, backend)
    owner, backend = roles[role]
    try:
        session = backend._require_session()
        try:
            _reset_native_document(backend, query)
            yield owner, backend
            backend._require_session()
        finally:
            # Preserve actual negotiation and wire IDs, never earlier case traces.
            (output / trace).write_text(json.dumps(backend.trace, indent=2))
            session.trace.clear()
    except BaseException as error:
        del roles[role]
        try:
            owner.close()
        except Exception as cleanup_error:
            error.add_note(str(cleanup_error))
        raise


@pytest.fixture
def forge_session(request, native_query):
    """Open Forge; optionally reuse separate trusted build and verify roles."""
    from cbpf.backend.solidcraft import SolidCraftBackend
    from cbpf.forge import Forge

    def create(command, workspace):
        forge = Forge()
        backend = SolidCraftBackend(command, workspace=workspace)
        forge.configure_backend(backend)
        return forge, backend

    @contextmanager
    def open_session(output, command, trace="session.json", *, role=None):
        if role not in (None, "build", "verify"):
            raise ValueError(f"Unknown Forge session role: {role}")
        if role is not None and os.environ.get("FORGE_NATIVE_BATCH_MODE") != "isolated":
            # Keep Forge and direct adapter sessions independent. These roles
            # are for successful geometry tests without Forge reconfiguration.
            with _persistent_role(
                request, output, trace, f"forge_{role}", native_query, create
            ) as pair:
                yield pair
            return
        forge, backend = create(command, output)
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
def verify_parameter_edits(native_query):
    """Measure each edit; save and reopen only at explicit phase boundaries."""

    def replay(backend, path, values, verify, phases, *, save=None):
        save = backend.save if save is None else save
        if not phases or any(not phase for phase in phases):
            raise ValueError("Parameter replay requires nonempty edit phases")
        for phase in phases:
            for name, value in phase:
                change = native_query(
                    backend, "parameters.change", {"name": name, "expression": value}
                )
                assert change["errors"] == [], (name, change)
                values[name] = value
                verify(backend)
            save(path)
            native_query(backend, "doc.open", {"path": str(path)})
            verify(backend)

    return replay


@pytest.fixture
def snapshot_examples():
    """Use the accepted snapshot's executable documentation sources."""
    return Path(os.environ["FORGE_STEP"]) / "examples"


@pytest.fixture
def write_model_evidence():
    """Serialize observed model, execution and measurement, never assert them."""

    def write(output, model, result, bodies, backend):
        data = {
            "ir.json": model.to_dict(),
            "execution.json": {**asdict(result), "status": "passed"},
            "verification.json": {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in bodies],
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
