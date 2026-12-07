"""Verify the checked-in event routing and publication trust boundary."""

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
    assert set(job) == {"runs-on", "timeout-minutes", "steps"}
    assert job["steps"] == [
        {
            "name": "Signal claim reconciliation",
            "run": 'echo "Reconcile the current shared PR claim on trusted main."',
        }
    ]


def test_claim_notification_wakes_only_the_existing_trusted_publisher() -> None:
    publisher = _workflow("pr-output.yml")
    assert set(publisher["on"]) == {
        "workflow_run",
        "workflow_dispatch",
    }
    assert publisher["on"]["workflow_run"] == {
        "workflows": ["Step qualification", "PR claim change"],
        "types": ["completed"],
    }
    assert publisher["permissions"] == {"contents": "read"}
    assert publisher["concurrency"]["group"] == "shared-pr-output"
    assert set(publisher["jobs"]) == {"publish"}
    job = publisher["jobs"]["publish"]
    assert job["if"] == (
        "github.event_name != 'workflow_run' || "
        "github.event.workflow_run.event == 'pull_request' || "
        "(github.event.workflow_run.name == 'Step qualification' && "
        "github.event.workflow_run.conclusion == 'success' && "
        "(github.event.workflow_run.event == 'push' || "
        "github.event.workflow_run.event == 'workflow_dispatch') && "
        "(github.event.workflow_run.head_branch == 'main' || "
        "github.event.workflow_run.head_branch == 'dev') && "
        "github.event.workflow_run.head_repository.full_name == github.repository)"
    )
    assert job["permissions"] == {
        "contents": "write",
        "actions": "write",
        "pull-requests": "read",
    }
    steps = job["steps"]
    assert steps[0]["uses"].startswith("actions/checkout@")
    assert steps[0]["with"]["ref"] == "main"
    assert [step["run"] for step in steps if "run" in step] == [
        "python -m pip install ./modules/{common,verification,documentation,archive,pages}",
        "python -m forge_dev_tools.pr_output",
        'gh workflow run pages.yml --ref main --repo "$GITHUB_REPOSITORY" -f lane=test',
    ]
    assert all(
        step.get("uses", "").split("@")[0]
        in {"", "actions/checkout", "actions/setup-python"}
        for step in steps
    )
    # No notifier artifact, claimed PR SHA or event-provided command is used
    # to determine what the privileged publisher executes or publishes.
    assert "steps.claim.outputs.changed" in steps[-1]["if"]


def test_publication_workflow_runs_lane_tools_without_write_authority():
    workflow = _workflow("pages.yml")
    assert workflow["on"]["workflow_dispatch"]["inputs"]["lane"]["options"] == [
        "main",
        "dev",
        "test",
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
    assert "inputs.lane != 'test'" in gate
    assert gate == (
        "${{ github.event_name == 'workflow_dispatch' && inputs.lane != 'test' }}"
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
    assert set(history["on"]) == {
        "pull_request",
        "workflow_dispatch",
        "workflow_call",
    }
    assert history["on"]["workflow_call"]["inputs"] == {
        name: {"required": "true", "type": "string"}
        for name in ("mode", "source_sha", "evidence_sha")
    }
    assert history["on"]["workflow_dispatch"]["inputs"]["mode"]["options"] == [
        "append",
        "bootstrap",
        "validate",
        "archive",
    ]
    assert history["permissions"] == {"contents": "read"}
    concurrency = history["concurrency"]
    assert concurrency["cancel-in-progress"] == (
        "${{ github.event_name == 'pull_request' }}"
    )
    assert "history-qualification-{0}" in concurrency["group"]
    assert "history-manual-validation-{0}" in concurrency["group"]
    assert "inputs.mode == 'archive' && 'archive-steps'" in concurrency["group"]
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
    archive = jobs["archive"]
    assert archive["if"] == (
        "inputs.mode == 'archive' && github.ref_name == 'dev' && "
        "(github.event_name == 'workflow_dispatch' || github.event_name == 'push')"
    )
    assert archive["permissions"] == {"contents": "write", "actions": "write"}
    assert archive["steps"][1]["with"]["ref"] == "${{ inputs.source_sha }}"
    assert archive["steps"][0]["env"] == {
        "SOURCE": "${{ inputs.source_sha }}",
        "EVIDENCE": "${{ inputs.evidence_sha }}",
    }
    dispatch = archive["steps"][-1]
    assert dispatch["if"] == "steps.archive.outputs.new_step != ''"
    assert "gh workflow run history.yml --ref main" in dispatch["run"]
    assert "-f lane=dev" in dispatch["run"]
    assert "git ls-remote --refs origin" in archive["steps"][-2]["run"]
    ci = _workflow("ci.yml")["jobs"]
    caller = ci["archive-accepted"]
    assert caller["permissions"] == {"contents": "write", "actions": "write"}
    assert caller["needs"] == "qualify-and-publish"
    assert caller["uses"] == "./.github/workflows/history.yml"
    assert caller["with"] == {
        "mode": "archive",
        "source_sha": "${{ github.sha }}",
        "evidence_sha": "${{ needs.qualify-and-publish.outputs.evidence_sha }}",
    }
    assert ci["publish-agent"]["needs"] == ["qualify-and-publish", "archive-accepted"]
    stable = next(
        step
        for step in ci["qualify-and-publish"]["steps"]
        if "stable history" in step.get("name", "")
    )
    assert stable["if"] == (
        "github.ref_name == 'main' && steps.publish.outputs.evidence_sha != ''"
    )
    assert 'if [[ "$step" == "$previous" ]]' in stable["run"]
    assert "-f lane=main" in stable["run"]
    assert "history" not in str(ci["request-dev-pages"]["needs"])


def test_test_lane_publication_accepts_skipped_document_ancestors():
    jobs = _workflow("pages.yml")["jobs"]
    render = jobs["render-lane"]
    publish = jobs["publish-lane"]
    assert render["if"].startswith("always() && ")
    assert "inputs.lane == 'test'" in render["if"]
    assert publish["needs"] == ["verify-publisher", "render-lane"]
    assert publish["if"] == (
        "always() && github.event_name == 'workflow_dispatch' && "
        "github.ref_name == 'main' && "
        "needs.verify-publisher.result == 'success' && "
        "needs.render-lane.result == 'success'"
    )
