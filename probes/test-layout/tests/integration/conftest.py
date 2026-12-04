"""Native fixtures activate only when a native test requests them."""

import json
import os
from pathlib import Path

import pytest

from forge.backend.solidcraft import SolidCraftBackend
from forge_dev_tools.native_batch import native_batch, native_command


@pytest.fixture(scope="session")
def runtime_batch():
    """Own one container for the requesting pytest worker."""
    with native_batch(
        Path(os.environ["FORGE_STEP"]), Path(os.environ["FORGE_EVIDENCE"])
    ):
        yield


@pytest.fixture
def native_workspace(runtime_batch, request):
    """Provide one independently named model evidence directory."""
    output = Path(os.environ["FORGE_EVIDENCE"]) / "examples" / request.node.name
    output.mkdir(parents=True)
    return output, native_command(output)


@pytest.fixture
def native_backend(native_workspace):
    """Expose the real backend without a public Forge instance."""
    output, command = native_workspace
    backend = SolidCraftBackend(command, workspace=output)
    backend.open()
    try:
        yield backend
    finally:
        backend.close()
        (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
