"""Verify the completion trigger without GitHub writes."""

import base64
import copy
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci import pr_followup as followup
from forge_dev_ci import workflow


class FollowupTests(unittest.TestCase):
    def setUp(self):
        self.repo = "owner/repo"
        self.head, self.base, self.source = "a" * 40, "b" * 40, "c" * 40
        self.record = {
            "number": 45,
            "head": {"sha": self.head, "ref": "issue/45-test"},
            "base": {"sha": self.base, "ref": "dev"},
        }
        self.pr = {
            **copy.deepcopy(self.record), "state": "open", "draft": True,
            "merge_commit_sha": self.source,
        }
        for side in ("head", "base"):
            self.pr[side]["repo"] = {"full_name": self.repo, "id": 7}
        self.run = {
            "id": 123, "run_attempt": 1, "run_number": 10,
            "path": followup.CI_PATH, "event": "pull_request",
            "status": "completed", "conclusion": "success",
            "repository": {"full_name": self.repo, "id": 7},
            "head_repository": {"full_name": self.repo, "id": 7},
            "head_branch": self.pr["head"]["ref"],
            "head_sha": self.head, "pull_requests": [self.record],
        }
        self.job = {
            "name": "qualify-read-only", "conclusion": "success",
            "status": "completed", "run_id": 123, "run_attempt": 1,
            "steps": [{"name": followup.SIGNAL, "conclusion": "success"}],
        }

    def api(self, repo, path, *, paginate=False):
        self.assertEqual(repo, self.repo)
        if path == "actions/runs/123":
            return self.run
        if path == "pulls/45":
            return self.pr
        if path.startswith("pulls?"):
            return [[self.pr]]
        if path.startswith("actions/workflows/ci.yml/runs?"):
            return [{"workflow_runs": [self.run]}]
        if path == "actions/runs/123/attempts/1/jobs?per_page=100":
            return [{"jobs": [self.job]}]
        if path == f"git/commits/{self.source}":
            return {"parents": [{"sha": self.base}, {"sha": self.head}],
                    "tree": {"sha": "d" * 40}}
        raise AssertionError(path)

    def test_resolved_plan_is_bound_to_attempt_and_source(self):
        context = {
            "repository": self.repo, "head_repository": self.repo,
            "run_id": 123, "run_attempt": 1,
            "event": "pull_request", "source_sha": self.source,
            "tree_sha": "d" * 40, "head_sha": self.head,
            "base_sha": self.base, "ref": "issue/45-test", "pr": 45, "draft": True,
        }
        plan = {
            **context, "schema": 1, "steps": {"step0185": ["unit"]},
            "library_tests": [], "strategy": "fail-fast",
            "module_names": ["build", "ci"], "module_static_names": ["build"],
            "module_mode": "source",
            "pages_preview": False, "request_source": "build.yml",
        }
        self.assertEqual(followup.validate_parent_plan(plan, context), plan)
        self.assertEqual(
            followup.plan_digest(plan), followup.plan_digest(dict(reversed(list(plan.items()))))
        )
        for field, value in (
            ("run_attempt", 2), ("source_sha", "f" * 40),
            ("module_names", ["ci", "ci"]), ("module_mode", "other"),
        ):
            with self.subTest(field=field), self.assertRaises(followup.NotEligible):
                followup.validate_parent_plan({**plan, field: value}, context)

    def test_package_result_requires_exact_jobs_and_receipts(self):
        plan = {
            "repository": self.repo, "head_repository": self.repo,
            "run_id": 123, "run_attempt": 1, "ref": "issue/45-test",
            "source_sha": self.source, "tree_sha": "d" * 40,
            "event": "pull_request", "head_sha": self.head, "module_names": ["ci"], "module_static_names": [],
            "module_mode": "installed",
        }
        digest = followup.plan_digest(plan)
        run = {
            "id": 124, "run_attempt": 1, "path": ".github/workflows/module-tests.yml",
            "event": "workflow_dispatch", "status": "completed", "conclusion": "success",
            "repository": {"full_name": self.repo}, "head_repository": {"full_name": self.repo},
            "head_branch": "dev", "head_sha": "e" * 40,
        }
        jobs = [
            {"name": name, "run_id": 124, "run_attempt": 1,
             "status": "completed", "conclusion": "success"}
            for name in ("Select affected modules", "ci")
        ]
        module_plan = {
            "schema": 1, "parent_run": "123:1", "plan_digest": digest,
            "source_sha": self.source, "tree_sha": "d" * 40,
            "module_run_id": 124, "module_run_attempt": 1,
            "module_names": ["ci"], "module_static_names": [], "module_mode": "installed",
        }
        receipt = {
            "schema": 1, "parent_run": "123:1", "plan_digest": digest,
            "source_sha": self.source, "module_run_id": 124, "module_run_attempt": 1,
            "owner": "ci", "mode": "installed", "result": "passed", "checks": ["tests"],
        }

        def api(repo, path, *, paginate=False):
            if path == "actions/runs/124":
                return run
            if "/jobs?" in path:
                return [{"jobs": jobs}]
            if "/artifacts?" in path:
                return [{"artifacts": []}]
            raise AssertionError(path)

        def download(repo, artifacts, run, name, allowed, limit):
            if name == "module-plan-a1":
                files = {"module-plan.json": json.dumps(module_plan).encode()}
            else:
                files = {"result.json": json.dumps(receipt).encode(),
                         "ci.log": b"Ran 54 tests in 0.9s\n\nOK\n"}
            return {"id": 1, "digest": "sha256:" + "f" * 64}, files

        with patch.object(followup, "api", side_effect=api):
            with patch.object(followup, "download_report", side_effect=download):
                result = followup.verify_module_results(self.repo, plan, "124:1")
                self.assertEqual(result["results"]["ci"]["receipt"], receipt)
                receipt["parent_run"] = "122:1"
                with self.assertRaises(followup.NotEligible):
                    followup.verify_module_results(self.repo, plan, "124:1")
                receipt["parent_run"] = "123:1"
                jobs[1]["conclusion"] = "failure"
                with self.assertRaises(followup.NotEligible):
                    followup.verify_module_results(self.repo, plan, "124:1")
                jobs[1]["conclusion"] = "success"
                fork = {**plan, "head_repository": "contributor/repo"}
                module_plan["plan_digest"] = receipt["plan_digest"] = followup.plan_digest(fork)
                run.update(head_branch=plan["ref"], head_sha=self.head)
                with self.assertRaisesRegex(followup.NotEligible, "does not match"):
                    followup.verify_module_results(self.repo, fork, "124:1")
                run.update(head_branch="dev", head_sha="e" * 40)
                self.assertEqual(
                    followup.verify_module_results(self.repo, fork, "124:1")["results"]["ci"]["receipt"],
                    receipt,
                )
                dispatch = {"name": "dispatch-next", "run_id": 124, "run_attempt": 1,
                            "status": "in_progress", "conclusion": None}
                jobs.append(dispatch)
                run.update(status="in_progress", conclusion=None)
                with self.assertRaises(followup.NotEligible):
                    followup.verify_module_results(self.repo, fork, "124:1")
                followup.verify_module_results(self.repo, fork, "124:1", allow_handoff=True)
                jobs[1]["conclusion"] = None
                with self.assertRaises(followup.NotEligible):
                    followup.verify_module_results(self.repo, fork, "124:1", allow_handoff=True)
                jobs[1]["conclusion"] = "success"
                jobs.append({**dispatch, "name": "unknown"})
                with self.assertRaises(followup.NotEligible):
                    followup.verify_module_results(self.repo, fork, "124:1", allow_handoff=True)
                jobs.pop()
                dispatch.update(status="completed", conclusion="success")
                run.update(status="completed", conclusion="success")
                followup.verify_module_results(self.repo, fork, "124:1")
                module_plan["source_sha"] = "f" * 40
                with self.assertRaisesRegex(followup.NotEligible, "plan differs"):
                    followup.verify_module_results(self.repo, fork, "124:1")

    def fork_source(self):
        self.pr["head"]["repo"] = {"full_name": "contributor/repo", "id": 8}
        self.run["head_repository"] = dict(self.pr["head"]["repo"])
        self.run["pull_requests"] = []
        self.job["steps"] = [{"name": followup.RESOLVED_SIGNAL, "conclusion": "success"}]

    def test_fork_source_requires_unique_live_exact_pr(self):
        self.fork_source()
        with patch.object(followup, "api", side_effect=self.api):
            with self.assertRaises(followup.NotEligible):
                followup.resolve(self.repo, "123:1")
            _, context = followup.parent_context(self.repo, "123:1")
            self.assertEqual(context["head_repository"], "contributor/repo")
            self.assertEqual(context["source_sha"], self.source)
            self.assertEqual(context["tree_sha"], "d" * 40)
            self.assertEqual(context["pr"], 45)
        for key, value in (("id", 99), ("full_name", "other/repo")):
            old = self.pr["head"]["repo"][key]
            self.pr["head"]["repo"][key] = value
            with patch.object(followup, "api", side_effect=self.api):
                with self.assertRaises(followup.NotEligible):
                    followup.resolve(self.repo, "123:1", allow_fork=True)
            self.pr["head"]["repo"][key] = old

        def ambiguous(repo, path, *, paginate=False):
            if path.startswith("pulls?"):
                return [[self.pr, {**self.pr, "number": 46}]]
            return self.api(repo, path, paginate=paginate)

        with patch.object(followup, "api", side_effect=ambiguous):
            with self.assertRaisesRegex(followup.NotEligible, "unique"):
                followup.resolve(self.repo, "123:1", allow_fork=True)
        self.run["pull_requests"] = [{**self.record, "number": 46}]
        with patch.object(followup, "api", side_effect=self.api):
            with self.assertRaises(followup.NotEligible):
                followup.resolve(self.repo, "123:1", allow_fork=True)

    def test_fork_newer_wrong_base_cannot_be_ignored(self):
        self.fork_source()
        newer = copy.deepcopy(self.run)
        newer.update(id=124, run_number=11, pull_requests=[copy.deepcopy(self.record)])
        newer["pull_requests"][0]["base"]["sha"] = "e" * 40

        def api(repo, path, *, paginate=False):
            if path.startswith("actions/workflows/ci.yml/runs?"):
                return [{"workflow_runs": [self.run, newer]}]
            return self.api(repo, path, paginate=paginate)

        with patch.object(followup, "api", side_effect=api):
            with self.assertRaisesRegex(followup.NotEligible, "newer"):
                followup.resolve(self.repo, "123:1", allow_fork=True)

    def test_fork_receiver_uses_dev_definition_without_fork_publication(self):
        self.fork_source()
        with patch.object(followup, "api", side_effect=self.api):
            _, plan = followup.parent_context(self.repo, "123:1")
        plan.update(module_names=["ci"], module_static_names=[], pages_preview=True)
        with patch.object(followup, "request_once") as request:
            followup.dispatch_resolved(self.repo, plan)
            request.assert_called_once_with(
                self.repo, plan, "module-tests.yml", "dev",
                "Packages after 123:1", parent_run="123:1",
            )
            request.reset_mock()
            followup.deliver(self.repo, plan, "124:1")
            request.assert_not_called()
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output"
            env = {"RUNNER_TEMP": directory, "GITHUB_OUTPUT": str(output),
                   "GITHUB_SHA": "f" * 40, "GITHUB_REF_NAME": "dev"}
            with patch.dict(os.environ, env), \
                 patch.object(followup, "load_parent_plan", return_value=plan):
                followup.write_plan_context(self.repo, "123:1")
                self.assertEqual(
                    json.loads((Path(directory) / "parent-test-plan.json").read_text()), plan
                )
                self.assertIn(f"source={self.source}", output.read_text())
                os.environ["GITHUB_REF_NAME"] = plan["ref"]
                with self.assertRaisesRegex(followup.NotEligible, "wrong branch"):
                    followup.write_plan_context(self.repo, "123:1")
        with self.assertRaises(followup.NotEligible):
            followup.package_target({**plan, "event": "push"})

    def test_package_reports_require_passed_cases_and_consistent_totals(self):
        def junit(cases, count="2", skipped="1", failures="0", errors="0"):
            return (
                f'<testsuite tests="{count}" skipped="{skipped}" '
                f'failures="{failures}" errors="{errors}">{cases}</testsuite>'
            ).encode()

        passed = '<testcase classname="suite" name="test_one"/>'
        skipped = '<testcase classname="suite" name="test_two"><skipped/></testcase>'
        followup.verify_owner_report("owner.xml", junit(passed + skipped))
        for report in (
            junit(passed + skipped, count="3"),
            junit(passed + skipped, skipped="0"),
            junit(passed + passed, skipped="0"),
            junit(skipped, count="1"),
            junit('<testcase name="anonymous"/>', count="1", skipped="0"),
            junit('<testcase classname="suite" name="bad"><failure/></testcase>',
                  count="1", skipped="0", failures="1"),
        ):
            with self.subTest(report=report), self.assertRaises(followup.NotEligible):
                followup.verify_owner_report("owner.xml", report)
        followup.verify_owner_report("owner.log", b"Ran 3 tests in 0.1s\n\nOK (skipped=1)\n")
        for report in (
            b"Ran 2 tests in 0.1s\n\nOK (skipped=2)\n",
            b"Ran 2 tests in 0.1s\n\nOK (expected failures=2)\n",
            b"Ran 2 tests in 0.1s\n\nOK (skipped=1, skipped=1)\n",
            b"Ran 2 tests in 0.1s\n\nFAILED (errors=1)\n",
        ):
            with self.subTest(report=report), self.assertRaises(followup.NotEligible):
                followup.verify_owner_report("owner.log", report)

    def test_resolved_signal_supports_same_repository_main_review(self):
        self.record["base"]["ref"] = "main"
        self.pr["base"]["ref"] = "main"
        self.job["steps"] = [{"name": followup.RESOLVED_SIGNAL, "conclusion": "success"}]
        with patch.object(followup, "api", side_effect=self.api):
            context = followup.resolve(self.repo, "123:1")
        self.assertEqual(context["route"], "resolved")
        self.job["steps"].append({"name": followup.SIGNAL, "conclusion": "success"})
        with patch.object(followup, "api", side_effect=self.api):
            with self.assertRaisesRegex(followup.NotEligible, "Mixed"):
                followup.resolve(self.repo, "123:1")

    def test_resolved_request_routes_only_selected_work(self):
        plan = {
            "repository": self.repo, "head_repository": self.repo,
            "run_id": 123, "run_attempt": 1, "ref": "issue/45-test",
            "source_sha": self.source, "event": "pull_request", "head_sha": self.head,
            "steps": {"step0185": ["unit"]}, "module_names": ["build"],
            "module_static_names": [], "pages_preview": True,
            "module_mode": "source",
        }
        with patch.object(followup, "request_once") as request:
            followup.dispatch_resolved(self.repo, plan)
            request.assert_called_once_with(
                self.repo, plan, "module-tests.yml", "dev",
                "Packages after 123:1", parent_run="123:1",
            )
            request.reset_mock()
            followup.deliver(self.repo, plan, "124:1")
            request.assert_called_once_with(
                self.repo, plan, "pages.yml", plan["ref"],
                "Pages preview after 123:1", lane="preview", parent_run="123:1",
            )
            request.reset_mock()
            plan.update(module_names=[], pages_preview=False)
            followup.dispatch_resolved(self.repo, plan)
            request.assert_not_called()
            plan.update(event="push", ref="dev", module_static_names=["archive"], module_mode="installed")
            followup.dispatch_resolved(self.repo, plan)
            request.assert_called_once_with(
                self.repo, plan, "module-tests.yml", "dev",
                "Packages after 123:1", parent_run="123:1",
            )
            request.reset_mock()
            followup.deliver(self.repo, plan, "124:1")
            request.assert_called_once_with(
                self.repo, plan, "publish-results.yml", "dev",
                "Publish results after 123:1", parent_run="123:1", module_run="124:1",
            )

    def test_manual_focused_permanent_result_never_publishes(self):
        plan = {
            "run_id": 123, "run_attempt": 1, "ref": "dev",
            "source_sha": self.source, "event": "workflow_dispatch",
            "steps": {"step0185": ["unit"]}, "module_names": [],
            "module_static_names": [], "module_mode": "source",
        }
        with patch.object(followup, "request_once") as request:
            followup.dispatch_resolved(self.repo, plan)
            request.assert_not_called()

    def test_duplicate_or_stale_parent_does_not_dispatch(self):
        plan = {
            "run_id": 123, "run_attempt": 1,
            "ref": "issue/45-test", "head_sha": self.head,
        }
        previous = {
            "id": 124, "event": "workflow_dispatch", "head_sha": self.head,
            "head_branch": plan["ref"], "display_title": "Packages after 123:1",
            "repository": {"full_name": self.repo},
            "head_repository": {"full_name": self.repo},
        }
        with patch.object(workflow, "request_workflow") as request:
            with patch.object(followup, "api", return_value=[{"workflow_runs": [previous]}]):
                followup.request_once(self.repo, plan, "module-tests.yml",
                                      plan["ref"], "Packages after 123:1", parent_run="123:1")
            request.assert_not_called()
            with patch.object(followup, "api", return_value=[{"workflow_runs": []}]), \
                 patch.object(followup, "load_parent_plan", return_value={**plan, "run_attempt": 2}):
                with self.assertRaisesRegex(followup.NotEligible, "changed"):
                    followup.request_once(self.repo, plan, "module-tests.yml",
                                          plan["ref"], "Packages after 123:1", parent_run="123:1")
            request.assert_not_called()
            with patch.object(followup, "api", return_value=[{"workflow_runs": []}]), \
                 patch.object(followup, "load_parent_plan", return_value=plan), \
                 patch.object(followup, "require_implementation") as implementation:
                followup.request_once(self.repo, plan, "module-tests.yml",
                                      plan["ref"], "Packages after 123:1", parent_run="123:1")
            implementation.assert_called_once_with(self.repo, "module-tests.yml", plan["ref"], self.head)
            request.assert_called_once_with(
                "module-tests.yml", plan["ref"], repository=self.repo,
                strict=True, parent_run="123:1",
            )

    def test_registration_only_and_unlisted_workflows_are_not_dispatched(self):
        def entry(data):
            return {"type": "file", "encoding": "base64", "size": len(data),
                    "content": base64.b64encode(data).decode()}

        for data in (b"# STUB\nname: Module Tests\n", b"name: Module Tests\n"):
            with patch.object(followup, "api", side_effect=[
                {"object": {"sha": self.head}}, entry(data),
            ]):
                if data.startswith(b"# STUB"):
                    with self.assertRaisesRegex(followup.NotEligible, "not been promoted"):
                        followup.require_implementation(self.repo, "module-tests.yml", "dev")
                else:
                    followup.require_implementation(self.repo, "module-tests.yml", "dev")
        with patch.object(followup, "api") as api:
            with self.assertRaisesRegex(followup.NotEligible, "not allowed"):
                followup.require_implementation(self.repo, "unknown.yml", "dev")
            api.assert_not_called()
        with patch.object(followup, "api", return_value={"object": {"sha": self.head}}):
            with self.assertRaisesRegex(followup.NotEligible, "moved"):
                followup.require_implementation(self.repo, "module-tests.yml", "dev", self.base)

    def test_nonpermanent_manual_plan_requires_owner(self):
        self.run.update(event="workflow_dispatch", actor={"login": "contributor"})
        with patch.object(followup, "api", side_effect=self.api):
            with self.assertRaisesRegex(followup.NotEligible, "repository owner"):
                followup.parent_context(self.repo, "123:1")

    def test_explicit_software_handoff_requires_successful_tests_and_exact_source(self):
        self.run.update(event="workflow_dispatch", status="in_progress", conclusion=None)
        self.job["steps"] = [{"name": followup.RESOLVED_SIGNAL, "conclusion": "success"}]
        dispatch = {"name": "dispatch-next", "run_id": 123, "run_attempt": 1,
                    "status": "in_progress", "conclusion": None}
        plan = {"source_sha": self.source}

        def api(repo, path, *, paginate=False):
            if "/jobs?" in path:
                return [{"jobs": [self.job, dispatch]}]
            return self.api(repo, path, paginate=paginate)

        with patch.object(followup, "api", side_effect=api), \
             patch.object(followup, "load_parent_plan", return_value=plan), \
             patch.object(followup, "dispatch_resolved") as request:
            with self.assertRaises(followup.NotEligible):
                followup.complete(self.repo, "123:1")
            with self.assertRaisesRegex(followup.NotEligible, "source differs"):
                followup.complete(self.repo, "123:1", source=self.head)
            request.assert_not_called()
            followup.complete(self.repo, "123:1", source=self.source)
            request.assert_called_once_with(self.repo, plan)
            dispatch["run_attempt"] = 2
            with self.assertRaisesRegex(followup.NotEligible, "identity differs"):
                followup.complete(self.repo, "123:1", source=self.source)

    def test_bootstrap_receiver_requires_reviewed_workflow_blob(self):
        plan = {
            "repository": self.repo, "head_repository": self.repo,
            "event": "pull_request", "ref": "issue/45-test", "head_sha": self.head,
        }
        with patch.object(followup, "BOOTSTRAP_PACKAGE_REF", ""), \
             patch.object(followup, "BOOTSTRAP_PACKAGE_BLOB", ""):
            self.assertEqual(followup.package_target(plan), ("dev", None))
        with patch.object(followup, "BOOTSTRAP_PACKAGE_REF", plan["ref"]), \
             patch.object(followup, "BOOTSTRAP_PACKAGE_BLOB", self.base):
            self.assertEqual(followup.package_target(plan), (plan["ref"], self.head))
            self.assertEqual(
                followup.package_target({**plan, "head_sha": self.source}),
                (plan["ref"], self.source),
            )
            self.assertEqual(
                followup.package_target({**plan, "head_repository": "fork/repo"}),
                ("dev", None),
            )
            self.assertEqual(
                followup.package_target({**plan, "ref": "issue/other"}), ("dev", None)
            )
            data = b"name: Module Tests\n"
            entry = {"type": "file", "encoding": "base64", "size": len(data),
                     "content": base64.b64encode(data).decode(), "sha": self.base}
            with patch.object(followup, "api", side_effect=[
                {"object": {"sha": self.head}}, entry,
            ]):
                followup.require_implementation(self.repo, "module-tests.yml", plan["ref"], self.head)
            with patch.object(followup, "api", side_effect=[
                {"object": {"sha": self.head}}, {**entry, "sha": self.source},
            ]):
                with self.assertRaisesRegex(followup.NotEligible, "reviewed blob"):
                    followup.require_implementation(self.repo, "module-tests.yml", plan["ref"], self.head)

    def test_completion_never_falls_back_when_resolved_plan_is_missing(self):
        self.job["steps"] = [{"name": followup.RESOLVED_SIGNAL, "conclusion": "success"}]
        with patch.object(followup, "api", side_effect=self.api), \
             patch.object(followup, "load_parent_plan", side_effect=ValueError("missing plan")), \
             patch.object(followup, "dispatch") as legacy, \
             patch.object(followup, "dispatch_resolved") as current:
            with self.assertRaisesRegex(ValueError, "missing plan"):
                followup.complete(self.repo, "123:1")
            legacy.assert_not_called()
            current.assert_not_called()

    def test_legacy_nonsoftware_completion_does_not_dispatch(self):
        for event in ("pull_request", "workflow_dispatch", "push"):
            self.run["event"] = event
            self.job["steps"] = []
            with patch.object(followup, "api", side_effect=self.api), \
                 patch.object(followup, "load_parent_plan") as load, \
                 patch.object(followup, "dispatch") as legacy, \
                 patch.object(followup, "dispatch_resolved") as current:
                followup.complete(self.repo, "123:1")
                load.assert_not_called()
                legacy.assert_not_called()
                current.assert_not_called()

    def test_exact_current_pr_source(self):
        with patch.object(followup, "api", side_effect=self.api):
            context = followup.resolve(self.repo, "123:1")
        self.assertEqual(context["source"], self.source)
        self.assertEqual(context["head_ref"], "issue/45-test")
        self.assertEqual(context["draft"], "true")

    def test_failed_or_stale_parent_cannot_dispatch(self):
        for target, key, value in (
            (self.run, "conclusion", "failure"),
            (self.run, "run_attempt", 2),
            (self.pr, "state", "closed"),
            (self.pr["head"], "sha", "d" * 40),
            (self.job, "conclusion", "failure"),
            (self.job, "steps", []),
        ):
            original = target[key]
            with self.subTest(key=key, value=value):
                target[key] = value
                with patch.object(followup, "api", side_effect=self.api):
                    with self.assertRaises(followup.NotEligible):
                        followup.resolve(self.repo, "123:1")
                target[key] = original

    def test_dispatch_does_not_wait(self):
        with patch.object(followup, "api", side_effect=self.api):
            context = followup.resolve(self.repo, "123:1")
        with patch.object(followup, "resolve", return_value=context):
            with patch.object(followup, "pages_changed", return_value=True):
                with patch.object(followup.subprocess, "run") as run:
                    followup.dispatch(self.repo, context)
        self.assertEqual(run.call_count, 2)
        for call, workflow, option in zip(
            run.call_args_list, ("ci.yml", "pages.yml"),
            ("module=all", "lane=preview"),
        ):
            self.assertEqual(call.args[0], [
                "gh", "workflow", "run", workflow, "--repo", self.repo,
                "--ref", "issue/45-test", "-f", option, "-f", "parent_run=123:1",
            ])
            self.assertTrue(call.kwargs["check"])

    def test_pages_path_filter_keeps_renames(self):
        context = {"pr": "45"}
        for row, expected in (
            ({"filename": "src/cbpf/model.py"}, False),
            ({"filename": "docs/x.md", "previous_filename": "site/x.html"}, True),
            ({"filename": "modules/pages/src/render.py"}, True),
        ):
            with patch.object(followup, "api", return_value=[[row]]):
                self.assertEqual(followup.pages_changed(self.repo, context), expected)


if __name__ == "__main__":
    unittest.main()
