import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from forge_dev_tools.layout import active_step_name
from forge_dev_tools.model_collections import load_config, plan_models
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import native_modules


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
        for name in ("core", "edge", "heavy", "smoke"):
            (owner / f"tests/backend/test_{name}.py").write_text(
                f"def test_{name}():\n    assert True\n"
            )
    (after / "model-collections.yml").write_text(
        "schema: 1\ncollections:\n"
        "  core: [test_core.py]\n  edges: [test_edge.py]\n"
        "  heavy: [test_heavy.py]\n  primary-smoke: [test_smoke.py]\ndependencies:\n"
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
    assert result.effective == ("core", "edges", "primary-smoke")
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
        "FORGE_NATIVE_SCOPE": "legacy",
        "FORGE_EVIDENCE": str(evidence),
        "FORGE_MODEL_PLAN": json.dumps(
            {
                "requested": ["edges"],
                "effective": ["core", "edges", "primary-smoke"],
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
    assert len(report["collected"]) == 4
    assert len(report["selected"]) == 3
    assert len(report["omitted"]) == 1
    assert "test_heavy" in report["omitted"][0]


@pytest.mark.parametrize("fails", [False, True])
def test_escalated_order_and_fail_fast(tmp_path, owners, fails):
    _, after = owners
    evidence = tmp_path / "evidence"
    (evidence / "tests").mkdir(parents=True)
    order = tmp_path / "order.txt"
    for name in ("core", "edge", "heavy", "smoke"):
        body = (
            f"def test_{name}():\n"
            f"    with open({str(order)!r}, 'a') as stream:\n"
            f"        stream.write({name!r} + '\\n')\n"
            f"    assert {not (fails and name == 'edge')}\n"
        )
        (after / f"tests/backend/test_{name}.py").write_text(body)
    env = {
        **os.environ,
        "FORGE_STEP": str(after),
        "FORGE_NATIVE_SCOPE": "legacy",
        "FORGE_EVIDENCE": str(evidence),
        "FORGE_MODEL_PLAN": json.dumps(
            {
                "requested": ["edges"],
                "effective": [],
                "reason": "shared change",
                "escalation": "Broad change",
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
            "-x",
        ],
        env=env,
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == int(fails), result.stdout + result.stderr
    report = json.loads((evidence / "tests/model-selection.json").read_text())
    assert len(report["selected"]) == len(report["collected"]) == 4
    assert not report["omitted"]
    assert len(report["stages"]["targeted"]) == 1
    assert len(report["stages"]["smoke"]) == 2
    assert len(report["stages"]["full"]) == 1
    expected = ["edge"] if fails else ["edge", "core", "smoke", "heavy"]
    assert order.read_text().splitlines() == expected


def test_explicit_draft_feedback_retains_targeted_scope_for_broad_change(
    tmp_path, owners, monkeypatch
):
    _, after = owners
    monkeypatch.setattr(
        "forge_dev_tools.model_collections._isolated_pr", lambda *_: False
    )
    (after / "src/forge/frontend/local.py").write_text("x = 2\n")
    (after / "src/forge/ir").mkdir()
    (after / "src/forge/ir/change.py").write_text("x = 2\n")
    conservative = plan_models(tmp_path, after, ("heavy",), "shared")
    assert not conservative.effective and not conservative.feedback_only
    feedback = plan_models(tmp_path, after, ("heavy",), "shared", feedback_only=True)
    assert feedback.effective == ("core", "edges", "heavy", "primary-smoke")
    assert feedback.feedback_only
    assert feedback.escalation.startswith("Full primary qualification required:")
    limited = plan_models(tmp_path, after, ("edges",), "shared", feedback_only=True)
    assert limited.effective == ("core", "edges", "primary-smoke")
    assert not plan_models(tmp_path, after, (), "").effective


@pytest.mark.parametrize(
    ("relative", "mutation"),
    [
        ("tests/conftest.py", "changed"),
        ("tests/integration/conftest.py", "added"),
        ("tests/tube_geometry.py", "deleted"),
        ("tests/fixtures/geometry.json", "changed"),
    ],
)
def test_layered_shared_support_changes_escalate(
    tmp_path, owners, monkeypatch, relative, mutation
):
    """Treat shared helpers outside native roots as selection dependencies."""
    before, after = owners
    for owner in (before, after):
        target = owner / "tests/integration/forge"
        target.parent.mkdir(parents=True)
        (owner / "tests/backend").rename(target)
        for folder in ("backend/solidcraft", "extended", "retired"):
            (owner / "tests/integration" / folder).mkdir(parents=True)
        (owner / "qualification.yml").write_text("schema: 2\n")
        support = owner / relative
        support.parent.mkdir(parents=True, exist_ok=True)
        support.write_text("unchanged")
    monkeypatch.setattr(
        "forge_dev_tools.model_collections._isolated_pr", lambda *_: True
    )
    (after / "src/forge/frontend/local.py").write_text("x = 2\n")

    assert plan_models(tmp_path, after, ("edges",), "local").effective
    if mutation == "added":
        (before / relative).unlink()
    elif mutation == "deleted":
        (after / relative).unlink()
    else:
        (after / relative).write_text("changed")

    result = plan_models(tmp_path, after, ("edges",), "support changed")

    assert not result.effective
    assert relative in result.escalation
    feedback = plan_models(
        tmp_path, after, ("edges",), "support changed", feedback_only=True
    )
    assert feedback.effective
    assert relative in feedback.escalation
    assert feedback.escalation.startswith("Full primary qualification required:")


def test_active_root_model_collections_cover_native_inventory():
    """Detect unmapped native modules before requesting a focused CAD run."""
    root = Path(__file__).resolve().parents[3]
    if active_step_name(root) is None:
        pytest.skip("Active-root collection check is not a historical gate")
    if not (root / "model-collections.yml").is_file():
        inventory = load_scope(root)
        assert inventory is not None
        assert set().union(*inventory.values()) == set(native_modules(root))
        return
    groups, dependencies = load_config(root)
    assert dependencies == {}, "Active-root dependency inference is not used"
    members = {module for group in groups.values() for module in group}
    expected = set(native_modules(root))
    assert members == expected, f"Unmapped model test modules: {members ^ expected}"


@pytest.mark.parametrize("feedback_only", [False, True])
def test_active_root_model_selection_does_not_infer_dependencies(
    tmp_path, monkeypatch, feedback_only
):
    """Preserve explicit feedback and conservative qualification on the active root."""
    root = tmp_path
    (root / "tests/backend").mkdir(parents=True)
    for name in ("core", "edges", "heavy", "smoke"):
        (root / f"tests/backend/test_{name}.py").touch()
    (root / "model-collections.yml").write_text(
        "schema: 1\ncollections:\n"
        "  core: [test_core.py]\n  edges: [test_edges.py]\n"
        "  heavy: [test_heavy.py]\n  primary-smoke: [test_smoke.py]\n"
        "dependencies: {}\n"
    )

    def unexpected(*args):
        pytest.fail("Active-root feedback must not infer snapshot dependencies")

    for name in ("_isolated_pr", "_changed_paths", "step_name"):
        monkeypatch.setattr(f"forge_dev_tools.model_collections.{name}", unexpected)
    plan = plan_models(root, root, ("edges",), "local", feedback_only=feedback_only)
    assert plan.requested == ("edges",)
    assert plan.reason == "local"
    assert plan.feedback_only is feedback_only
    assert plan.effective == (
        ("core", "edges", "primary-smoke") if feedback_only else ()
    )
    assert "active root" in plan.escalation
    assert not plan_models(root, root, (), "").effective
    with pytest.raises(ValueError, match="Unknown"):
        plan_models(root, root, ("unknown",), "local", feedback_only=feedback_only)
