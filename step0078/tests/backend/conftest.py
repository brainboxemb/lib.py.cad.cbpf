"""Explicit native batch lifetime for the S59 backend qualification."""

import os
from pathlib import Path

import pytest

from forge_dev_tools.native_batch import native_batch


@pytest.fixture(scope="session", autouse=True)
def runtime_batch():
    """Keep the runtime containers alive, not the native CAD documents."""
    step = Path(__file__).resolve().parents[2]
    output = Path(os.environ["FORGE_EVIDENCE"])
    with native_batch(
        step, output, mode=os.environ.get("FORGE_NATIVE_BATCH_MODE", "batch")
    ):
        yield
