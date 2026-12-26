"""Check the read-only workflow's scope, fallback and retained reader proofs."""

import json
import subprocess
from pathlib import Path
from unittest.mock import Mock, call

import pytest

from forge_dev_tools.pages.workflow import preview as workflow

REPO = "owner/repository"
CANDIDATE = "candidate-specification-preview"


@pytest.mark.parametrize("current_only", [True, False])
def test_markdown_preserves_selected_history_scope(tmp_path, monkeypatch, current_only):
    source = Mock()
    generator = Mock()
    monkeypatch.setattr(workflow, "GitSource", source)
    monkeypatch.setattr(workflow, "SiteGenerator", generator)
    workflow.generate_markdown(tmp_path, REPO, current_only=current_only)
    source.assert_called_once_with(tmp_path)
    generator.assert_called_once_with(source.return_value, REPO)
    build = tmp_path / "build/site"
    generator.return_value.generate.assert_called_once_with(
        build / "content",
        build / "history-content",
        data_root=build / "data",
        include_history=not current_only,
    )


@pytest.mark.parametrize(
    "outcome", ["exact", "lookup", "missing", "download", "oserror"]
)
def test_candidate_lookup_falls_back_without_inventing_evidence(
    tmp_path, monkeypatch, outcome
):
    (tmp_path / "docs/dhf/specifications").mkdir(parents=True)
    monkeypatch.setenv("RUNNER_TEMP", str(tmp_path / "temp"))
    monkeypatch.setenv("PR_HEAD_SHA", "a" * 40)
    monkeypatch.delenv("PARENT_RUN", raising=False)
    monkeypatch.setattr(workflow, "step_name", lambda root: "step0133")
    result = subprocess.CompletedProcess(["gh"], 0, stdout="123\n")
    download = subprocess.CompletedProcess(["gh"], 0)
    if outcome == "lookup":
        result.returncode = 1
    elif outcome == "missing":
        result.stdout = ""
    elif outcome == "download":
        download.returncode = 1
    run = Mock(side_effect=[result, download])
    if outcome == "oserror":
        run.side_effect = OSError("gh unavailable")
    monkeypatch.setattr(workflow.subprocess, "run", run)
    metadata = Mock(
        return_value=json.dumps(
            {
                "id": 123,
                "run_attempt": 1,
                "path": ".github/workflows/ci.yml",
                "head_sha": "a" * 40,
                "head_repository": {"full_name": REPO},
                "event": "pull_request",
                "status": "completed",
            }
        )
    )
    monkeypatch.setattr(workflow.subprocess, "check_output", metadata)
    preview = Mock()
    monkeypatch.setattr(workflow, "_specification", preview)

    workflow.generate_candidate(tmp_path, REPO)

    build = tmp_path / "build/site"
    expected = [
        tmp_path,
        REPO,
        build / "content" / CANDIDATE,
        "--data-out",
        str(build / "data"),
    ]
    if outcome == "exact":
        expected.extend(
            (
                "--evidence",
                str(tmp_path / "temp/forge-specification-preview-evidence/step0133"),
                "--run-id",
                "123",
            )
        )
    preview.assert_called_once_with(*expected)
    command = run.call_args_list[0].args[0]
    assert command[command.index("--commit") + 1] == "a" * 40
    assert command[command.index("--workflow") + 1] == "ci.yml"
    if outcome in {"exact", "download"}:
        metadata.assert_called_once_with(
            ["gh", "api", f"repos/{REPO}/actions/runs/123"], cwd=tmp_path, text=True
        )
    else:
        metadata.assert_not_called()


def test_no_specifications_skips_candidate_lookup(tmp_path, monkeypatch):
    run = Mock()
    monkeypatch.setattr(workflow.subprocess, "run", run)
    workflow.generate_candidate(tmp_path, REPO)
    run.assert_not_called()


def test_template_proof_retains_agent_bundle_and_reader_markers(tmp_path, monkeypatch):
    build = tmp_path / "build/site"
    fixture = tmp_path / "modules/pages/tests/fixtures/current-content"
    _write(fixture / "_index.md", "Fixture")
    candidate = build / "public" / CANDIDATE
    _write(candidate / "specifications/solid-modeling/index.html", "Chapter")
    _write(
        candidate / "developer/topics/primitives3d-box/index.html",
        "SPEC-BOX-DIMENSIONS",
    )
    _write(candidate / "developer/tests/index.html", "TEST-BOX-NATIVE-GEOMETRY")
    _write(candidate / "developer/index.html", "CI architecture")
    for key, text in (
        (
            "architecture",
            'Source layout and ownership <a href="../software/">Software</a> '
            '<a href="../workflow/#continuous-integration-ci">CI</a>',
        ),
        ("software", "Package boundaries"),
        ("workflow", "CI implementation and ownership"),
        ("documentation", "Documentation source ownership"),
        ("testing", "Test boundaries"),
        ("traceability", "Authorities and relationships"),
    ):
        _write(candidate / f"developer/guides/{key}/index.html", text)
    preview, render, chapters, links = Mock(), Mock(), Mock(), Mock()
    monkeypatch.setattr(workflow, "_specification", preview)
    monkeypatch.setattr(workflow, "render", render)
    monkeypatch.setattr(workflow, "_audit_chapters", chapters)
    monkeypatch.setattr(workflow, "_audit_links", links)
    workflow.verify_templates(tmp_path, REPO)
    assert (build / "content/_index.md").read_text() == "Fixture"
    preview.assert_called_once_with(
        tmp_path,
        REPO,
        build / "content" / CANDIDATE,
        "--data-out",
        str(build / "data"),
        "--developer-preview",
        "--agent-out",
        str(tmp_path / "build/agent"),
    )
    render.assert_called_once_with(tmp_path / "site", build, current_only=True)
    chapters.assert_called_once_with(tmp_path, build, REPO)
    assert links.call_args_list == [
        call(build, REPO, f"{CANDIDATE}/developer"),
        call(build, REPO, f"{CANDIDATE}/specifications"),
    ]
    _write(candidate / "developer/tests/index.html", "Missing verification identity")
    with pytest.raises(ValueError, match="TEST-BOX-NATIVE-GEOMETRY"):
        workflow.verify_templates(tmp_path, REPO)
    _write(candidate / "developer/tests/index.html", "TEST-BOX-NATIVE-GEOMETRY")
    _write(candidate / "developer/guides/software/index.html", "Missing architecture")
    with pytest.raises(ValueError, match="Package boundaries"):
        workflow.verify_templates(tmp_path, REPO)


def test_family_comparison_uses_same_source_and_all_keys(tmp_path, monkeypatch):
    build = tmp_path / "build/site"
    reference = tmp_path / "build/family-reference"
    _write(
        tmp_path / "modules/pages/tests/fixtures/current-content/_index.md", "Fixture"
    )
    _write(
        build / "data/forge/modeling/candidate.json",
        json.dumps({"specifications": {"families": [{"key": "primitives3d/box"}]}}),
    )
    preview, render, compare = Mock(), Mock(), Mock(return_value=[])
    monkeypatch.setattr(workflow, "_specification", preview)
    monkeypatch.setattr(workflow, "render", render)
    monkeypatch.setattr(workflow, "compare_families", compare)
    workflow.verify_family_compatibility(tmp_path, REPO)
    preview.assert_called_once_with(tmp_path, REPO, reference / "content" / CANDIDATE)
    render.assert_called_once_with(tmp_path / "site", reference, current_only=True)
    compare.assert_called_once_with(
        reference / "public" / CANDIDATE / "specifications",
        build / "public" / CANDIDATE / "specifications",
        ["primitives3d/box"],
    )
    compare.return_value = ["Missing family content"]
    with pytest.raises(ValueError, match="Missing family content"):
        workflow.verify_family_compatibility(tmp_path, REPO)


def test_render_keeps_current_reader_checks(tmp_path, monkeypatch):
    build = tmp_path / "build/site"
    public = build / "public"
    _write(public / "index.html", "Main")
    _write(public / "dev/index.html", "Development")
    _write(public / "pr/index.html", "Test")
    _write(build / "content" / CANDIDATE / "_index.md", "Candidate")
    candidate = public / CANDIDATE
    _write(candidate / "specifications/index.html", "Specifications")
    _write(candidate / "index.html", 'href="modeling-guide/"')
    _write(candidate / "modeling-guide/index.html", 'class="forge-route"')
    box = candidate / "specifications/primitives3d/box/index.html"
    _write(box, "SPEC-BOX-GEOMETRY VER-BOX-NATIVE-GEOMETRY TEST-BOX-NATIVE-GEOMETRY")
    render, chapters, links = Mock(), Mock(), Mock()
    monkeypatch.setattr(workflow, "render", render)
    monkeypatch.setattr(workflow, "_audit_chapters", chapters)
    monkeypatch.setattr(workflow, "_audit_links", links)
    workflow.render_preview(tmp_path, REPO, current_only=True)
    render.assert_called_once_with(
        tmp_path / "site", build, repo=tmp_path, current_only=True
    )
    chapters.assert_called_once_with(tmp_path, build, REPO)
    assert links.call_args_list == [
        call(build, REPO, f"{CANDIDATE}/specifications"),
        call(build, REPO, f"{CANDIDATE}/modeling-guide"),
    ]
    _write(box, "SPEC-BOX-GEOMETRY")
    with pytest.raises(ValueError, match="VER-BOX-NATIVE-GEOMETRY"):
        workflow.render_preview(tmp_path, REPO, current_only=True)


def test_lane_proof_keeps_each_lane_separate_and_retains_browser_assets(
    tmp_path, monkeypatch
):
    build = tmp_path / "build/site"
    content = build / "content"
    _write(content / "_index.md", "Main")
    for lane in ("dev", "pr", CANDIDATE):
        _write(content / lane / "_index.md", lane)
    for lane in ("main", "dev", "candidate"):
        for family in ("modeling", "developer"):
            _write(build / "data/forge" / family / f"{lane}.json", lane)
    observed = []

    def render(site, projection, output, lane, *, current_only):
        observed.append((site, lane, current_only))
        names = {path.name for path in (projection / "content").iterdir()}
        expected = {"main": {"_index.md"}, "dev": {"dev"}, "test": {"pr"}}
        assert names == expected[lane]
        data = projection / "data"
        if lane == "test":
            assert not data.exists()
        else:
            assert {path.name for path in data.rglob("*.json")} == {f"{lane}.json"}
        _write(output / "public/index.html", lane)
        _write(output / "public/css/style.css", "style")
        _write(output / "public/js/site.js", "script")

    monkeypatch.setattr(workflow, "render_lane", render)
    workflow.verify_lanes(tmp_path)
    assert observed == [
        (tmp_path / "site", lane, True) for lane in ("main", "dev", "test")
    ]
    for lane in ("main", "dev", "test"):
        review = tmp_path / "build/homepage-review" / lane
        assert (review / "index.html").read_text() == lane
        assert (review / "css/style.css").is_file()
        assert (review / "js/site.js").is_file()


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_target_preview_does_not_read_another_live_lane(tmp_path, monkeypatch, lane):
    from forge_dev_tools.pages import git_snapshot, prepare_checkout

    prepare = Mock()
    monkeypatch.setattr(prepare_checkout, "prepare_checkout", prepare)
    monkeypatch.setattr(git_snapshot, "stage", Mock(return_value="a" * 40))
    generator = Mock()
    monkeypatch.setattr(workflow, "SiteGenerator", Mock(return_value=generator))
    monkeypatch.setattr(workflow, "GitSource", Mock())
    candidate, candidate_render = Mock(), Mock()
    monkeypatch.setattr(workflow, "generate_candidate", candidate)
    monkeypatch.setattr(workflow, "render_preview", candidate_render)
    _write(
        tmp_path / "modules/pages/tests/fixtures/current-content/_index.md", "Fixture"
    )

    def render(site, projection, output, selected, *, current_only):
        assert current_only
        assert selected in {lane, "test"}
        _write(output / "public/index.html", selected)
        _write(output / "public/css/style.css", "style")
        _write(output / "public/js/site.js", "script")

    monkeypatch.setattr(workflow, "render_lane", render)
    workflow.verify_target(tmp_path, REPO, lane)
    prepare.assert_called_once_with(tmp_path, lane=lane, current_only=True)
    assert [item.args[0] for item in generator.generate_lane.call_args_list] == [
        lane,
        "test",
    ]
    assert generator.generate_lane.call_args_list[1].kwargs["test_build"] == "a" * 40
    candidate.assert_called_once_with(tmp_path, REPO)
    candidate_render.assert_called_once_with(tmp_path, REPO, current_only=True)
    public = tmp_path / "build/target-preview/public"
    if lane == "dev":
        public /= "dev"
    assert (public / "index.html").read_text() == lane
    assert (tmp_path / "build/homepage-review/test/index.html").read_text() == "test"


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
