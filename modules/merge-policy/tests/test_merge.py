"""Offline behavioral tests for the repository-owned merge gate."""

from copy import deepcopy
import hashlib
import io
import json
import os
import subprocess
from pathlib import Path
import tempfile
import unittest
import zipfile
from unittest.mock import patch

from forge_dev_merge_policy import merge as policy

REPO = "owner/forge"
BASE = "a" * 40
HEAD = "b" * 40
TEST_MERGE = "c" * 40
TREE = "d" * 40
MERGED = "e" * 40


def pr_fixture():
    return {
        "number": 7, "state": "open", "draft": False, "mergeable": True,
        "base": {"ref": "dev", "sha": BASE},
        "head": {"ref": "step/0097", "sha": HEAD, "repo": {"full_name": REPO}},
        "merge_commit_sha": TEST_MERGE,
    }


def run_fixture():
    pr = pr_fixture()
    return {
        "id": 100, "run_number": 10, "run_attempt": 1,
        "event": "pull_request", "head_sha": HEAD,
        "pull_requests": [{
            "number": 7, "head": pr["head"], "base": pr["base"],
        }],
    }


def job_fixture(**changes):
    return {
        "name": "qualify-read-only", "run_id": 100, "run_attempt": 1,
        "status": "completed", "conclusion": "success", **changes,
    }


class WorkflowEntryTests(unittest.TestCase):
    def test_live_check_only_for_governance_changes(self):
        with patch.object(policy, "verify_live_context") as verify:
            with patch.object(policy.subprocess, "run") as run:
                run.return_value.returncode = 0
                policy.verify_changed_policy()
                verify.assert_not_called()
                run.return_value.returncode = 1
                policy.verify_changed_policy()
                verify.assert_called_once_with()
                run.return_value = subprocess.CompletedProcess(["git"], 128)
                with self.assertRaises(subprocess.CalledProcessError):
                    policy.verify_changed_policy()

    def test_cli_delegates_to_existing_check(self):
        with patch.object(policy, "validate_pr_branch") as validate:
            self.assertEqual(policy.cli(["validate-pr-branch"]), 0)
            validate.assert_called_once_with()
        with patch.object(policy, "main", return_value=3) as main:
            self.assertEqual(policy.cli([]), 3)
            main.assert_called_once_with()
        with self.assertRaises(ValueError):
            policy.cli(["unknown"])


class QualificationTests(unittest.TestCase):
    def test_primary_success_does_not_depend_on_pages_or_extended(self):
        for status, conclusion in [
            ("in_progress", None), ("completed", "failure"),
            ("queued", None), ("completed", "cancelled"),
        ]:
            with self.subTest(status=status, conclusion=conclusion):
                jobs = [job_fixture(), job_fixture(
                    name="render-preview", status=status, conclusion=conclusion,
                ), job_fixture(name="extended", status=status, conclusion=conclusion)]
                policy.require_primary_job(jobs, run_fixture())

    def test_required_job_must_succeed_in_current_attempt(self):
        for changes in [
            {"status": "in_progress", "conclusion": None},
            {"status": "queued", "conclusion": None},
            {"conclusion": "failure"}, {"conclusion": "skipped"},
            {"conclusion": "neutral"}, {"conclusion": "cancelled"},
            {"run_attempt": 0}, {"run_id": 99},
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(policy.Refused):
                    policy.require_primary_job([job_fixture(**changes)], run_fixture())

    def test_missing_and_duplicate_primary_refused(self):
        for jobs in [[], [job_fixture(name="render-preview")],
                     [job_fixture(), job_fixture()]]:
            with self.assertRaises(policy.Refused):
                policy.require_primary_job(jobs, run_fixture())

    def test_newest_primary_workflow_run_wins(self):
        old = run_fixture()
        latest = dict(old, id=101, run_number=11)
        self.assertIs(policy.primary_run([latest, old], pr_fixture()), latest)

    def test_missing_stale_or_unrelated_workflow_cannot_qualify(self):
        for mutation in [
            lambda run: run.update(head_sha="f" * 40),
            lambda run: run.update(event="workflow_dispatch"),
            lambda run: run["pull_requests"][0].update(number=8),
            lambda run: run["pull_requests"][0]["base"].update(sha="f" * 40),
            lambda run: run["pull_requests"][0]["head"].update(ref="step/0098"),
            lambda run: run.update(pull_requests=[]),
        ]:
            run = run_fixture()
            mutation(run)
            with self.assertRaises(policy.Refused):
                policy.primary_run([run], pr_fixture())

    def test_newer_stale_base_does_not_fall_back_to_old_success(self):
        old = run_fixture()
        latest = deepcopy(old)
        latest.update(id=101, run_number=11)
        latest["pull_requests"][0]["base"]["sha"] = "f" * 40
        with self.assertRaises(policy.Refused):
            policy.primary_run([old, latest], pr_fixture())

    def test_previous_primary_run_reuses_only_latest_exact_success(self):
        old = dict(run_fixture(), workflow_id=99, status="completed",
                   conclusion="success", head_repository={"full_name": REPO})
        current = dict(old, id=101, run_number=11, status="in_progress",
                       conclusion=None)
        self.assertIs(
            policy.previous_primary_run([current, old], pr_fixture(), 101, REPO),
            old,
        )
        policy.require_primary_job([job_fixture()], old)
        with self.assertRaises(policy.Refused):
            policy.require_primary_job([job_fixture(run_attempt=2)], old)

    def test_previous_primary_run_fails_closed(self):
        old = dict(run_fixture(), workflow_id=99, status="completed",
                   conclusion="success", head_repository={"full_name": REPO})
        current = dict(old, id=102, run_number=12, status="in_progress",
                       conclusion=None)
        for changes in [
            {"conclusion": "failure"}, {"conclusion": "cancelled"},
            {"conclusion": "skipped"}, {"status": "in_progress"},
            {"run_attempt": 0}, {"run_attempt": None},
            {"workflow_id": 98}, {"head_repository": {"full_name": "fork/forge"}},
            {"head_repository": None},
        ]:
            latest = dict(old, id=101, run_number=11, **changes)
            with self.subTest(changes=changes):
                with self.assertRaises(policy.Refused):
                    policy.previous_primary_run(
                        [old, latest, current], pr_fixture(), 102, REPO,
                    )
        stale = deepcopy(old)
        stale.update(id=101, run_number=11)
        stale["pull_requests"][0]["base"]["sha"] = "f" * 40
        for runs in [
            [old, stale, current],
            [old, current, current],
            [old],
            [current],
            [old, current, dict(current, id=103, run_number=13)],
            [old, dict(current, workflow_id=None)],
            [old, dict(current, head_repository={"full_name": "fork/forge"})],
        ]:
            with self.assertRaises(policy.Refused):
                policy.previous_primary_run(runs, pr_fixture(), 102, REPO)

    def test_exact_artifact_service_digest_and_provenance(self):
        archive = b"immutable qualification zip fixture"
        run = dict(run_fixture(), repository={"id": 123},
                   head_repository={"id": 123}, head_branch="step/0097")
        artifact = {
            "id": 500, "name": "step-evidence", "expired": False,
            "size_in_bytes": len(archive),
            "digest": "sha256:" + hashlib.sha256(archive).hexdigest(),
            "workflow_run": {
                "id": run["id"], "repository_id": 123, "head_repository_id": 123,
                "head_branch": run["head_branch"], "head_sha": run["head_sha"],
            },
        }
        selected = policy.qualification_artifact([artifact], run)
        self.assertIs(selected, artifact)
        policy.verify_artifact_digest(selected, archive)
        for data in (archive + b"x", b"x" + archive[1:]):
            with self.assertRaises(policy.Refused):
                policy.verify_artifact_digest(selected, data)
        for changes in [
            {"expired": True}, {"expired": None}, {"digest": None},
            {"digest": "sha256:invalid"}, {"id": 0}, {"size_in_bytes": 0},
            {"size_in_bytes": 100 * 1024 * 1024 + 1}, {"workflow_run": None},
        ]:
            with self.subTest(changes=changes):
                with self.assertRaises(policy.Refused):
                    policy.qualification_artifact([dict(artifact, **changes)], run)
        for changes in [
            {"id": 99}, {"repository_id": 124}, {"head_repository_id": 124},
            {"head_sha": "f" * 40}, {"head_branch": "step/0098"},
        ]:
            invalid = dict(artifact, workflow_run=dict(artifact["workflow_run"], **changes))
            with self.subTest(changes=changes):
                with self.assertRaises(policy.Refused):
                    policy.qualification_artifact([invalid], run)
        for artifacts in ([], [artifact, artifact]):
            with self.assertRaises(policy.Refused):
                policy.qualification_artifact(artifacts, run)
        with self.assertRaises(policy.Refused):
            policy.qualification_artifact([artifact], dict(run, run_attempt=2))


    def test_prepare_reuse_fetches_exact_candidate_with_read_only_calls(self):
        pr = pr_fixture()
        prior = dict(run_fixture(), workflow_id=99, status="completed",
                     conclusion="success", repository={"id": 123},
                     head_repository={"id": 123, "full_name": REPO},
                     head_branch=pr["head"]["ref"])
        current = dict(prior, id=101, run_number=11, status="in_progress",
                       conclusion=None)
        archive = b"immutable evidence"
        artifact = {
            "id": 500, "name": "step-evidence", "expired": False,
            "size_in_bytes": len(archive),
            "digest": "sha256:" + hashlib.sha256(archive).hexdigest(),
            "workflow_run": {
                "id": prior["id"], "repository_id": 123, "head_repository_id": 123,
                "head_branch": prior["head_branch"], "head_sha": HEAD,
            },
        }
        for failure in ("none", "stale", "digest", "chained"):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as work:
                root = Path(work)
                event = root / "event.json"
                event.write_text(json.dumps({"action": "ready_for_review",
                                            "pull_request": pr}))
                output = root / "output"
                live = deepcopy(pr)
                if failure == "stale":
                    live["base"]["sha"] = HEAD
                artifacts = [artifact]
                if failure == "chained":
                    artifacts.append({"name": "qualification-reuse"})
                with patch.dict(os.environ, {
                    "GITHUB_EVENT_NAME": "pull_request", "GITHUB_RUN_ATTEMPT": "1",
                    "GITHUB_EVENT_PATH": str(event), "GITHUB_REPOSITORY": REPO,
                    "GITHUB_SHA": TEST_MERGE, "GITHUB_RUN_ID": "101",
                    "RUNNER_TEMP": str(root), "GITHUB_OUTPUT": str(output),
                }), patch.object(policy, "request", side_effect=[
                    live, {"parents": [{"sha": BASE}, {"sha": HEAD}],
                           "tree": {"sha": TREE}},
                ]) as api, patch.object(policy, "collection", side_effect=[
                    [prior, current], [job_fixture()], artifacts,
                ]), patch.object(policy.subprocess, "check_output",
                                  return_value=archive if failure != "digest" else b"bad"):
                    policy.prepare_reuse()
                self.assertTrue(all(call.kwargs.get("method", "GET") == "GET"
                                    for call in api.call_args_list))
                if failure == "none":
                    candidate = Path(output.read_text().strip().split("=", 1)[1])
                    self.assertEqual((candidate / "artifact.zip").read_bytes(), archive)
                    provenance = json.loads((candidate / "provenance.json").read_text())
                    self.assertEqual(provenance["source_sha"], TEST_MERGE)
                    self.assertEqual(provenance["tree"], TREE)
                    self.assertEqual(provenance["run_id"], 100)
                    self.assertEqual(provenance["artifact_id"], 500)
                else:
                    self.assertFalse(output.exists())

    def test_qualify_fetches_only_ci_workflow_and_binds_test_merge_parents(self):
        with patch.object(policy, "collection", side_effect=[
            [run_fixture()], [job_fixture()],
        ]) as collection, patch.object(policy, "request", return_value={
            "parents": [{"sha": BASE}, {"sha": HEAD}], "tree": {"sha": TREE},
        }), patch.object(policy, "require_module_acceptance") as packages:
            self.assertEqual(policy.qualify(REPO, pr_fixture()), TREE)
            packages.assert_called_once()
        self.assertIn("actions/workflows/ci.yml/runs?", collection.call_args_list[0].args[1])
        self.assertIn("actions/runs/100/jobs?", collection.call_args_list[1].args[1])

    def test_wrong_test_merge_parents_refused(self):
        with patch.object(policy, "collection", side_effect=[
            [run_fixture()], [job_fixture()],
        ]), patch.object(policy, "request", return_value={
            "parents": [{"sha": HEAD}, {"sha": BASE}], "tree": {"sha": TREE},
        }):
            with self.assertRaises(policy.Refused):
                policy.qualify(REPO, pr_fixture())


class ModuleAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.pr = pr_fixture()
        self.run = run_fixture()
        self.commit = {"tree": {"sha": TREE}}
        self.config = {
            "schema": 1, "modules": {}, "active_step": "step0185",
            "steps": {"step0185": ["static", "unit", "docs", "integration", "backend"]},
        }
        self.plan = {
            "repository": REPO, "head_repository": REPO,
            "event": "pull_request", "ref": self.pr["head"]["ref"], "head_sha": HEAD,
            "source_sha": TEST_MERGE, "tree_sha": TREE,
            "draft": False, "module_mode": "installed",
            "request_source": "ci.yml", "module_names": ["build", "ci"],
            "module_static_names": ["build"],
            "steps": self.config["steps"], "library_tests": [],
        }

    def test_legacy_policy_and_removal(self):
        with patch.object(policy, "ci_config", return_value={"schema": 1}):
            policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
        with patch.object(policy, "ci_config", side_effect=[self.config, {"schema": 1}]):
            with self.assertRaisesRegex(policy.Refused, "removed"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)

    def test_docs_only_does_not_require_module_result(self):
        with patch.object(policy, "ci_config", return_value=self.config), \
             patch.object(policy, "pr_paths", return_value=("docs/plan.md",)):
            policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)

    def test_ready_requires_latest_exact_installed_matrix(self):
        from forge_dev_ci import pr_followup

        runs = [
            {"id": 101, "run_number": 1, "run_attempt": 1,
             "display_title": "Packages after 100:1",
             "head_branch": self.pr["head"]["ref"], "head_sha": HEAD},
            {"id": 102, "run_number": 2, "run_attempt": 2,
             "display_title": "Packages after 100:1",
             "head_branch": self.pr["head"]["ref"], "head_sha": HEAD},
        ]
        with patch.object(policy, "ci_config", return_value=self.config), \
             patch.object(policy, "pr_paths", return_value=("modules/ci/src/a.py",)), \
             patch.object(policy, "expected_module_scope", return_value=(("build", "ci"), ("build",))), \
             patch.object(policy, "collection", return_value=runs), \
             patch.object(pr_followup, "load_parent_plan", return_value=self.plan), \
             patch.object(pr_followup, "verify_module_results") as verify:
            from forge_dev_tools.evidence_archive import plan_digest
            accepted = policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
            self.assertEqual(accepted, {
                "run_id": 102, "run_attempt": 2, "plan_digest": plan_digest(self.plan),
            })
            verify.assert_called_once_with(REPO, self.plan, "102:2")
            verify.side_effect = ValueError("matrix failed")
            with self.assertRaisesRegex(policy.Refused, "matrix failed"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
            self.plan["module_mode"] = "source"
            with self.assertRaisesRegex(policy.Refused, "mandatory scope"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
            self.plan["module_mode"] = "installed"
            self.plan["steps"] = {"step0185": ["unit"]}
            with self.assertRaisesRegex(policy.Refused, "mandatory scope"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
            self.plan["steps"] = self.config["steps"]
            self.plan["library_tests"] = ["integration/backend/solidcraft/test_box.py"]
            with self.assertRaisesRegex(policy.Refused, "mandatory scope"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)
            self.plan["library_tests"] = []
            self.plan["module_names"] = ["build"]
            with self.assertRaisesRegex(policy.Refused, "mandatory scope"):
                policy.require_module_acceptance(REPO, self.pr, self.run, self.commit)


    def test_fork_ready_gate_uses_trusted_receiver_and_exact_parent(self):
        from forge_dev_ci import pr_followup

        self.pr["head"]["repo"] = {"full_name": "contributor/forge", "id": 8}
        self.plan["head_repository"] = "contributor/forge"
        self.plan["pr"] = self.pr["number"]
        self.plan["base_sha"] = BASE
        self.run.update(
            path=pr_followup.CI_PATH, head_branch=self.pr["head"]["ref"],
            repository={"full_name": REPO, "id": 7},
            head_repository={"full_name": "contributor/forge", "id": 8},
            pull_requests=[],
        )
        matrix = {
            "id": 103, "run_number": 3, "run_attempt": 1,
            "display_title": "Packages after 100:1",
            "head_branch": "main", "head_sha": "f" * 40,
        }
        with patch.object(policy, "ci_config", return_value=self.config), \
             patch.object(policy, "pr_paths", return_value=("modules/ci/src/a.py",)), \
             patch.object(policy, "expected_module_scope", return_value=(("build", "ci"), ("build",))), \
             patch.object(policy, "collection", side_effect=[[self.run], [job_fixture()], [matrix]]) as collect, \
             patch.object(pr_followup, "load_parent_plan", return_value=self.plan), \
             patch.object(pr_followup, "verify_module_results") as verify:
            run, jobs = policy.primary_evidence(REPO, self.pr)
            self.assertEqual(run, self.run)
            self.assertEqual(jobs, [job_fixture()])
            result = policy.require_module_acceptance(REPO, self.pr, run, self.commit)
            self.assertEqual(result["run_id"], 103)
            verify.assert_called_once_with(REPO, self.plan, "103:1")
            self.assertIn("branch=main", collect.call_args.args[1])
            self.assertNotIn("head_sha=", collect.call_args.args[1])


class AdoptionBindingTests(unittest.TestCase):
    def fixture(self):
        pr = pr_fixture()
        pr["head"]["ref"] = "issue/685"
        run = dict(run_fixture(), workflow_id=99, status="completed",
                   conclusion="success", path=".github/workflows/ci.yml",
                   created_at="2026-12-08T14:33:16Z", head_branch="issue/685",
                   repository={"id": 123, "full_name": REPO},
                   head_repository={"id": 123, "full_name": REPO},
                   pull_requests=[{"number": 7, "head": deepcopy(pr["head"]),
                                   "base": deepcopy(pr["base"])}])
        jobs = [job_fixture(id=200)]
        artifacts = [{
            "id": 500, "name": "step-evidence", "expired": False,
            "size_in_bytes": 100, "digest": "sha256:" + "f" * 64,
            "workflow_run": {
                "id": 100, "repository_id": 123, "head_repository_id": 123,
                "head_branch": "issue/685", "head_sha": HEAD,
            },
        }]
        commit = {"sha": TEST_MERGE, "tree": {"sha": TREE},
                  "parents": [{"sha": BASE}, {"sha": HEAD}]}
        return pr, [run], jobs, artifacts, commit, "2026-12-08T14:33:11Z"

    def test_exact_fresh_ready_binding(self):
        args = self.fixture()
        before = deepcopy(args)
        result = policy.adoption_binding(REPO, *args)
        self.assertEqual(args, before)
        self.assertEqual(result["source_sha"], TEST_MERGE)
        self.assertEqual(result["tree"], TREE)
        self.assertEqual(result["base_sha"], BASE)
        self.assertEqual(result["head_sha"], HEAD)
        self.assertEqual(result["run_id"], 100)
        self.assertEqual(result["job_id"], 200)
        self.assertEqual(result["artifact_id"], 500)
        self.assertEqual(result["run_attempt"], 1)

    def test_non_equivalent_binding_is_refused(self):
        for defect in (
            "draft", "fork", "main", "nonissue", "stale_head", "stale_base",
            "wrong_workflow", "wrong_repository", "wrong_branch", "failed",
            "in_progress", "old_ready", "same_second", "invalid_time",
            "rerun", "reuse", "wrong_job", "duplicate_job", "missing_job_id",
            "missing_artifact", "expired", "wrong_artifact_source", "wrong_commit",
            "wrong_parents",
        ):
            with self.subTest(defect=defect):
                pr, runs, jobs, artifacts, commit, ready = self.fixture()
                run = runs[0]
                if defect == "draft":
                    pr["draft"] = True
                elif defect == "fork":
                    pr["head"]["repo"]["full_name"] = "other/forge"
                elif defect == "main":
                    pr["base"]["ref"] = "main"
                elif defect == "nonissue":
                    pr["head"]["ref"] = "dev"
                elif defect == "stale_head":
                    run["pull_requests"][0]["head"]["sha"] = TREE
                elif defect == "stale_base":
                    run["pull_requests"][0]["base"]["sha"] = TREE
                elif defect == "wrong_workflow":
                    run["path"] = ".github/workflows/other.yml"
                elif defect == "wrong_repository":
                    run["repository"]["full_name"] = "other/forge"
                elif defect == "wrong_branch":
                    run["head_branch"] = "issue/old"
                elif defect == "failed":
                    run["conclusion"] = "failure"
                elif defect == "in_progress":
                    run["status"] = "in_progress"
                elif defect == "old_ready":
                    ready = "2026-12-08T14:33:17Z"
                elif defect == "same_second":
                    ready = run["created_at"]
                elif defect == "invalid_time":
                    ready = "2026-12-08T14:33:11"
                elif defect == "rerun":
                    run["run_attempt"] = jobs[0]["run_attempt"] = 2
                elif defect == "reuse":
                    artifacts.append({"name": "qualification-reuse"})
                elif defect == "wrong_job":
                    jobs[0]["run_id"] = 101
                elif defect == "duplicate_job":
                    jobs.append(deepcopy(jobs[0]))
                elif defect == "missing_job_id":
                    del jobs[0]["id"]
                elif defect == "missing_artifact":
                    artifacts.clear()
                elif defect == "expired":
                    artifacts[0]["expired"] = True
                elif defect == "wrong_artifact_source":
                    artifacts[0]["workflow_run"]["head_sha"] = TREE
                elif defect == "wrong_commit":
                    commit["sha"] = TREE
                else:
                    commit["parents"].reverse()
                with self.assertRaises(policy.Refused):
                    policy.adoption_binding(REPO, pr, runs, jobs, artifacts, commit, ready)


    def test_capture_is_optional_and_uses_actual_latest_ready(self):
        pr, runs, jobs, artifacts, commit, ready = self.fixture()
        timeline = [{"event": "ready_for_review", "created_at": ready}]
        with patch.object(policy, "request", return_value=[timeline]), \
             patch.object(policy, "collection", return_value=artifacts):
            binding = policy.capture_adoption_binding(REPO, pr, runs[0], jobs, commit)
        self.assertEqual(binding["run_id"], 100)
        for events in ([], timeline + [{"event": "convert_to_draft"}]):
            with patch.object(policy, "request", return_value=[events]):
                self.assertEqual(policy.capture_adoption_binding(
                    REPO, pr, runs[0], jobs, commit), {})

    def test_record_only_from_trusted_policy_and_no_mutation(self):
        binding = policy.adoption_binding(REPO, *self.fixture())
        before = deepcopy(binding)
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            output = root / "output"
            env = {
                "GITHUB_EVENT_NAME": "issue_comment", "GITHUB_REPOSITORY": REPO,
                "GITHUB_REF_NAME": "main", "GITHUB_SHA": BASE,
                "GITHUB_WORKFLOW_SHA": BASE,
                "GITHUB_WORKFLOW_REF": f"{REPO}/.github/workflows/merge-policy.yml@refs/heads/main",
                "GITHUB_RUN_ATTEMPT": "1", "GITHUB_RUN_ID": "300",
                "RUNNER_TEMP": str(root), "GITHUB_OUTPUT": str(output),
            }
            with patch.dict(os.environ, dict(env, GITHUB_RUN_ATTEMPT="2")):
                policy.record_adoption_binding(REPO, binding, MERGED)
            self.assertFalse(output.exists())
            with patch.dict(os.environ, env):
                policy.record_adoption_binding(REPO, binding, MERGED)
            self.assertEqual(binding, before)
            path = root / "forge-adoption.json"
            record = json.loads(path.read_text())
            self.assertEqual(record["accepted_sha"], MERGED)
            self.assertEqual(record["source_sha"], TEST_MERGE)
            self.assertEqual(record["policy_run_id"], 300)
            self.assertEqual(record["policy_sha"], BASE)
            self.assertEqual(output.read_text(), f"adoption_receipt={path}\n")


    def test_authenticate_trusted_binding_and_original_execution(self):
        pr, runs, jobs, artifacts, tested, ready = self.fixture()
        original = runs[0]
        binding = policy.adoption_binding(REPO, *self.fixture())
        binding.update(accepted_sha=MERGED, policy_run_id=300,
                       policy_run_attempt=1, policy_sha=BASE)
        accepted = {"sha": MERGED, "tree": {"sha": TREE},
                    "parents": [{"sha": BASE}]}
        pr.update(merged=True, state="closed", merge_commit_sha=MERGED)
        original["pull_requests"] = []  # normal post-cleanup service behavior
        self.assertIs(policy.verify_adopted_execution(
            REPO, binding, pr, original, jobs, artifacts, tested, accepted),
            artifacts[0])
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.writestr("forge-adoption.json", json.dumps(binding))
        data = stream.getvalue()
        trusted = dict(id=300, event="issue_comment",
                       path=".github/workflows/merge-policy.yml", head_branch="main",
                       head_sha=BASE, run_attempt=1, actor={"login": "owner"},
                       repository={"id": 123, "full_name": REPO},
                       head_repository={"id": 123, "full_name": REPO})
        trusted_jobs = [dict(job_fixture(), name="merge", run_id=300)]
        receipt = {
            "id": 600, "name": "permanent-qualification-binding", "expired": False,
            "size_in_bytes": len(data), "digest": "sha256:" + hashlib.sha256(data).hexdigest(),
            "workflow_run": {"id": 300, "repository_id": 123, "head_repository_id": 123,
                             "head_branch": "main", "head_sha": BASE},
        }
        self.assertEqual(policy.read_adoption_binding(
            REPO, receipt, trusted, trusted_jobs, data), binding)
        for changes in ({"head_branch": "dev"}, {"event": "pull_request"},
                        {"path": ".github/workflows/other.yml"}, {"run_attempt": 2},
                        {"actor": {"login": "other"}}):
            with self.subTest(changes=changes), self.assertRaises(policy.Refused):
                policy.read_adoption_binding(
                    REPO, receipt, dict(trusted, **changes), trusted_jobs, data)
        with self.assertRaises(policy.Refused):
            policy.read_adoption_binding(REPO, receipt, trusted, trusted_jobs, data + b"x")
        with self.assertRaises(policy.Refused):
            policy.read_adoption_binding(
                REPO, receipt, trusted, [dict(trusted_jobs[0], conclusion="failure")], data)
        for defect in ("tree", "parent", "artifact", "job", "run", "pr"):
            with self.subTest(defect=defect):
                p, rr, jj, aa, tt, cc = deepcopy(
                    (pr, original, jobs, artifacts, tested, accepted))
                if defect == "tree":
                    cc["tree"]["sha"] = HEAD
                elif defect == "parent":
                    cc["parents"][0]["sha"] = HEAD
                elif defect == "artifact":
                    aa[0]["id"] = 501
                elif defect == "job":
                    jj[0]["id"] = 201
                elif defect == "run":
                    rr["run_attempt"] = 2
                else:
                    p["merge_commit_sha"] = HEAD
                with self.assertRaises(policy.Refused):
                    policy.verify_adopted_execution(
                        REPO, binding, p, rr, jj, aa, tt, cc)


    def test_prepare_permanent_candidate_is_read_only_and_refuses_moved_target(self):
        pr, runs, jobs, artifacts, tested, ready = self.fixture()
        binding = policy.adoption_binding(REPO, *self.fixture())
        binding.update(accepted_sha=MERGED, policy_run_id=300,
                       policy_run_attempt=1, policy_sha=BASE)
        accepted = {"sha": MERGED, "tree": {"sha": TREE},
                    "parents": [{"sha": BASE}]}
        pr.update(merged=True, state="closed", merge_commit_sha=MERGED)
        original_bytes = b"original qualification"
        artifact = artifacts[0]
        artifact.update(size_in_bytes=len(original_bytes),
                        digest="sha256:" + hashlib.sha256(original_bytes).hexdigest())
        binding.update(size_in_bytes=artifact["size_in_bytes"], digest=artifact["digest"])
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.writestr("forge-adoption.json", json.dumps(binding))
        binding_bytes = stream.getvalue()
        trusted = dict(id=300, event="issue_comment",
                       path=".github/workflows/merge-policy.yml", head_branch="main",
                       head_sha=BASE, run_attempt=1, actor={"login": "owner"},
                       repository={"id": 123, "full_name": REPO},
                       head_repository={"id": 123, "full_name": REPO})
        trusted_jobs = [dict(job_fixture(), name="merge", run_id=300)]
        receipt = {
            "id": 600, "name": "permanent-qualification-binding", "expired": False,
            "size_in_bytes": len(binding_bytes),
            "digest": "sha256:" + hashlib.sha256(binding_bytes).hexdigest(),
            "workflow_run": {"id": 300, "repository_id": 123, "head_repository_id": 123,
                             "head_branch": "main", "head_sha": BASE},
        }
        for moved in (False, True):
            with self.subTest(moved=moved), tempfile.TemporaryDirectory() as work:
                root = Path(work)
                output = root / "output"
                with patch.dict(os.environ, {
                    "FORGE_ADOPTION_ARTIFACT_ID": "600", "GITHUB_ACTIONS": "true",
                    "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF_NAME": "dev",
                    "GITHUB_RUN_ATTEMPT": "1", "GITHUB_REPOSITORY": REPO,
                    "GITHUB_SHA": MERGED, "GITHUB_RUN_ID": "400",
                    "RUNNER_TEMP": str(root), "GITHUB_OUTPUT": str(output),
                }), patch.object(policy, "request", side_effect=[
                    receipt, trusted, pr, runs[0], tested, accepted,
                ]) as api, patch.object(policy, "collection", side_effect=[
                    trusted_jobs, [receipt], jobs, artifacts,
                ]), patch.object(policy.subprocess, "check_output",
                                  side_effect=[binding_bytes, original_bytes]), \
                     patch.object(policy, "require_ref", side_effect=[
                         None, policy.Refused("moved") if moved else None,
                     ]):
                    policy.prepare_permanent_reuse()
                self.assertTrue(all(call.kwargs.get("method", "GET") == "GET"
                                    for call in api.call_args_list))
                if moved:
                    self.assertFalse(output.exists())
                else:
                    candidate = Path(output.read_text().strip().split("=", 1)[1])
                    self.assertEqual((candidate / "artifact.zip").read_bytes(), original_bytes)
                    self.assertEqual((candidate / "binding.zip").read_bytes(), binding_bytes)
                    proof = json.loads((candidate / "provenance.json").read_text())
                    self.assertEqual(proof["binding"], binding)
                    self.assertEqual(proof["current_run_id"], 400)


class MergeTests(unittest.TestCase):
    def test_branch_roles(self):
        for base in ("main", "dev", "exp"):
            self.assertEqual(policy.merge_method(base, "step/0097"), "squash")
            self.assertEqual(policy.merge_method(base, "issue/734-step0132-closeout"), "squash")
        for pair in [("main", "dev"), ("dev", "main"), ("main", "exp"), ("exp", "main")]:
            self.assertEqual(policy.merge_method(*pair), "merge")
        for pair in [
            ("dev", "exp"), ("archive/steps", "step/0097"),
            ("dev", "backup/old"), ("dev", "build/main"), ("dev", "dev"),
            ("dev", "review/step0132-direct-test-selection"), ("dev", "resolve/pr-7"),
        ]:
            with self.assertRaises(policy.Refused):
                policy.merge_method(*pair)

    def test_pr_branch_preflight(self):
        cases = [
            ("dev", "issue/734-step0132-closeout", REPO, True),
            ("dev", "review/step0132-direct-test-selection", REPO, False),
            ("main", "dev", REPO, True),
            ("dev", "main", REPO, True),
            ("main", "dev", "fork/forge", False),
            ("dev", "resolve/pr-7", REPO, True),
            ("main", "resolve/pr-7", REPO, True),
            ("dev", "resolve/pr-7", "fork/forge", False),
            ("dev", "resolve/", REPO, False),
            ("archive/steps", "resolve/pr-7", REPO, False),
            ("dev", "build/main", REPO, False),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            event = Path(tmp) / "event.json"
            with patch.dict(os.environ, {
                "GITHUB_EVENT_NAME": "pull_request",
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_REPOSITORY": REPO,
            }):
                for base, head, repo, allowed in cases:
                    for draft in (False, True):
                        with self.subTest(base=base, head=head, repo=repo, draft=draft):
                            pr = pr_fixture()
                            pr["base"]["ref"] = base
                            pr["head"]["ref"] = head
                            pr["head"]["repo"]["full_name"] = repo
                            pr["draft"] = draft
                            event.write_text(json.dumps({"pull_request": pr}))
                            if allowed:
                                policy.validate_pr_branch()
                            else:
                                with self.assertRaises(policy.Refused):
                                    policy.validate_pr_branch()

    def test_non_pr_branch_preflight_does_not_read_event(self):
        for event_name in ("workflow_dispatch", "push"):
            with patch.dict(os.environ, {"GITHUB_EVENT_NAME": event_name}):
                with patch.object(Path, "read_text", side_effect=AssertionError):
                    policy.validate_pr_branch()

    def test_squash_uses_expected_head_and_verifies_tree_and_parent(self):
        pr = pr_fixture()
        with patch.object(policy, "read_pr", return_value=pr), \
             patch.object(policy, "qualify", return_value=TREE), \
             patch.object(policy, "fresh"), \
             patch.object(policy, "request", return_value={"merged": True, "sha": MERGED}) as api, \
             patch.object(policy, "verify_commit") as verify, \
             patch.object(policy, "require_ref"), \
             patch.object(policy, "finish_branch"), patch.object(policy, "report"):
            policy.merge(REPO, 7, "/merge")
        api.assert_called_once_with(REPO, "pulls/7/merge", method="PUT",
                                    data={"sha": HEAD, "merge_method": "squash"})
        verify.assert_called_once_with(REPO, MERGED, TREE, [BASE])

    def test_failed_qualification_or_freshness_never_mutates_refs(self):
        for blocked in ("qualify", "fresh"):
            with patch.object(policy, "read_pr", return_value=pr_fixture()), \
                 patch.object(policy, "qualify", return_value=TREE), \
                 patch.object(policy, "fresh"), \
                 patch.object(policy, blocked, side_effect=policy.Refused("blocked")), \
                 patch.object(policy, "request") as api:
                with self.assertRaises(policy.Refused):
                    policy.merge(REPO, 7, "/merge")
                api.assert_not_called()

    def test_changed_head_or_base_refuses(self):
        for side in ("base", "head"):
            pr = pr_fixture()
            current = deepcopy(pr)
            current[side]["sha"] = "f" * 40
            with patch.object(policy, "read_pr", return_value=current), \
                 patch.object(policy, "request") as api:
                with self.assertRaises(policy.Refused):
                    policy.fresh(REPO, pr, True)
                api.assert_not_called()

    def test_moved_branch_is_not_deleted(self):
        with patch.object(policy, "request", return_value=[[]]) as api, \
             patch.object(policy, "require_ref", side_effect=policy.Refused("moved")):
            policy.cleanup(REPO, "step/0097", HEAD)
        self.assertEqual(api.call_count, 1)
        self.assertNotEqual(api.call_args.kwargs.get("method"), "DELETE")

    def test_other_open_pr_prevents_cleanup(self):
        with patch.object(policy, "request", return_value=[[{"number": 8}]]) as api, \
             patch.object(policy, "require_ref") as check:
            policy.cleanup(REPO, "step/0097", HEAD)
        check.assert_not_called()
        self.assertEqual(api.call_count, 1)

    def test_wrong_tree_or_parent_refused_after_merge(self):
        for tree, parents in [(HEAD, [BASE]), (TREE, [BASE, HEAD])]:
            with patch.object(policy, "request", return_value={
                "tree": {"sha": tree}, "parents": [{"sha": p} for p in parents],
            }):
                with self.assertRaises(policy.Refused):
                    policy.verify_commit(REPO, MERGED, TREE, [BASE])

    def test_reviewed_resolution_command_and_invalid_tree(self):
        command = "\n".join([
            "/merge-resolved", "base " + BASE, "head " + HEAD,
            "resolution-pr 8", "resolution resolve/pr-7 " + TEST_MERGE + " " + TREE,
        ])
        self.assertEqual(policy.parse_resolution(command),
                         (BASE, HEAD, 8, "resolve/pr-7", TEST_MERGE, TREE))
        with self.assertRaises((policy.Refused, ValueError)):
            policy.parse_resolution(command.replace(TREE, "unknown"))

    def test_unauthorized_comment_never_calls_api(self):
        event = {
            "action": "created", "issue": {"number": 7, "pull_request": {}},
            "comment": {"user": {"login": "other"}, "body": "/merge"},
        }
        import json
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "event.json"
            path.write_text(json.dumps(event))
            with patch.dict(os.environ, {
                "GITHUB_REPOSITORY": REPO, "GITHUB_EVENT_NAME": "issue_comment",
                "GITHUB_EVENT_PATH": str(path), "GITHUB_ACTOR": "other",
            }), patch.object(policy, "request") as api:
                with self.assertRaises(policy.Refused):
                    policy.main()
                api.assert_not_called()


if __name__ == "__main__":
    unittest.main()
