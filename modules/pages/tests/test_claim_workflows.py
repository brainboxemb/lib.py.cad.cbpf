"""Verify the checked-in event routing and publication trust boundary."""

import os
import subprocess
from pathlib import Path

import yaml

WORKFLOWS = Path(__file__).resolve().parents[3] / ".github/workflows"


def _workflow(name: str) -> dict:
    # BaseLoader keeps the GitHub Actions key "on" as a string.
    return yaml.load((WORKFLOWS / name).read_text(), Loader=yaml.BaseLoader)


def test_claim_notification_has_no_publication_authority() -> None:
    signal = _workflow("pr-claim-change.yml")
    assert signal["name"] == "PR claim change"
    assert signal["on"] == {
        "pull_request": {
            "branches": ["main", "dev"],
            "types": ["labeled", "unlabeled", "closed", "reopened", "synchronize"],
        }
    }
    assert signal["permissions"] == {}
    assert set(signal["jobs"]) == {"notify"}
    job = signal["jobs"]["notify"]
    assert set(job) == {"if", "runs-on", "timeout-minutes", "steps"}
    assert "github.event.label.name == 'pr-output'" in job["if"]
    assert "github.event.pull_request.labels.*.name" in job["if"]
    assert job["steps"] == [
        {
            "name": "Signal claim reconciliation",
            "run": 'echo "Reconcile the current shared PR claim on trusted main."',
        }
    ]


def test_claim_notification_wakes_only_the_existing_trusted_publisher() -> None:
    publisher = _workflow("pages.yml")
    assert set(publisher["on"]) == {
        "pull_request",
        "workflow_run",
        "workflow_dispatch",
    }
    assert publisher["on"]["workflow_run"] == {
        "workflows": ["Step qualification", "PR claim change"],
        "types": ["completed"],
    }
    assert publisher["permissions"] == {"contents": "read"}
    assert "'shared-pr-output'" in publisher["concurrency"]["group"]
    assert "format('pages-{0}'" in publisher["concurrency"]["group"]
    assert not (WORKFLOWS / "pr-output.yml").exists()
    job = publisher["jobs"]["reconcile-test-claim"]
    guard = " ".join(job["if"].split())
    assert guard.startswith("github.ref_name == 'main' && ")
    assert (
        "github.event_name == 'workflow_dispatch' && inputs.lane == 'claim'"
    ) in guard
    assert "github.event_name == 'workflow_run'" in guard
    assert (
        "github.event.workflow_run.name == 'PR claim change' && "
        "github.event.workflow_run.event == 'pull_request' && "
        "github.event.workflow_run.conclusion == 'success'"
    ) in guard
    assert "github.event.workflow_run.name == 'Step qualification'" in guard
    assert (
        "github.event.workflow_run.head_repository.full_name == github.repository"
    ) in guard
    assert guard.count("(") == guard.count(")")
    assert "inputs.lane != 'claim'" in publisher["jobs"]["verify-publisher"]["if"]
    assert job["permissions"] == {
        "contents": "read",
        "actions": "write",
        "pull-requests": "read",
    }
    steps = job["steps"]
    trusted, notification, publisher_checkout = steps[:3]
    assert trusted["uses"].startswith("actions/checkout@")
    assert trusted["if"] == notification["if"]
    assert trusted["with"]["ref"] == "${{ github.sha }}"
    assert trusted["with"]["path"] == "notification-source"
    assert trusted["with"]["persist-credentials"] == "false"
    assert trusted["with"]["sparse-checkout"] == (
        "modules/pages/src/forge_dev_tools/pages/claim_notification.py"
    )
    assert notification["id"] == "notification"
    assert "github.event.workflow_run.name == 'PR claim change'" in notification["if"]
    assert notification["run"] == (
        "python3 notification-source/modules/pages/src/forge_dev_tools/pages/"
        "claim_notification.py"
    )
    assert notification["env"]["RUN_ID"] == "${{ github.event.workflow_run.id }}"
    assert notification["env"]["ATTEMPT"] == (
        "${{ github.event.workflow_run.run_attempt }}"
    )
    assert publisher_checkout["uses"].startswith("actions/checkout@")
    assert publisher_checkout["with"]["ref"] == "${{ github.sha }}"
    assert publisher_checkout["with"]["persist-credentials"] == "false"
    assert publisher_checkout["with"]["path"] == "publisher-source"
    assert all(
        "steps.notification.outputs.reconcile != 'false'" in step["if"]
        for step in steps[2:]
    )
    assert [step["run"] for step in steps[2:] if "run" in step] == [
        "python -m pip install ./modules/common",
        "python -m forge_dev_tools.pages.test_lane wake",
        'gh workflow run pages.yml --ref main --repo "$GITHUB_REPOSITORY" -f lane=test',
    ]
    assert all(
        step["working-directory"] == "publisher-source"
        for step in steps[2:]
        if "run" in step
    )
    assert all(
        step.get("uses", "").split("@")[0]
        in {"", "actions/checkout", "actions/setup-python"}
        for step in steps
    )
    # No notifier artifact, claimed PR SHA or event-provided command is used
    # to determine what the privileged publisher executes or publishes.
    assert "steps.claim.outputs.refresh" in steps[-1]["if"]


def test_publication_workflow_runs_lane_tools_without_write_authority():
    workflow = _workflow("pages.yml")
    assert workflow["on"]["workflow_dispatch"]["inputs"]["lane"]["options"] == [
        "main",
        "dev",
        "test",
        "claim",
    ]
    jobs = workflow["jobs"]
    for name in ("generate-documents", "render-lane"):
        assert jobs[name]["permissions"] == {"contents": "read"}
        assert jobs[name]["steps"][0]["with"]["persist-credentials"] == "false"
    for name in ("publish-documents", "publish-lane"):
        assert jobs[name]["permissions"]["contents"] == "write"
        assert jobs[name]["steps"][0]["with"]["ref"] == "${{ github.sha }}"
        assert "github.ref_name == 'main'" in jobs[name]["if"]
    assert "refresh-documents" not in jobs
    assert "refresh-test" not in jobs


def test_pages_prs_keep_current_checks_without_history():
    workflow = _workflow("pages.yml")
    assert workflow["on"]["pull_request"]["types"] == [
        "opened",
        "synchronize",
        "reopened",
        "ready_for_review",
    ]
    jobs = workflow["jobs"]
    render = jobs["render-preview"]
    action = next(
        step for step in render["steps"] if "render-pages" in step.get("uses", "")
    )
    assert action["with"]["current-only"] == "true"
    fetch = next(
        step
        for step in render["steps"]
        if step.get("name") == "Fetch exact preview inputs"
    )
    assert "--current-only" in fetch["run"]
    proof = next(
        step
        for step in render["steps"]
        if step.get("name") == "Verify actual lane-local rendering"
    )
    assert proof["if"] == "!github.event.pull_request.draft"
    assert '--lane "$lane" --current-only' in proof["run"]
    assert "history-content" not in proof["run"]
    publish = next(
        step
        for step in jobs["render-lane"]["steps"]
        if step.get("name") == "Render exactly this lane's own document projection"
    )
    assert 'if [[ "$CURRENT_ONLY" == true ]]' in publish["run"]
    assert '--lane "$LANE" "${scope[@]}"' in publish["run"]
    assert (
        jobs["verify-current-templates"]["if"] == "github.event_name == 'pull_request'"
    )
    assert not (WORKFLOWS / "agent-docs.yml").exists()
    template_steps = jobs["verify-current-templates"]["steps"]
    commands = "\n".join(step.get("run", "") for step in template_steps)
    assert commands.count("--agent-out build/agent") == 1
    assert any(
        step.get("with", {}).get("name") == "agent-documentation"
        for step in template_steps
    )
    browser = jobs["verify-workspace-browser"]
    assert browser["if"] == "github.event_name == 'pull_request'"
    assert browser["needs"] == "render-preview"
    composite = yaml.load(
        (WORKFLOWS.parent / "actions/render-pages/action.yml").read_text(),
        Loader=yaml.BaseLoader,
    )
    assert composite["inputs"]["current-only"]["default"] == "false"
    commands = "\n".join(step.get("run", "") for step in composite["runs"]["steps"])
    assert commands.count("args=(--current-only)") == 2
    assert "forge_dev_tools.pages.chapter_audit" in commands


def test_permanent_current_scope_is_consistent_and_independent():
    workflow = _workflow("pages.yml")
    gate = workflow["env"]["CURRENT_ONLY"]
    assert "github.event_name == 'workflow_dispatch'" in gate
    assert gate == (
        "${{ github.event_name == 'workflow_dispatch' && "
        "(inputs.lane == 'main' || inputs.lane == 'dev') }}"
    )
    stages = {
        "generate-documents": ("prepare_checkout", "doc_projection"),
        "publish-documents": ("doc_publish",),
        "render-lane": ("doc_compose", "site_build"),
        "publish-lane": ("pages.publish",),
    }
    for name, commands in stages.items():
        steps = workflow["jobs"][name]["steps"]
        scoped = [
            step["run"]
            for step in steps
            if "scope=(--current-only)" in step.get("run", "")
        ]
        assert len(scoped) == 1
        if name == "publish-lane":
            assert 'case "$RENDER_SCOPE" in' in scoped[0]
            assert 'test -f "$RUNNER_TEMP/lane-site/history/index.html"' in scoped[0]
            assert "needs.render-lane.outputs.scope" in str(steps)
        else:
            assert 'if [[ "$CURRENT_ONLY" == true ]]' in scoped[0]
        assert all(command in scoped[0] for command in commands)
        assert scoped[0].count('"${scope[@]}"') == len(commands)


def test_history_is_independently_dispatched_from_new_acceptance():
    history = _workflow("history.yml")
    assert set(history["on"]) == {"pull_request", "workflow_dispatch"}
    assert history["on"]["workflow_dispatch"]["inputs"]["mode"]["options"] == [
        "append",
        "bootstrap",
        "validate",
    ]
    assert history["permissions"] == {"contents": "read"}
    concurrency = history["concurrency"]
    assert concurrency["cancel-in-progress"] == (
        "${{ github.event_name == 'pull_request' }}"
    )
    assert "history-qualification-{0}" in concurrency["group"]
    assert "history-manual-validation-{0}" in concurrency["group"]
    assert "format('history-{0}', inputs.lane)" in concurrency["group"]
    jobs = history["jobs"]
    assert jobs["prepare"]["permissions"] == {"contents": "read"}
    assert jobs["prepare"]["steps"][0]["with"]["persist-credentials"] == "false"
    assert jobs["publish"]["needs"] == "prepare"
    for name in ("prepare", "publish", "bootstrap"):
        job = jobs[name]
        mode = "bootstrap" if name == "bootstrap" else "append"
        assert job["if"] == (
            "github.event_name == 'workflow_dispatch' && "
            f"github.ref_name == 'main' && inputs.mode == '{mode}'"
        )
        assert job["steps"][0]["with"]["ref"] == "${{ github.sha }}"
    validation = jobs["verify-history"]
    assert validation["if"] == (
        "github.event_name == 'pull_request' || "
        "(github.event_name == 'workflow_dispatch' && inputs.mode == 'validate')"
    )
    assert validation["permissions"] == {"contents": "read"}
    assert validation["steps"][0]["with"]["persist-credentials"] == "false"
    assert "needs" not in validation
    assert not (WORKFLOWS / "history-validation.yml").exists()
    assert not (WORKFLOWS / "archive.yml").exists()
    workflow = _workflow("ci.yml")
    ci = workflow["jobs"]
    archive = ci["archive-accepted"]
    assert archive["needs"] == "qualify-and-publish"
    assert archive["permissions"] == {"contents": "write", "actions": "write"}
    assert archive["concurrency"] == {
        "group": "archive-steps",
        "cancel-in-progress": "false",
    }
    guard = " ".join(archive["if"].split())
    assert guard.startswith("always() && github.ref_name == 'dev' && ")
    assert "needs.qualify-and-publish.result == 'success'" in guard
    assert "needs.qualify-and-publish.outputs.accept_step == 'true'" in guard
    assert (
        "github.event_name == 'workflow_dispatch' && inputs.mode == 'archive'" in guard
    )
    assert "inputs.mode != 'archive'" in ci["qualify-read-only"]["if"]
    assert "inputs.mode == 'qualification'" in ci["qualify-and-publish"]["if"]
    assert archive["steps"][1]["with"]["ref"] == (
        "${{ steps.identity.outputs.source }}"
    )
    assert archive["steps"][0]["id"] == "identity"
    assert 'SOURCE="$MANUAL_SOURCE"' in archive["steps"][0]["run"]
    assert 'EVIDENCE="$MANUAL_EVIDENCE"' in archive["steps"][0]["run"]
    assert 'SOURCE="$AUTO_SOURCE"' in archive["steps"][0]["run"]
    assert 'EVIDENCE="$AUTO_EVIDENCE"' in archive["steps"][0]["run"]
    assert ci["publish-agent"]["needs"] == ["qualify-and-publish", "archive-accepted"]
    dispatch = archive["steps"][-1]
    assert dispatch["if"] == "steps.archive.outputs.new_step != ''"
    assert "gh workflow run history.yml --ref main" in dispatch["run"]
    assert "-f lane=dev" in dispatch["run"]
    assert "git ls-remote --refs origin" in archive["steps"][-2]["run"]
    stable = next(
        step
        for step in ci["qualify-and-publish"]["steps"]
        if "stable history" in step.get("name", "")
    )
    assert stable["if"] == (
        "github.ref_name == 'main' && steps.publish.outputs.accept_step == 'true' "
        "&& steps.publish.outputs.evidence_sha != ''"
    )
    publish = next(
        step
        for step in ci["qualify-and-publish"]["steps"]
        if step.get("id") == "publish"
    )
    assert 'revision_step(root, "HEAD^1")' in publish["run"]
    assert "current != previous" in publish["run"]
    assert 'if [[ "$accept_step" == true ]]' in publish["run"]
    assert "-f lane=main" in stable["run"]
    assert "history" not in str(ci["request-dev-pages"]["needs"])


def test_test_lane_uses_exact_candidate_in_read_only_job() -> None:
    jobs = _workflow("pages.yml")["jobs"]
    prepare = jobs["prepare-test"]
    render = jobs["render-test"]
    publish = jobs["publish-test"]
    assert prepare["permissions"] == {
        "contents": "read",
        "actions": "read",
        "pull-requests": "read",
    }
    assert prepare["steps"][0]["with"]["ref"] == "${{ github.sha }}"
    assert prepare["outputs"] == {
        "renderer_sha": "${{ steps.prepare.outputs.renderer_sha }}",
        "context_sha256": "${{ steps.prepare.outputs.context_sha256 }}",
    }
    assert render["needs"] == "prepare-test"
    assert render["permissions"] == {"contents": "read"}
    trusted, candidate = render["steps"][:2]
    assert trusted["with"]["ref"] == "${{ github.sha }}"
    assert candidate["with"]["ref"] == "${{ needs.prepare-test.outputs.renderer_sha }}"
    assert all(
        step["with"]["persist-credentials"] == "false" for step in (trusted, candidate)
    )
    assert trusted["with"]["path"] != candidate["with"]["path"]
    assert not any("GH_TOKEN" in step.get("env", {}) for step in render["steps"])
    assert publish["needs"] == ["verify-publisher", "prepare-test", "render-test"]
    assert publish["permissions"] == {
        "contents": "write",
        "pages": "write",
        "pull-requests": "read",
    }
    assert publish["steps"][0]["with"]["ref"] == "${{ github.sha }}"
    assert [
        step["with"]["name"]
        for step in publish["steps"]
        if step.get("uses", "").startswith("actions/download-artifact@")
    ] == ["test-preparation", "test-documents", "lane-site"]
    assert not any("candidate-source" in str(step) for step in publish["steps"])
    for job in (render, publish):
        step = next(
            s for s in job["steps"] if "TEST_CONTEXT_SHA256" in s.get("env", {})
        )
        assert step["env"]["TEST_CONTEXT_SHA256"] == (
            "${{ needs.prepare-test.outputs.context_sha256 }}"
        )
    for name in ("prepare-test", "render-test", "publish-test"):
        assert "github.ref_name == 'main'" in jobs[name]["if"]
        assert "inputs.lane == 'test'" in jobs[name]["if"]
    for name in ("render-lane", "publish-lane"):
        assert "inputs.lane == 'test'" not in jobs[name]["if"]
        assert "inputs.lane == 'dev'" in jobs[name]["if"]


def test_history_publish_does_not_dispatch_another_workflow():
    jobs = _workflow("history.yml")["jobs"]
    assert jobs["publish"]["permissions"] == {
        "contents": "write",
        "pages": "write",
    }
    assert not any(
        "gh workflow run" in step.get("run", "") for step in jobs["publish"]["steps"]
    )


def test_owner_archive_command_requires_exact_immutable_pair(tmp_path):
    job = _workflow("merge-policy.yml")["jobs"]["dispatch"]
    assert "github.actor == github.repository_owner" in job["if"]
    assert job["permissions"] == {"actions": "write"}
    script = job["steps"][0]["run"]
    gh = tmp_path / "gh"
    gh.write_text('#!/bin/sh\nprintf "%s\\n" "$@" > "$RECORDED"\n')
    gh.chmod(0o755)
    recorded = tmp_path / "args"
    env = {
        **os.environ,
        "PATH": f"{tmp_path}:{os.environ['PATH']}",
        "GITHUB_REPOSITORY": "owner/repo",
        "GITHUB_STEP_SUMMARY": str(tmp_path / "summary"),
        "RECORDED": str(recorded),
    }
    source, evidence = "a" * 40, "b" * 40
    valid = f"/build dev archive {source} {evidence}"
    subprocess.run(["bash", "-c", script], env={**env, "REQUEST": valid}, check=True)
    assert recorded.read_text().splitlines() == [
        "workflow",
        "run",
        "ci.yml",
        "--repo",
        "owner/repo",
        "--ref",
        "dev",
        "-f",
        "mode=archive",
        "-f",
        f"source_sha={source}",
        "-f",
        f"evidence_sha={evidence}",
    ]
    recorded.unlink()
    for invalid in (valid.replace("dev", "main"), valid + "; echo bad", valid[:-1]):
        result = subprocess.run(
            ["bash", "-c", script], env={**env, "REQUEST": invalid}, check=False
        )
        assert result.returncode != 0
        assert not recorded.exists()
