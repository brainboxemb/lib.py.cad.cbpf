"""Verify the archive entry point independently of GitHub write permissions."""

import os
from pathlib import Path
from unittest.mock import Mock

import pytest

from forge_dev_tools import archive_workflow

SOURCE = "a" * 40
EVIDENCE = "b" * 40


def test_archive_identity_selects_only_the_requested_pair() -> None:
    env = {
        "MODE": "archive",
        "MANUAL_SOURCE": SOURCE,
        "MANUAL_EVIDENCE": EVIDENCE,
        "AUTO_SOURCE": EVIDENCE,
        "AUTO_EVIDENCE": SOURCE,
    }
    assert archive_workflow.resolve_identity(env) == (SOURCE, EVIDENCE)
    env["MODE"] = "qualification"
    assert archive_workflow.resolve_identity(env) == (EVIDENCE, SOURCE)
    env["AUTO_SOURCE"] = "dev"
    with pytest.raises(ValueError, match="exact source"):
        archive_workflow.resolve_identity(env)


@pytest.mark.parametrize("modern", [True, False])
@pytest.mark.parametrize("already_archived", [True, False])
def test_archive_uses_exact_checkout_and_reports_only_new_snapshot(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    modern: bool,
    already_archived: bool,
) -> None:
    _check_checkout(tmp_path, monkeypatch, modern, already_archived, recovery=False)


@pytest.mark.parametrize("modern", [True, False])
@pytest.mark.parametrize("already_archived", [True, False])
def test_explicit_recovery_uses_current_archive_only_for_modern_source(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    modern: bool,
    already_archived: bool,
) -> None:
    _check_checkout(tmp_path, monkeypatch, modern, already_archived, recovery=True)


def test_explicit_recovery_reads_active_step_from_trusted_layout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _check_checkout(
        tmp_path, monkeypatch, True, False, recovery=True, active_config=True
    )


def test_archive_rejects_wrong_checkout_before_execution(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(archive_workflow, "_git", Mock(return_value=EVIDENCE))
    run = Mock()
    monkeypatch.setattr(archive_workflow.subprocess, "run", run)
    with pytest.raises(ValueError, match="checkout differs"):
        archive_workflow.archive_checkout(tmp_path, SOURCE, EVIDENCE)
    run.assert_not_called()


def _check_checkout(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    modern: bool,
    already_archived: bool,
    *,
    recovery: bool,
    active_config: bool = False,
) -> None:
    trusted = tmp_path.parent / "workflow-source" / "modules"
    monkeypatch.setattr(
        archive_workflow,
        "__file__",
        str(trusted / "archive/src/forge_dev_tools/archive_workflow.py"),
    )
    if modern:
        (tmp_path / "modules/archive/src").mkdir(parents=True)
        (tmp_path / "modules/common/src").mkdir(parents=True)
    else:
        (tmp_path / "tools/src").mkdir(parents=True)
    if active_config:
        (tmp_path / "ci.yml").write_text("active_step: step0133\n")
        (tmp_path / "pyproject.toml").write_text("")
    else:
        (tmp_path / "step.txt").write_text("step0133\n")
    output = tmp_path / "github-output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    git = Mock(side_effect=[SOURCE, "", "", "existing" if already_archived else ""])
    run = Mock()
    monkeypatch.setattr(archive_workflow, "_git", git)
    monkeypatch.setattr(archive_workflow.subprocess, "run", run)

    layout = Mock(return_value="step0133\n")
    monkeypatch.setattr(archive_workflow.subprocess, "check_output", layout)

    archive_workflow.archive_checkout(tmp_path, SOURCE, EVIDENCE, recovery=recovery)

    assert git.call_args_list[0].args == (tmp_path, "rev-parse", "HEAD")
    assert git.call_args_list[-1].args == (
        tmp_path,
        "ls-remote",
        "--refs",
        "origin",
        "refs/tags/snapshot/step0133",
    )
    call = run.call_args
    options = ["-P"] if modern and recovery else []
    assert call.args[0][1:] == [
        *options,
        "-m",
        "forge_dev_tools.archive",
        "archive",
        "--source",
        SOURCE,
        "--evidence",
        EVIDENCE,
    ]
    assert call.kwargs["cwd"] == tmp_path
    modules = trusted if recovery else tmp_path / "modules"
    roots = (
        (modules / "common/src", modules / "archive/src")
        if modern
        else (tmp_path / "tools/src",)
    )
    assert call.kwargs["env"]["PYTHONPATH"] == os.pathsep.join(map(str, roots))
    if active_config:
        layout.assert_called_once()
        assert layout.call_args.args[0][1:3] == ["-P", "-c"]
        assert layout.call_args.kwargs["cwd"] == tmp_path
        assert (
            layout.call_args.kwargs["env"]["PYTHONPATH"]
            == call.kwargs["env"]["PYTHONPATH"]
        )
    else:
        layout.assert_not_called()
    assert run.call_count == (2 if modern else 1)
    if modern:
        setup = run.call_args_list[0]
        if recovery:
            assert setup.args[0][1:] == [
                "-I",
                str(trusted / "common/src/forge_dev_tools/source_setup.py"),
                str(trusted / "common"),
                str(trusted / "archive"),
            ]
            assert setup.kwargs["cwd"] == trusted.parent
        else:
            assert setup.args[0][1:] == ["-m", "pip", "install", "./modules/common"]
            assert setup.kwargs["cwd"] == tmp_path
    if already_archived:
        assert not output.exists()
    else:
        assert output.read_text() == "new_step=step0133\n"
