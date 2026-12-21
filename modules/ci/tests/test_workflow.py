"""Check the workflow wiring without dispatching real GitHub jobs."""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from forge_dev_ci import workflow


class WorkflowTests(unittest.TestCase):
    def test_separate_package_workflow_contains_only_selection_and_matrix(self):
        root = Path(__file__).resolve().parents[3]
        config = yaml.safe_load(
            (root / ".github/workflows/module-tests.yml").read_text(encoding="utf-8")
        )
        self.assertEqual(config["name"], "Module Tests")
        self.assertEqual(set(config["jobs"]), {"module-select", "module-tests", "dispatch-next"})
        matrix = config["jobs"]["module-tests"]
        self.assertEqual(matrix["needs"], "module-select")
        self.assertFalse(matrix["strategy"]["fail-fast"])
        self.assertEqual(config["permissions"], {"contents": "read"})
        self.assertEqual(
            matrix["steps"][-1]["with"]["name"],
            "module-${{ matrix.module }}-a${{ github.run_attempt }}",
        )

    def test_explicit_dispatch_jobs_are_isolated_and_success_only(self):
        root = Path(__file__).resolve().parents[3] / ".github/workflows"
        for filename, needs in (
            ("ci.yml", "qualify-read-only"),
            ("module-tests.yml", ["module-select", "module-tests"]),
        ):
            with self.subTest(workflow=filename):
                job = yaml.safe_load((root / filename).read_text())["jobs"]["dispatch-next"]
                self.assertEqual(job["needs"], needs)
                self.assertEqual(job["permissions"], {"actions": "write"})
                self.assertNotIn("always()", job["if"])
                self.assertEqual(len(job["steps"]), 1)
                step = job["steps"][0]
                self.assertNotIn("uses", step)
                self.assertEqual(
                    step["run"],
                    'gh workflow run pr-follow-up.yml --ref main -f producer_run="$PRODUCER_RUN" -f source_sha="$SOURCE_SHA"',
                )
                self.assertIn("github.run_attempt", step["env"]["PRODUCER_RUN"])
        listener = yaml.safe_load((root / "pr-follow-up.yml").read_text())
        self.assertEqual(listener[True]["workflow_run"]["workflows"], ["Step qualification"])
        self.assertEqual(set(listener[True]["workflow_dispatch"]["inputs"]), {"producer_run", "source_sha"})
        self.assertIn("github.ref_name == 'main'", listener["jobs"]["dispatch"]["if"])

    def test_delivery_receivers_are_independent_and_guarded(self):
        root = Path(__file__).resolve().parents[3] / ".github/workflows"
        for filename, job_name in (
            ("publish-results.yml", "publish-results"),
            ("archive.yml", "archive-accepted"),
            ("publish-agent.yml", "publish-agent"),
        ):
            with self.subTest(workflow=filename):
                config = yaml.safe_load((root / filename).read_text())
                self.assertEqual(set(config["jobs"]), {job_name})
                job = config["jobs"][job_name]
                self.assertEqual(config["permissions"], {"contents": "read"})
                self.assertIn("github.ref_name == 'dev'", job["if"])
                self.assertEqual("github.ref_name == 'main'" in job["if"], filename == "publish-results.yml")
                self.assertNotIn("needs", job)
                self.assertEqual(job["permissions"]["contents"], "write")
                steps = job["steps"]
                self.assertFalse(steps[0]["with"]["persist-credentials"])
                self.assertEqual(steps[0]["with"]["ref"], "${{ github.sha }}")
                source = next(
                    i for i, step in enumerate(steps)
                    if step.get("with", {}).get("path") == "accepted-source"
                )
                self.assertTrue(any("identity" == step.get("id") for step in steps[:source]))
                for step in steps:
                    if "run" in step:
                        self.assertEqual(len(step["run"].splitlines()), 1)
        archive = yaml.safe_load((root / "archive.yml").read_text())["jobs"]["archive-accepted"]
        self.assertEqual(archive["concurrency"], {
            "group": "archive-steps", "cancel-in-progress": False,
        })
        self.assertEqual(archive["steps"][-1]["if"], "inputs.mode == 'automatic'")
        agent = yaml.safe_load((root / "publish-agent.yml").read_text())["jobs"]["publish-agent"]
        self.assertIn("always()", agent["steps"][-1]["if"])
        self.assertIn("steps.identity.outcome == 'success'", agent["steps"][-1]["if"])
        self.assertIn("inputs.software || steps.agent.outcome == 'success'", agent["steps"][-1]["if"])
        self.assertEqual(agent["steps"][-1]["run"], "python3 -m forge_dev_ci.delivery after-agent")

    def test_primary_workflow_contains_only_single_read_only_job(self):
        root = Path(__file__).resolve().parents[3]
        config = yaml.safe_load(
            (root / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        )
        self.assertEqual(config["name"], "Step qualification")
        self.assertEqual(set(config["jobs"]), {"qualify-read-only", "dispatch-next"})
        self.assertEqual(config["permissions"], {"contents": "read"})
        primary = config["jobs"]["qualify-read-only"]
        self.assertNotIn("needs", primary)
        self.assertEqual(primary["permissions"], {
            "contents": "read", "actions": "read", "pull-requests": "read",
        })
        self.assertFalse(primary["steps"][0]["with"]["persist-credentials"])
        for step in primary["steps"]:
            command = step.get("run", "")
            self.assertLessEqual(len(command.splitlines()), 1)
            self.assertNotIn("gh workflow run", command)
            self.assertNotIn("python3 -c ", command)
            self.assertNotIn("python -c ", command)
            self.assertNotIn("unittest discover", command)
        signal = primary["steps"][-1]
        self.assertEqual(signal["name"], "Resolved follow-up enabled")
        self.assertIn("success()", signal["if"])
        self.assertIn("build/test-plan.json", signal["if"])
        triggers = config[True]
        self.assertEqual(set(triggers), {"pull_request", "push", "workflow_dispatch"})
        inputs = triggers["workflow_dispatch"]["inputs"]
        self.assertEqual(set(inputs), {
            "mode", "integration_source", "adoption_artifact_id", "step",
            "layer", "run_strategy",
        })
        self.assertEqual(inputs["mode"]["options"], ["focused", "qualification"])
        for label in ("Draft", "Ready", "Manual software test", "integration"):
            self.assertIn(label, config["run-name"])

    def test_documentation_only_plan_and_permanent_adoption_stay_in_software_job(self):
        root = Path(__file__).resolve().parents[3]
        primary = yaml.safe_load((root / ".github/workflows/ci.yml").read_text())[
            "jobs"
        ]["qualify-read-only"]
        steps = primary["steps"]
        changes = next(step for step in steps if step.get("id") == "changes")
        self.assertEqual(changes["with"]["integration-source"], "${{ inputs.integration_source || '' }}")
        plan = next(step for step in steps if step.get("name") == "Resolve documentation-only plan")
        self.assertEqual(plan["run"], "python3 -m forge_dev_tools.test_plan")
        self.assertEqual(plan["if"], "steps.changes.outputs.software == 'false'")
        upload = next(step for step in steps if step.get("name") == "Retain documentation-only plan")
        self.assertEqual(upload["with"]["name"], "test-plan-a${{ github.run_attempt }}")
        qualify = next(step for step in steps if step.get("uses") == "./.github/actions/qualify")
        self.assertEqual(qualify["if"], "steps.changes.outputs.software == 'true'")
        self.assertIn("steps.adoption.outcome == 'success'", qualify["with"]["adoption-candidate"])
        action = yaml.safe_load((root / ".github/actions/software-changes/action.yml").read_text())
        self.assertEqual(len(action["runs"]["steps"]), 1)

    def test_independent_package_uses_verified_checkout_and_source_tooling(self):
        root = Path(__file__).resolve().parents[3]
        jobs = yaml.safe_load((root / ".github/workflows/module-tests.yml").read_text())["jobs"]
        select = jobs["module-select"]
        context = next(step for step in select["steps"] if step.get("id") == "context")
        self.assertEqual(context["run"], "python3 -m forge_dev_ci.pr_followup plan-context")
        self.assertEqual(select["outputs"]["source"], "${{ steps.selection.outputs.source }}")
        matrix = jobs["module-tests"]
        self.assertEqual(matrix["steps"][0]["with"]["ref"], "${{ needs.module-select.outputs.source }}")
        self.assertFalse(matrix["steps"][0]["with"]["persist-credentials"])
        command = next(step for step in matrix["steps"] if "run" in step)
        self.assertEqual(command["env"]["MODULE_MODE"], "${{ matrix.mode }}")
        self.assertEqual(command["env"]["MODULE_SUITE"], "${{ matrix.suite }}")
        self.assertEqual(command["env"]["MODULE_STATIC"], "${{ matrix.static }}")
        self.assertTrue(any("modules/{common,ci}" in step.get("run", "") for step in select["steps"]))
        self.assertFalse(any("pip install ./modules" in step.get("run", "") for step in select["steps"]))

    def test_archive_recovery_passes_exact_inputs_and_verifies_before_checkout(self):
        root = Path(__file__).resolve().parents[3]
        archive = yaml.safe_load((root / ".github/workflows/archive.yml").read_text())["jobs"]["archive-accepted"]
        self.assertEqual(archive["env"]["MODE"], "${{ inputs.mode }}")
        self.assertEqual(archive["env"]["SOURCE"], "${{ inputs.source_sha }}")
        self.assertEqual(archive["env"]["EVIDENCE"], "${{ inputs.evidence_sha }}")
        steps = archive["steps"]
        commands = [step.get("run", "") for step in steps]
        checkout = next(i for i, step in enumerate(steps) if step.get("with", {}).get("path") == "accepted-source")
        for operation in ("archive", "recovery"):
            self.assertLess(commands.index(f"python3 -m forge_dev_ci.delivery {operation}"), checkout)

    def test_history_dispatch_uses_exact_lane_and_step(self):
        for lane in ("main", "dev"):
            with self.subTest(lane=lane):
                with patch.dict(os.environ, {"STEP": "step0133"}):
                    with patch.object(sys, "argv", ["workflow.py", "history", lane]):
                        with patch.object(workflow, "request_workflow") as request:
                            workflow.main()
                            request.assert_called_once_with(
                                "history.yml", "main", mode="append",
                                lane=lane, step="step0133",
                            )

    def test_downstream_dispatch_failure_is_a_warning(self):
        with patch.dict(os.environ, {"GITHUB_REPOSITORY": "owner/repo"}):
            with patch.object(workflow.subprocess, "run") as run:
                run.side_effect = subprocess.CalledProcessError(1, ["gh"])
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    workflow.request_workflow("pages.yml", "main", lane="dev")
                run.assert_called_once_with(
                    [
                        "gh", "workflow", "run", "pages.yml", "--ref", "main",
                        "--repo", "owner/repo", "-f", "lane=dev",
                    ],
                    check=True,
                )
                self.assertIn("::warning::pages.yml", output.getvalue())

    def test_extended_uses_only_primary_manifest_and_exact_input(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, scope in (("step0001", "primary"), ("step0002", "extended")):
                path = root / "build" / name / "manifest.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({"step": name, "native_scope": scope}))
            env = {
                "GITHUB_REF_NAME": "dev",
                "GITHUB_SHA": "a" * 40,
                "EVIDENCE_SHA": "b" * 40,
            }
            with patch.dict(os.environ, env):
                with patch.object(workflow, "request_workflow") as request:
                    workflow.request_extended(root)
                    request.assert_called_once_with(
                        "extended-models.yml", "dev",
                        source_sha=env["GITHUB_SHA"], step="step0001",
                        evidence_sha=env["EVIDENCE_SHA"],
                    )

    def test_resolved_owner_scope_allows_static_only_without_suite(self):
        with patch.dict(os.environ, {
            "MODULE_PLAN_DIGEST": "sha256:" + "a" * 64,
            "MODULE_STATIC": "true", "MODULE_SUITE": "false",
        }):
            self.assertEqual(workflow.owner_checks(), ["static"])
            os.environ["MODULE_SUITE"] = "true"
            self.assertEqual(workflow.owner_checks(), ["static", "tests"])
            os.environ["MODULE_SUITE"] = "false"
            os.environ["MODULE_STATIC"] = "false"
            with self.assertRaises(ValueError):
                workflow.owner_checks()

    def test_module_test_preserves_installation_and_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            env = {
                "MODULE": "pages", "RUNNER": "pytest", "MODULE_MODE": "installed",
                "PACKAGES": "./modules/common ./modules/pages[test]",
                "RUNNER_TEMP": directory,
            }
            with patch.dict(os.environ, env):
                with patch.object(workflow.venv, "EnvBuilder"):
                    with patch.object(workflow.subprocess, "run") as run:
                        run.side_effect = [
                            None, None, None,
                            subprocess.CalledProcessError(1, ["pytest"]),
                        ]
                        with self.assertRaises(subprocess.CalledProcessError):
                            workflow.run_module_tests(root)
                        commands = [call.args[0][1:] for call in run.call_args_list]
                        self.assertEqual(commands[0], [
                            "-m", "pip", "install",
                            "./modules/common", "./modules/pages[test]",
                        ])
                        self.assertEqual(commands[1], ["-m", "pip", "check"])
                        self.assertIn("forge_dev_tools.runner", commands[2][-1])
                        self.assertEqual(commands[3][:4], [
                            "-m", "pytest", "modules/pages/tests", "-q",
                        ])
                        self.assertTrue(commands[3][-1].endswith("pages.xml"))
                        self.assertTrue(all(call.kwargs["check"] for call in run.call_args_list))

    def test_source_module_uses_only_exact_source_roots(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            expected = os.pathsep.join(str(root / p / "src") for p in (
                "modules/common", "modules/pages",
            ))
            env = {
                "MODULE": "pages", "RUNNER": "pytest", "MODULE_MODE": "source",
                "PACKAGES": "./modules/common ./modules/pages[test]",
                "RUNNER_TEMP": directory, "PYTHONPATH": "unrelated",
            }
            commands = []

            def execute(command, **kwargs):
                commands.append((command, dict(kwargs["env"])))
                if "source_setup.py" in command[2]:
                    Path(command[command.index("--github-env") + 1]).write_text(
                        f"PYTHONPATH={expected}\n", encoding="utf-8"
                    )

            with patch.dict(os.environ, env):
                with patch.object(workflow.venv, "EnvBuilder"):
                    with patch.object(workflow.subprocess, "run", side_effect=execute):
                        workflow.run_module_tests(root)
            self.assertEqual(commands[0][0][-2:], [
                "./modules/common", "./modules/pages",
            ])
            self.assertNotIn("PYTHONPATH", commands[0][1])
            self.assertEqual(commands[1][0][1:], ["-m", "pip", "check"])
            self.assertIn("forge_dev_tools.runner", commands[2][0][-1])
            self.assertEqual(commands[3][0][1:4], ["-m", "pytest", "modules/pages/tests"])
            self.assertTrue(all(
                command_env["PYTHONPATH"] == expected
                for _, command_env in commands[1:]
            ))

    def test_source_module_rejects_unexpected_import_roots(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            env = {
                "MODULE": "ci", "RUNNER": "unittest", "MODULE_MODE": "source",
                "PACKAGES": "./modules/ci", "RUNNER_TEMP": directory,
            }

            def execute(command, **kwargs):
                Path(command[command.index("--github-env") + 1]).write_text(
                    "PYTHONPATH=unexpected\n", encoding="utf-8"
                )

            with patch.dict(os.environ, env):
                with patch.object(workflow.venv, "EnvBuilder"):
                    with patch.object(workflow.subprocess, "run", side_effect=execute):
                        with self.assertRaisesRegex(ValueError, "Unexpected module source roots"):
                            workflow.run_module_tests(root)

    def test_invalid_module_mode_is_rejected_before_setup(self):
        with patch.dict(os.environ, {
            "MODULE": "ci", "RUNNER": "unittest", "MODULE_MODE": "invalid",
        }):
            with patch.object(workflow.venv, "EnvBuilder") as builder:
                with self.assertRaisesRegex(ValueError, "Unknown module test mode"):
                    workflow.run_module_tests(Path.cwd())
                builder.assert_not_called()

    def test_unittest_failure_is_not_hidden_by_log_capture(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            env = {
                "MODULE": "ci", "RUNNER": "unittest", "MODULE_MODE": "installed",
                "PACKAGES": "./modules/ci", "RUNNER_TEMP": directory,
            }
            with patch.dict(os.environ, env):
                with patch.object(workflow.venv, "EnvBuilder"):
                    with patch.object(workflow.subprocess, "run"):
                        with patch.object(workflow.subprocess, "Popen") as popen:
                            process = popen.return_value.__enter__.return_value
                            process.stdout = iter(["failed test\n"])
                            process.wait.return_value = 1
                            process.returncode = 1
                            with self.assertRaises(subprocess.CalledProcessError):
                                workflow.run_module_tests(root)
                            self.assertEqual(
                                (root / "build/module-tests/ci.log").read_text(),
                                "failed test\n",
                            )


if __name__ == "__main__":
    unittest.main()
