"""Retain the selected-source workflow commands across repository revisions."""

import runpy

import pytest

from forge_dev_tools.pages.workflow import lanes, preview


@pytest.mark.parametrize(
    ("command", "owner"),
    [("lane_workflow", lanes), ("preview_workflow", preview)],
)
def test_original_command_dispatches_to_grouped_adapter(
    command, owner, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = []
    monkeypatch.setattr(owner, "main", lambda: calls.append(command))
    runpy.run_module(f"forge_dev_tools.pages.{command}", run_name="__main__")
    assert calls == [command]
