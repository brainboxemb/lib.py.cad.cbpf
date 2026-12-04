"""Native fixtures activate only when a native test requests them."""

import json
import os
from contextlib import contextmanager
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
    from forge.backend.solidcraft import SolidCraftBackend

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


@pytest.fixture
def native_session():
    """Open and close only the adapter; preserve each phase's wire trace."""
    from forge.backend.solidcraft import SolidCraftBackend

    @contextmanager
    def open_session(output, command, trace="session.json"):
        backend = SolidCraftBackend(command, workspace=output)
        backend.open()
        try:
            yield backend
        finally:
            backend.close()
            (output / trace).write_text(json.dumps(backend.trace, indent=2))

    return open_session


@pytest.fixture
def forge_session():
    """Open and close the public Forge chain; retain each phase's wire trace."""
    from forge.backend.solidcraft import SolidCraftBackend
    from forge.forge import Forge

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
