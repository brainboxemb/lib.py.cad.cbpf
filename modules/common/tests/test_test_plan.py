"""Verify the same plan identity for software and no-work results."""

import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.test_plan import no_work_plan, write_handoff, write_plan


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch):
    git(tmp_path, "init", "-q", "-b", "dev")
    git(tmp_path, "config", "user.name", "Test")
    git(tmp_path, "config", "user.email", "test@example.invalid")
    for value in ("one", "two"):
        (tmp_path / "README.md").write_text(value)
        git(tmp_path, "add", ".")
        git(tmp_path, "commit", "-qm", value)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GITHUB_RUN_ID", "123")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    monkeypatch.setenv("GITHUB_REF_NAME", "dev")
    monkeypatch.delenv("GITHUB_HEAD_REF", raising=False)
    return tmp_path


def test_permanent_no_work_plan_has_no_product_or_package_evidence(
    checkout: Path, monkeypatch
):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    plan = no_work_plan(checkout)
    assert plan["source_sha"] == git(checkout, "rev-parse", "HEAD")
    assert plan["base_sha"] == git(checkout, "rev-parse", "HEAD^1")
    assert plan["tree_sha"] == git(checkout, "rev-parse", "HEAD^{tree}")
    assert plan["ref"] == "dev"
    assert plan["head_repository"] == "owner/repo"
    assert plan["run_id"] == 123 and plan["run_attempt"] == 2
    assert plan["module_mode"] == "installed"
    assert not plan["steps"] and not plan["module_names"]
    assert not plan["module_static_names"] and not plan["pages_preview"]
    assert json.loads((checkout / "build/test-plan.json").read_text()) == plan
    assert [path.name for path in (checkout / "build").iterdir()] == ["test-plan.json"]
    with pytest.raises(ValueError, match="cannot replace source identity"):
        write_plan(checkout, plan["source_sha"], "dev", {"run_id": 456})


def test_draft_no_work_keeps_pr_head_base_and_draft(checkout: Path, monkeypatch):
    source = git(checkout, "rev-parse", "HEAD")
    base = git(checkout, "rev-parse", "HEAD^1")
    event = checkout / "event.json"
    event.write_text(
        json.dumps(
            {
                "number": 7,
                "pull_request": {
                    "draft": True,
                    "head": {
                        "sha": "a" * 40,
                        "repo": {"full_name": "contributor/repo"},
                    },
                    "base": {"sha": base},
                },
            }
        )
    )
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    monkeypatch.setenv("GITHUB_HEAD_REF", "issue/7")
    plan = no_work_plan(checkout)
    assert plan["source_sha"] == source
    assert plan["head_repository"] == "contributor/repo"
    assert plan["head_sha"] == "a" * 40
    assert plan["base_sha"] == base
    assert plan["pr"] == 7 and plan["draft"] is True
    assert plan["ref"] == "issue/7" and plan["module_mode"] == "source"


def test_handoff_exposes_exact_source_and_only_required_followup(
    checkout: Path, monkeypatch
):
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    output = checkout / "output"
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    plan = no_work_plan(checkout)
    write_handoff(checkout)
    assert output.read_text().splitlines() == [
        f"source={plan['source_sha']}",
        "followup=true",
    ]
    plan["module_mode"] = "source"
    (checkout / "build/test-plan.json").write_text(json.dumps(plan))
    output.unlink()
    write_handoff(checkout)
    assert output.read_text().splitlines()[-1] == "followup=false"
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "3")
    with pytest.raises(ValueError, match="attempt"):
        write_handoff(checkout)
