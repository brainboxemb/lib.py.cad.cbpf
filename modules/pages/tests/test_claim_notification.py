"""Verify the exact notification attempt before the publisher is loaded."""

import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools.pages import claim_notification

REPOSITORY = "owner/repo"


@pytest.mark.parametrize(
    ("pages", "expected"),
    [
        ([{"jobs": []}], False),
        ([{"jobs": [{"name": "notify", "conclusion": "skipped"}]}], False),
        ([{"jobs": [{"name": "other", "conclusion": "success"}]}], False),
        (
            [
                {"jobs": [{"name": "notify", "conclusion": "failure"}]},
                {"jobs": [{"name": "notify", "conclusion": "success"}]},
            ],
            True,
        ),
    ],
)
def test_notification_requires_actual_success_on_any_page(
    monkeypatch: pytest.MonkeyPatch, pages: list[dict], expected: bool
) -> None:
    api = Mock(return_value=json.dumps(pages))
    monkeypatch.setattr(claim_notification.subprocess, "check_output", api)
    assert claim_notification.notification_succeeded(REPOSITORY, "123", "2") is expected
    api.assert_called_once_with(
        [
            "gh",
            "api",
            "--paginate",
            "--slurp",
            f"repos/{REPOSITORY}/actions/runs/123/attempts/2/jobs",
        ],
        text=True,
    )


@pytest.mark.parametrize(("run_id", "attempt"), [("", "1"), ("1/2", "1"), ("1", "x")])
def test_notification_rejects_non_numeric_identity(
    monkeypatch: pytest.MonkeyPatch, run_id: str, attempt: str
) -> None:
    api = Mock()
    monkeypatch.setattr(claim_notification.subprocess, "check_output", api)
    with pytest.raises(ValueError, match="identity"):
        claim_notification.notification_succeeded(REPOSITORY, run_id, attempt)
    api.assert_not_called()


@pytest.mark.parametrize("success", [True, False])
def test_notification_output_only_suppresses_non_successful_notifier(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, success: bool
) -> None:
    check = Mock(return_value=success)
    monkeypatch.setattr(claim_notification, "notification_succeeded", check)
    output = tmp_path / "github-output"
    monkeypatch.setenv("GITHUB_REPOSITORY", REPOSITORY)
    monkeypatch.setenv("RUN_ID", "123")
    monkeypatch.setenv("ATTEMPT", "2")
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    claim_notification.main()
    check.assert_called_once_with(REPOSITORY, "123", "2")
    if success:
        assert not output.exists()
    else:
        assert output.read_text() == "reconcile=false\n"
