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
    assert "github.event.workflow_run.path == '.github/workflows/ci.yml'" in guard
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
        "python -I modules/common/src/forge_dev_tools/source_setup.py modules/common",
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
        "preview",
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
    assert workflow["on"]["pull_request"]["branches"] == ["main", "dev"]
    jobs = workflow["jobs"]
    context = jobs["preview-context"]
    assert context["permissions"] == {
        "contents": "read",
        "actions": "read",
        "pull-requests": "read",
    }
    assert context["steps"][0]["with"]["ref"] == "${{ github.sha }}"
    assert context["steps"][1]["run"].endswith("pr_followup.py context")
    for name in (
        "verify-current-templates",
        "verify-publisher",
        "render-preview",
        "verify-workspace-browser",
    ):
        job = jobs[name]
        assert "preview-context" in job["needs"]
        assert job["steps"][0]["with"]["ref"] == (
            "${{ needs.preview-context.outputs.source || github.sha }}"
        )
    for name in ("publish-documents", "publish-lane", "publish-test"):
        assert "inputs.lane == 'preview'" not in jobs[name]["if"]
    render = jobs["render-preview"]
    proof = next(
        step
        for step in render["steps"]
        if step.get("name") == "Verify the target lane and candidate separately"
    )
    assert proof["env"]["BASE_LANE"] == (
        "${{ needs.preview-context.outputs.base_ref || github.event.pull_request.base.ref || 'dev' }}"
    )
    assert proof["run"] == "python -m forge_dev_tools.pages.preview_workflow target"
    assert render["permissions"] == {"contents": "read", "actions": "read"}
    assert not any("render-pages" in step.get("uses", "") for step in render["steps"])
    assert any(
        step.get("with", {}).get("name") == "candidate-specification-preview"
        for step in render["steps"]
    )
    publish = next(
        step
        for step in jobs["render-lane"]["steps"]
        if step.get("name") == "Render exactly this lane's own document projection"
    )
    assert publish["run"] == "python -m forge_dev_tools.pages.lane_workflow render"
    assert publish["env"]["DOC_SHA"] == "${{ needs.publish-documents.outputs.doc_sha }}"
    assert (
        "needs.preview-context.result == 'success'"
        in (jobs["verify-current-templates"]["if"])
    )
    assert not (WORKFLOWS / "agent-docs.yml").exists()
    template_steps = jobs["verify-current-templates"]["steps"]
    commands = "\n".join(step.get("run", "") for step in template_steps)
    assert (
        commands.count("python -m forge_dev_tools.pages.preview_workflow templates")
        == 1
    )
    assert (
        commands.count("python -m forge_dev_tools.pages.preview_workflow family") == 1
    )
    assert any(
        step.get("with", {}).get("name") == "agent-documentation"
        for step in template_steps
    )
    browser = jobs["verify-workspace-browser"]
    assert "needs.render-preview.result == 'success'" in browser["if"]
    assert browser["needs"] == ["preview-context", "render-preview"]
    composite = yaml.load(
        (WORKFLOWS.parent / "actions/render-pages/action.yml").read_text(),
        Loader=yaml.BaseLoader,
    )
    assert composite["inputs"]["current-only"]["default"] == "false"
    composite_steps = composite["runs"]["steps"]
    assert not any("setup-python" in step.get("uses", "") for step in composite_steps)
    assert [step["run"] for step in composite_steps if "run" in step] == [
        "python -m forge_dev_tools.pages.preview_workflow markdown",
        "python -m forge_dev_tools.pages.preview_workflow candidate",
        "python -m forge_dev_tools.pages.preview_workflow render",
    ]
    for step in (composite_steps[-3], composite_steps[-1]):
        assert step["env"]["CURRENT_ONLY"] == "${{ inputs.current-only }}"
    for job in (render, jobs["verify-current-templates"]):
        commands = [step["run"] for step in job["steps"] if "run" in step]
        assert sum("source_setup.py" in command for command in commands) == 1
        assert not any("pip install ./modules" in command for command in commands)
        assert all(len(command.splitlines()) == 1 for command in commands)


def test_permanent_current_scope_is_consistent_and_independent():
    workflow = _workflow("pages.yml")
    gate = workflow["env"]["CURRENT_ONLY"]
    assert "github.event_name == 'workflow_dispatch'" in gate
    assert gate == (
        "${{ github.event_name == 'workflow_dispatch' && "
        "(inputs.lane == 'main' || inputs.lane == 'dev') }}"
    )
    stages = {
        "generate-documents": "generate",
        "publish-documents": "publish-documents",
        "render-lane": "render",
        "publish-lane": "publish",
    }
    for name, operation in stages.items():
        steps = workflow["jobs"][name]["steps"]
        commands = [step for step in steps if "lane_workflow" in step.get("run", "")]
        assert len(commands) == 1
        assert commands[0]["run"] == (
            f"python -m forge_dev_tools.pages.lane_workflow {operation}"
        )
        assert commands[0]["env"]["LANE"] == "${{ inputs.lane }}"
    assert workflow["jobs"]["publish-documents"]["outputs"] == {
        "source_sha": "${{ steps.publish.outputs.source_sha }}",
        "doc_sha": "${{ steps.publish.outputs.doc_sha }}",
    }
    assert workflow["jobs"]["render-lane"]["outputs"] == {
        "expected-refs": "${{ steps.render.outputs.expected-refs }}",
        "scope": "${{ steps.render.outputs.scope }}",
    }
    publish = next(
        step
        for step in workflow["jobs"]["publish-lane"]["steps"]
        if "lane_workflow" in step.get("run", "")
    )
    assert publish["env"]["EXPECTED_REFS"] == (
        "${{ needs.render-lane.outputs.expected-refs }}"
    )
    assert publish["env"]["RENDER_SCOPE"] == "${{ needs.render-lane.outputs.scope }}"

    hosting = workflow["jobs"]["publish-lane"]["steps"][-1]
    assert hosting["run"] == "python modules/pages/src/forge_dev_tools/pages/hosting.py"
    assert hosting["env"]["GH_TOKEN"] == "${{ github.token }}"
    assert all(
        len(step["run"].splitlines()) == 1
        for job in workflow["jobs"].values()
        for step in job["steps"]
        if "run" in step
    )


def test_pages_source_tools_preserve_explicit_dependency_boundaries() -> None:
    jobs = _workflow("pages.yml")["jobs"]
    prefix = "python -I modules/common/src/forge_dev_tools/source_setup.py"
    full = (
        f'{prefix} --github-env "$GITHUB_ENV" '
        "modules/{common,verification,documentation,archive,pages}"
    )
    for name in (
        "verify-current-templates",
        "render-preview",
        "generate-documents",
        "publish-documents",
        "render-lane",
    ):
        commands = [s["run"] for s in jobs[name]["steps"] if "run" in s]
        assert commands.count(full) == 1
        assert not any("pip install ./modules" in command for command in commands)
    for name, test_extra in (("verify-publisher", " --test"), ("publish-lane", "")):
        steps = jobs[name]["steps"]
        commands = [s["run"] for s in steps if "run" in s]
        assert commands.count(f"{prefix}{test_extra} modules/common") == 1
        assert not any("pip install ./modules" in command for command in commands)
        roots = [
            step["env"]["PYTHONPATH"]
            for step in steps
            if "PYTHONPATH" in step.get("env", {})
        ]
        assert roots == ["modules/common/src:modules/pages/src"]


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
    # The independent receiver is staged before the old accepted route is removed.
    receiver = _workflow("archive.yml")["jobs"]["archive-accepted"]
    assert receiver["concurrency"] == {
        "group": "archive-steps",
        "cancel-in-progress": "false",
    }
    history_request = next(
        step
        for step in receiver["steps"]
        if "history append" in step.get("name", "")
    )
    assert history_request["if"] == "steps.archive.outputs.new_step != ''"
    assert history_request["env"]["STEP"] == "${{ steps.archive.outputs.new_step }}"
    assert history_request["run"].endswith("workflow.py history dev")
    assert receiver["steps"][-1]["if"] == "inputs.mode == 'automatic'"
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
    entry, identity, checkout = archive["steps"][:3]
    assert entry["with"]["path"] == "workflow-source"
    assert entry["with"]["persist-credentials"] == "false"
    assert set(entry["with"]["sparse-checkout"].split()) == {
        "modules/common",
        "modules/archive",
        "modules/ci/src",
    }
    assert identity["id"] == "identity"
    assert identity["env"] == {
        "MODE": "${{ inputs.mode }}",
        "MANUAL_SOURCE": "${{ inputs.source_sha }}",
        "MANUAL_EVIDENCE": "${{ inputs.evidence_sha }}",
        "AUTO_SOURCE": "${{ github.sha }}",
        "AUTO_EVIDENCE": "${{ needs.qualify-and-publish.outputs.evidence_sha }}",
    }
    assert identity["run"].endswith("archive_workflow.py identity")
    assert checkout["with"]["ref"] == "${{ steps.identity.outputs.source }}"
    assert checkout["with"]["path"] == "accepted-source"
    assert ci["publish-agent"]["needs"] == ["qualify-and-publish", "archive-accepted"]
    append = next(step for step in archive["steps"] if step.get("id") == "archive")
    assert append["env"] == {
        "SOURCE": "${{ steps.identity.outputs.source }}",
        "EVIDENCE": "${{ steps.identity.outputs.evidence }}",
        "MODE": "${{ inputs.mode }}",
    }
    assert append["run"].endswith("archive_workflow.py archive accepted-source")
    dispatch = archive["steps"][-1]
    assert dispatch["if"] == "steps.archive.outputs.new_step != ''"
    assert dispatch["env"]["STEP"] == "${{ steps.archive.outputs.new_step }}"
    assert dispatch["run"].endswith("workflow.py history dev")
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
    assert publish["run"] == "python -m forge_dev_tools.publish_evidence --integrated"
    assert stable["env"]["STEP"] == "${{ steps.publish.outputs.step }}"
    assert stable["run"].endswith("workflow.py history main")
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
