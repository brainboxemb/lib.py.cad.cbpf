"""Verify exact scripted transport fixture validation and replay."""

import json
from pathlib import Path

import pytest

from cbpf.backend.core.stub_connector import StubConnector
from cbpf.shared.diagnostics import ForgeError

STEP = Path(__file__).resolve().parents[4]


def test_connector_rejects_unexpected_and_unused_messages() -> None:
    """Given: The independently recorded single-box exchanges.
    When: Send an unexpected request and close before consuming the fixture.
    Then: Reject the different request and report unused exchanges.
    """
    exchanges = json.loads(
        (STEP / "examples/connector-fixture.json").read_text(encoding="utf-8")
    )
    connector = StubConnector(exchanges)
    connector.open()
    with pytest.raises(ForgeError, match="Request differs"):
        connector.send("{}")
    with pytest.raises(ForgeError, match="Unused fixture"):
        connector.close()


def test_invalid_fixture() -> None:
    """Given: A dictionary instead of the required exchange list.
    When: Construct the scripted connector.
    Then: Report CONNECTOR_FIXTURE_INVALID.
    """
    with pytest.raises(ForgeError) as caught:
        StubConnector({"request": {}})
    assert caught.value.code == "CONNECTOR_FIXTURE_INVALID"
