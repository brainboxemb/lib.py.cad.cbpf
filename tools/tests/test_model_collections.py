import json
import os
import subprocess
import sys

import pytest

from forge_dev_tools.model_collections import plan_models


@pytest.fixture
def owners(tmp_path):
    before, after = tmp_path / "step0001", tmp_path / "step0002"
    for owner in (before, after):
        (owner / "src/forge/frontend").mkdir(parents=True)
        (owner / "tests/backend").mkdir(parents=True)
        (owner / "runtime.yml").write_text("runtime: same\n")
        (owner / "pyproject.toml").write_text(
            f'[project]\nname = "{owner.name}"\nversion = "1"\n'
        )
        (owner / "src/forge/frontend/local.py").write_text("x = 1\n")
        for name in ("core", "edge", "heavy"):
            (owner / f"tests/backend/test_{name}.py").write_text(
                f"def test_{name}():\n    assert True\n"
            )
    (after / "model-collections.yml").write_text(
        "schema: 1\ncollections:\n"
        "  core: [test_core.py]\n  edges: [test_edge.py]\n"
        "  heavy: [test_heavy.py]\ndependencies:\n"
        "  src/forge/frontend/local.py: [edges]\n"
    )
    return before, after


def test_local_selection_and_escalation(tmp_path, owners, monkeypatch):
    _, after = owners
    monkeypatch.setattr(
        "forge_dev_tools.model_collections._isolated_pr", lambda *_: True
    )
    (after / "src/forge/frontend/local.py").write_text("x = 2\n")
    result = plan_models(tmp_path, after, ("edges",), "local")
    assert result.effective == ("core", "edges")
    assert plan_models(tmp_path, after, ("edges",), "local").effective
    (after / "src/forge/ir").mkdir()
    (after / "src/forge/ir/change.py").write_text("x = 2\n")
    result = plan_models(tmp_path, after, ("edges",), "local")
    assert result.effective == () and "Broad" in result.escalation
    with pytest.raises(ValueError, match="Unknown"):
        plan_models(tmp_path, after, ("unknown",), "local")


def test_plugin_records_selected_and_omitted(tmp_path, owners):
    _, after = owners
    evidence = tmp_path / "evidence"
    (evidence / "tests").mkdir(parents=True)
    env = {
        **os.environ,
        "FORGE_STEP": str(after),
        "FORGE_EVIDENCE": str(evidence),
        "FORGE_MODEL_PLAN": json.dumps(
            {
                "requested": ["edges"],
                "effective": ["core", "edges"],
                "reason": "local",
                "escalation": "",
            }
        ),
    }
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "forge_dev_tools.model_collections",
            str(after / "tests/backend"),
            "-q",
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((evidence / "tests/model-selection.json").read_text())
    assert len(report["collected"]) == 3
    assert len(report["selected"]) == 2
    assert len(report["omitted"]) == 1
    assert "test_heavy" in report["omitted"][0]
