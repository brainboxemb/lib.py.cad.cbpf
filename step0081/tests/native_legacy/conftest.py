"""Keep unmigrated native tests in the same runtime batch as owned tests."""

import pytest


@pytest.fixture(scope="session", autouse=True)
def legacy_native_runtime(runtime_batch):
    """Start the shared native batch only for native test execution."""
    yield
