"""Exercise trusted workflow routing without any GitHub mutations."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, call, patch

from forge_dev_merge_policy import workflow

REPO = "owner/repo"
SHA = "a" * 40


class DispatchGrammarTests(unittest.TestCase):
    def test_exact_allowed_commands(self) -> None:
        cases = {
            "/history bootstrap main": ("history.yml", {"mode": "bootstrap", "lane": "main"}),
            "/history bootstrap dev": ("history.yml", {"mode": "bootstrap", "lane": "dev"}),
            "/history append dev step0133": (
                "history.yml", {"mode": "append", "lane": "dev", "step": "step0133"}
            ),
            "/history current main": ("pages.yml", {"lane": "main"}),
            "/history current dev": ("pages.yml", {"lane": "dev"}),
            "/maintenance contracts all": ("maintenance.yml", {"operation": "contracts"}),
            "/maintenance verify all": (
                "maintenance.yml", {"operation": "verify", "step": "all"}
            ),
            "/maintenance qualify step0001": (
                "maintenance.yml", {"operation": "qualify", "step": "step0001"}
            ),
            "/maintenance publish step0133": (
                "maintenance.yml", {"operation": "publish", "step": "step0133"}
            ),
            "/build main qualification": ("ci.yml", {"mode": "qualification"}),
            "/build dev all-steps": ("maintenance.yml", {"operation": "qualify", "step": "all"}),
            "/build main all-steps": ("maintenance.yml", {"operation": "qualify", "step": "all"}),
        }
        for body, (name, inputs) in cases.items():
            with self.subTest(body=body):
                command = workflow.parse_owner_request(body)
                self.assertEqual((command.workflow, command.ref), (name, "main"))
                self.assertEqual(command.inputs, inputs)

    def test_explicit_development_qualification(self) -> None:
        command = workflow.parse_owner_request("/build dev qualification")
        self.assertEqual((command.workflow, command.ref), ("ci.yml", "dev"))
        self.assertEqual(command.inputs, {"mode": "qualification"})
        event = {
            "action": "created",
            "issue": {"number": 7},
            "comment": {"user": {"login": "owner"}, "body": "/build dev qualification"},
        }
        self.assertEqual(
            workflow.parse_dispatch_event(REPO, "owner", "issue_comment", event),
            command,
        )
        with self.assertRaises(ValueError):
            workflow.parse_dispatch_event(REPO, "other", "issue_comment", event)

    def test_archive_recovery_is_exact_and_development_only(self) -> None:
        evidence = "b" * 40
        command = workflow.parse_owner_request(f"/build dev archive {SHA} {evidence}")
        self.assertEqual((command.workflow, command.ref), ("ci.yml", "dev"))
        self.assertEqual(
            command.inputs,
            {"mode": "archive", "source_sha": SHA, "evidence_sha": evidence},
        )

    def test_archive_dispatch_switches_only_with_accepted_dev_contract(self) -> None:
        body = f"/build dev archive {SHA} {'b' * 40}"
        event = {
            "action": "created",
            "issue": {"number": 7},
            "comment": {"user": {"login": "owner"}, "body": body},
        }
        original = workflow.parse_owner_request(body)
        with patch.object(workflow, "request", return_value={"object": {"sha": SHA}}), \
             patch.object(workflow, "repository_text", return_value="jobs:\n  archive-accepted:\n") as read, \
             patch.object(workflow, "require_ref") as fresh:
            self.assertEqual(
                workflow.parse_dispatch_event(REPO, "owner", "issue_comment", event),
                original,
            )
            read.assert_called_once_with(REPO, ".github/workflows/ci.yml", SHA)
            fresh.assert_called_once_with(REPO, "dev", SHA)
        with patch.object(workflow, "request", return_value={"object": {"sha": SHA}}), \
             patch.object(workflow, "repository_text", side_effect=[
                 "jobs:\n  qualify-read-only:\n", "jobs:\n  archive-accepted:\n",
             ]) as read, patch.object(workflow, "require_ref") as fresh:
            command = workflow.parse_dispatch_event(REPO, "owner", "issue_comment", event)
            self.assertEqual((command.workflow, command.ref), ("archive.yml", "dev"))
            self.assertEqual(command.inputs, original.inputs)
            self.assertEqual(read.call_args_list, [
                call(REPO, ".github/workflows/ci.yml", SHA),
                call(REPO, ".github/workflows/archive.yml", SHA),
            ])
            fresh.assert_called_once_with(REPO, "dev", SHA)

    def test_rejects_malformed_or_extended_commands(self) -> None:
        for body in (
            "/history append dev step133",
            "/history bootstrap exp",
            "/history current dev\n",
            "/maintenance verify all ",
            "/maintenance contracts step0001",
            "/build exp qualification",
            "/build dev qualification extra",
            "/build dev qualification; echo injected",
            f"/build main archive {SHA} {SHA}",
            f"/build dev archive {SHA} main",
            f"/build dev archive {SHA} {SHA}; echo injected",
            f"/build dev archive {SHA} {SHA} extra",
            "/build main all-steps; echo injected",
            "/merge",
        ):
            with self.subTest(body=body), self.assertRaises(ValueError):
                workflow.parse_owner_request(body)

    def test_event_requires_owner_and_non_pr_created_comment(self) -> None:
        event = {
            "action": "created",
            "issue": {"number": 7},
            "comment": {"user": {"login": "owner"}, "body": "/history current dev"},
        }
        self.assertEqual(
            workflow.parse_dispatch_event(REPO, "owner", "issue_comment", event).inputs,
            {"lane": "dev"},
        )
        for actor, name, changed in (
            ("other", "issue_comment", event),
            ("owner", "pull_request", event),
            ("owner", "issue_comment", {**event, "action": "edited"}),
            ("owner", "issue_comment", {**event, "issue": {"pull_request": {"url": "pr"}}}),
            ("owner", "issue_comment", {
                **event, "comment": {**event["comment"], "user": {"login": "other"}}
            }),
        ):
            with self.subTest(actor=actor, name=name), self.assertRaises(ValueError):
                workflow.parse_dispatch_event(REPO, actor, name, changed)


class QualificationWorkflowTests(unittest.TestCase):
    def test_merged_revision_requires_exact_current_permanent_tip(self) -> None:
        pr = {"merged": True, "base": {"ref": "dev"}, "merge_commit_sha": SHA}
        with patch.object(workflow, "request", return_value=pr), patch.object(
            workflow, "require_ref"
        ) as fresh:
            self.assertEqual(workflow.merged_revision(REPO, 7), ("dev", SHA, False))
            fresh.assert_called_once_with(REPO, "dev", SHA)
            pr["base"]["ref"] = "exp"
            self.assertIsNone(workflow.merged_revision(REPO, 7))
            self.assertEqual(fresh.call_count, 1)
            pr["merged"] = False
            with self.assertRaises(ValueError):
                workflow.merged_revision(REPO, 7)

    def test_promotion_identifies_synchronized_development_lane(self) -> None:
        pr = {
            "merged": True,
            "base": {"ref": "main"},
            "head": {"ref": "dev"},
            "merge_commit_sha": SHA,
        }
        with patch.object(workflow, "request", return_value=pr), patch.object(
            workflow, "require_ref"
        ) as fresh:
            self.assertEqual(workflow.merged_revision(REPO, 7), ("main", SHA, True))
            fresh.assert_called_once_with(REPO, "main", SHA)
            pr["head"]["ref"] = "issue/933-repair"
            self.assertEqual(workflow.merged_revision(REPO, 7), ("main", SHA, False))

    def test_markdown_only_merge_does_not_dispatch(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory)
            with patch.object(
                workflow.subprocess, "check_output",
                side_effect=[SHA + "\n", b"docs/a.md\0"] * 2
            ), patch.object(workflow, "require_ref") as fresh, patch.object(
                workflow.subprocess, "run"
            ) as dispatch:
                workflow.dispatch_qualification(REPO, source, "dev", SHA, "99")
                fresh.assert_not_called()
                dispatch.assert_not_called()
                workflow.dispatch_qualification(
                    REPO, source, "main", SHA, "", synchronized_dev=True
                )
                fresh.assert_not_called()
                dispatch.assert_not_called()

    def test_resolved_integration_dispatches_docs_only_without_adoption(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory)
            ci = source / ".github/workflows/ci.yml"
            ci.parent.mkdir(parents=True)
            ci.write_text("      integration_source:\n      adoption_artifact_id:\n      - name: Resolved follow-up enabled\n")
            with patch.object(
                workflow.subprocess, "check_output",
                side_effect=[SHA + "\n", b"docs/a.md\0"],
            ), patch.object(workflow, "require_ref") as fresh, patch.object(
                workflow.subprocess, "run"
            ) as dispatch:
                workflow.dispatch_qualification(REPO, source, "dev", SHA, "99")
                fresh.assert_called_once_with(REPO, "dev", SHA)
                dispatch.assert_called_once_with(
                    [
                        "gh", "workflow", "run", "ci.yml", "--repo", REPO,
                        "--ref", "dev", "-f", "mode=qualification",
                        "-f", f"integration_source={SHA}",
                    ],
                    check=True,
                )

    def test_wrong_source_rejected_before_dispatch(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(
                workflow.subprocess, "check_output", return_value="b" * 40
            ), patch.object(workflow.subprocess, "run") as dispatch:
                with self.assertRaises(ValueError):
                    workflow.dispatch_qualification(REPO, Path(directory), "dev", SHA, "")
                dispatch.assert_not_called()

    def test_adoption_dispatch_and_fallback_preserve_exact_inputs(self) -> None:
        base = [
            "gh", "workflow", "run", "ci.yml", "--repo", REPO,
            "--ref", "dev", "-f", "mode=qualification",
        ]
        for adoption_success in (True, False):
            with self.subTest(adoption_success=adoption_success), tempfile.TemporaryDirectory() as directory:
                source = Path(directory)
                ci = source / ".github/workflows/ci.yml"
                ci.parent.mkdir(parents=True)
                ci.write_text("      adoption_artifact_id:\n")
                with patch.object(
                    workflow.subprocess, "check_output",
                    side_effect=[SHA + "\n", b"src/file.py\0"],
                ), patch.object(workflow, "require_ref") as fresh, patch.object(
                    workflow.subprocess, "run",
                    return_value=Mock(returncode=0 if adoption_success else 1),
                ) as dispatch:
                    workflow.dispatch_qualification(REPO, source, "dev", SHA, "99")
                    fresh.assert_called_once_with(REPO, "dev", SHA)
                    expected = [call([*base, "-f", "adoption_artifact_id=99"], check=False)]
                    if not adoption_success:
                        expected.append(call(base, check=True))
                    self.assertEqual(dispatch.call_args_list, expected)

    def test_main_issue_merge_dispatches_only_stable_lane(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(
                workflow.subprocess, "check_output", side_effect=[SHA, b"ci.yml\0"]
            ), patch.object(workflow, "require_ref") as fresh, patch.object(
                workflow.subprocess, "run"
            ) as dispatch:
                workflow.dispatch_qualification(REPO, Path(directory), "main", SHA, "")
                fresh.assert_called_once_with(REPO, "main", SHA)
                dispatch.assert_called_once_with(
                    ["gh", "workflow", "run", "ci.yml", "--repo", REPO,
                     "--ref", "main", "-f", "mode=qualification"],
                    check=True,
                )

    def test_promotion_dispatches_both_exact_lanes_without_adoption(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(
                workflow.subprocess, "check_output", side_effect=[SHA, b"ci.yml\0"]
            ), patch.object(workflow, "require_ref") as fresh, patch.object(
                workflow.subprocess, "run"
            ) as dispatch:
                workflow.dispatch_qualification(
                    REPO, Path(directory), "main", SHA, "99", synchronized_dev=True
                )
                self.assertEqual(
                    fresh.call_args_list, [call(REPO, "main", SHA), call(REPO, "dev", SHA)]
                )
                self.assertEqual(
                    dispatch.call_args_list,
                    [call(["gh", "workflow", "run", "ci.yml", "--repo", REPO,
                           "--ref", lane, "-f", "mode=qualification"], check=True)
                     for lane in ("main", "dev")],
                )

    def test_moved_development_lane_is_not_dispatched(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(
                workflow.subprocess, "check_output", side_effect=[SHA, b"ci.yml\0"]
            ), patch.object(
                workflow, "require_ref", side_effect=[None, ValueError("DEV moved")]
            ), patch.object(workflow.subprocess, "run") as dispatch:
                with self.assertRaisesRegex(ValueError, "DEV moved"):
                    workflow.dispatch_qualification(
                        REPO, Path(directory), "main", SHA, "", synchronized_dev=True
                    )
                dispatch.assert_called_once()
                self.assertIn("main", dispatch.call_args.args[0])

    def test_invalid_or_unsupported_adoption_falls_back_to_fresh(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with patch.object(
                workflow.subprocess, "check_output", side_effect=[SHA, b"ci.yml\0"]
            ), patch.object(workflow, "require_ref"), patch.object(
                workflow.subprocess, "run"
            ) as dispatch:
                workflow.dispatch_qualification(REPO, Path(directory), "dev", SHA, "99")
                dispatch.assert_called_once()
                self.assertNotIn("adoption_artifact_id=99", dispatch.call_args.args[0])
                self.assertTrue(dispatch.call_args.kwargs["check"])


class TrustedWorkflowBoundaryTests(unittest.TestCase):
    def test_workflow_never_executes_accepted_source_or_checks_out_in_dispatch(self) -> None:
        path = Path(__file__).resolve().parents[3] / ".github/workflows/merge-policy.yml"
        text = path.read_text()
        qualification = text.split("\n  qualification:\n", 1)[1].split(
            "\n  parse-dispatch:\n", 1
        )[0]
        parser, dispatch = text.split("\n  parse-dispatch:\n", 1)[1].split(
            "\n  dispatch:\n", 1
        )
        self.assertIn("ref: ${{ github.sha }}", qualification)
        self.assertIn("path: workflow-source", qualification)
        self.assertIn("path: accepted-source", qualification)
        self.assertIn("ACCEPTED_SOURCE: accepted-source", qualification)
        self.assertIn("SYNCHRONIZED_DEV: ${{ steps.merged.outputs.synchronized_dev }}", qualification)
        self.assertEqual(
            qualification.count("PYTHONPATH: workflow-source/modules/merge-policy/src"), 2
        )
        self.assertNotIn("PYTHONPATH: accepted-source", qualification)
        self.assertIn("permissions:\n      contents: read\n", parser)
        self.assertNotIn("actions: write", parser)
        self.assertIn("ref: ${{ github.sha }}", parser)
        self.assertIn("needs: parse-dispatch", dispatch)
        self.assertIn("permissions:\n      actions: write\n", dispatch)
        self.assertNotIn("checkout@", dispatch)
        self.assertIn("needs.parse-dispatch.outputs.inputs", dispatch)
        self.assertNotIn("run: |", text)


if __name__ == "__main__":
    unittest.main()
