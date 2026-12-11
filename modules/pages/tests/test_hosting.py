"""Verify optional Pages hosting refresh behavior."""

import subprocess
from unittest.mock import Mock

import pytest

from forge_dev_tools.pages import hosting


@pytest.mark.parametrize("failure", [None, OSError, subprocess.CalledProcessError])
def test_hosting_refresh_is_optional(monkeypatch, capsys, failure):
    command = ["gh", "api", "--method", "POST", "repos/owner/repo/pages/builds"]
    run = Mock()
    if failure is OSError:
        run.side_effect = OSError("gh unavailable")
    elif failure is subprocess.CalledProcessError:
        run.side_effect = subprocess.CalledProcessError(1, command)
    monkeypatch.setattr(hosting.subprocess, "run", run)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")

    hosting.main()

    run.assert_called_once_with(command, check=True)
    assert ("::warning::" in capsys.readouterr().out) is (failure is not None)
