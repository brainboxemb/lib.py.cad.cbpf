"""Test the website data boundary without executing Hugo or CAD."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.site_build import _stage_current_inputs
from forge_dev_tools.pages.site_data import write_modeling_data


def test_exact_evidence_is_staged_as_data(tmp_path: Path) -> None:
    data = {
        "step": "step0097",
        "source_sha": "a" * 40,
        "qualification": "passed",
        "specifications": {"families": [{"key": "primitives3d/box"}]},
        "verification": {"tests": [{"id": "TEST-BOX", "cases": []}]},
    }
    write_modeling_data(tmp_path / "data", "dev", data)
    target = tmp_path / "data/forge/modeling/dev.json"
    assert json.loads(target.read_text()) == data
    assert not list(tmp_path.rglob("*.md"))
    write_modeling_data(tmp_path / "data", "dev", {})
    assert not target.exists()
    write_modeling_data(tmp_path / "data", "main", {})
    assert not (tmp_path / "data/forge/modeling/main.json").exists()
    with pytest.raises(ValueError, match="Unknown current modeling lane"):
        write_modeling_data(tmp_path / "data", "../history", data)


def test_authored_adapter_and_data_are_staged_for_current_only(tmp_path: Path) -> None:
    project = tmp_path / "project"
    authored = project / "content/_content.gotmpl"
    authored.parent.mkdir(parents=True)
    authored.write_text("authored adapter")
    write_modeling_data(
        tmp_path / "data", "candidate", {"specifications": {"schema": 1}}
    )
    _stage_current_inputs(project, tmp_path / "content", tmp_path / "data")
    assert (tmp_path / "content/_content.gotmpl").read_text() == "authored adapter"
    assert (project / "data/forge/modeling/candidate.json").is_file()
