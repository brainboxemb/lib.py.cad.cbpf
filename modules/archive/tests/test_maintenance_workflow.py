"""Prove pinned maintenance orchestration without requalifying historical CAD."""

import json
import os
import sys
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock

import pytest
import yaml

from forge_dev_tools import maintenance_workflow

SOURCE = "a" * 40
ARCHIVE = "b" * 40
STEP = "step0090"


@pytest.mark.parametrize("modern", [True, False])
@pytest.mark.parametrize(
    ("operation", "command"),
    [("verify", "verify"), ("qualify", "select"), ("publish", "verify")],
)
def test_select_preserves_pinned_archive_cli(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    modern: bool,
    operation: str,
    command: str,
) -> None:
    if modern:
        (tmp_path / "modules/archive").mkdir(parents=True)
    matrix = '{"include":[]}'
    execute = Mock(return_value=matrix + "\n")
    monkeypatch.setattr(maintenance_workflow.subprocess, "check_output", execute)
    assert maintenance_workflow.select_matrix(tmp_path, operation, STEP) == matrix
    roots = ("modules/common/src", "modules/archive/src") if modern else ("tools/src",)
    assert execute.call_args.args[0] == [
        sys.executable,
        "-m",
        "forge_dev_tools.archive",
        command,
        "--step",
        STEP,
    ]
    assert execute.call_args.kwargs["cwd"] == tmp_path
    assert execute.call_args.kwargs["env"]["PYTHONPATH"] == os.pathsep.join(
        str(tmp_path / root) for root in roots
    )


@pytest.mark.parametrize("modern", [True, False])
def test_prepare_uses_only_selected_source_packages(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, modern: bool
) -> None:
    if modern:
        (tmp_path / "modules/build").mkdir(parents=True)
    git = Mock(return_value=SOURCE + "\n")
    install = Mock()
    monkeypatch.setattr(maintenance_workflow.subprocess, "check_output", git)
    monkeypatch.setattr(maintenance_workflow.subprocess, "run", install)
    maintenance_workflow.prepare_checkout(tmp_path, SOURCE)
    git.assert_called_once_with(["git", "rev-parse", "HEAD"], cwd=tmp_path, text=True)
    packages = (
        [
            "./modules/common",
            "./modules/verification",
            "./modules/documentation",
            "./modules/build",
            "./modules/archive",
            "./modules/pages",
        ]
        if modern
        else ["./tools"]
    )
    install.assert_called_once_with(
        [sys.executable, "-m", "pip", "install", *packages],
        cwd=tmp_path,
        check=True,
    )


def test_wrong_source_rejected_before_install(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    install = Mock()
    monkeypatch.setattr(
        maintenance_workflow.subprocess, "check_output", Mock(return_value=ARCHIVE)
    )
    monkeypatch.setattr(maintenance_workflow.subprocess, "run", install)
    with pytest.raises(ValueError, match="checkout differs"):
        maintenance_workflow.prepare_checkout(tmp_path, SOURCE)
    install.assert_not_called()


@pytest.mark.parametrize("success", [True, False])
def test_qualification_preserves_layers_and_provenance(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, success: bool
) -> None:
    layers = ["static", "unit", "backend"]
    (tmp_path / "ci.yml").write_text(json.dumps({"steps": {STEP: layers}}))
    (tmp_path / "build").mkdir()
    monkeypatch.setattr(
        maintenance_workflow.subprocess, "check_output", Mock(return_value=SOURCE)
    )
    runner = ModuleType("forge_dev_tools.runner")
    selection_module = ModuleType("forge_dev_tools.selection")
    run = Mock(return_value=success)
    selection = Mock()
    monkeypatch.setattr(runner, "run", run, raising=False)
    monkeypatch.setattr(selection_module, "RunSelection", selection, raising=False)
    monkeypatch.setitem(sys.modules, runner.__name__, runner)
    monkeypatch.setitem(sys.modules, selection_module.__name__, selection_module)

    assert maintenance_workflow.qualify(tmp_path, STEP, SOURCE, ARCHIVE) is success
    selection.assert_called_once_with(
        {STEP: layers}, "continue-on-error", "maintenance", "qualification", "selected"
    )
    run.assert_called_once_with(
        tmp_path, selection.return_value, SOURCE, "archive/steps"
    )
    assert json.loads((tmp_path / "build/archive-provenance.json").read_text()) == {
        "step": STEP,
        "archive": ARCHIVE,
        "source": SOURCE,
        "purpose": "new historical requalification, not original acceptance",
    }


def test_maintenance_workflow_keeps_exact_source_and_read_only_pr_boundary() -> None:
    path = Path(__file__).resolve().parents[3] / ".github/workflows/maintenance.yml"
    workflow = yaml.load(path.read_text(), Loader=yaml.BaseLoader)
    jobs = workflow["jobs"]
    assert workflow["permissions"] == {"contents": "read"}
    for name, ref in (("select", "dev"), ("qualify", "${{ matrix.source }}")):
        job = jobs[name]
        assert job["if"].startswith("github.event_name == 'workflow_dispatch'")
        trusted, selected = job["steps"][:2]
        assert trusted["with"]["ref"] == "${{ github.sha }}"
        assert trusted["with"]["path"] == "workflow-source"
        assert trusted["with"]["sparse-checkout"] == (
            "modules/archive/src/forge_dev_tools/maintenance_workflow.py"
        )
        assert trusted["with"]["persist-credentials"] == "false"
        assert selected["with"]["ref"] == ref
        assert selected["with"]["path"] == "selected-source"
        assert selected["with"]["fetch-depth"] == "0"
        assert selected["with"]["persist-credentials"] == "false"
        for step in job["steps"]:
            if "maintenance_workflow.py" in step.get("run", ""):
                assert step["working-directory"] == "selected-source"
    assert jobs["qualify"]["steps"][-1]["with"]["path"] == "selected-source/build/"
    assert jobs["qualify"]["steps"][-1]["with"]["name"] == (
        "historical-${{ matrix.step }}-${{ matrix.archive }}"
    )
    for name in ("contracts", "source-route", "native-case"):
        assert jobs[name]["permissions"] == {"contents": "read"}
        assert jobs[name]["if"].startswith("github.event_name == 'pull_request'")
    assert jobs["publish"]["if"].startswith("github.event_name == 'workflow_dispatch'")
    assert all(
        len(step["run"].splitlines()) == 1
        for job in jobs.values()
        for step in job["steps"]
        if "run" in step
    )
