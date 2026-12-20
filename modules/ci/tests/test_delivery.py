"""Test the permanent evidence receiver without publishing any Git refs."""

import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci import delivery, pr_followup


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.repo = "owner/repo"
        self.plan = {
            "schema": 1, "repository": self.repo, "run_id": 123, "run_attempt": 2,
            "ref": "dev", "event": "push", "pr": None, "draft": False,
            "source_sha": "a" * 40, "head_sha": "a" * 40, "base_sha": "b" * 40,
            "tree_sha": "c" * 40, "request_source": "ci.yml",
            "steps": {"step0185": ["unit"]}, "library_tests": [],
            "module_mode": "installed", "module_names": ["ci"],
            "module_static_names": [],
        }
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as archive:
            archive.writestr(
                "summary.json",
                json.dumps({"source_sha": self.plan["source_sha"], "mode": "qualification"}),
            )
            archive.writestr(
                "step0185/manifest.json",
                json.dumps({"source_sha": self.plan["source_sha"]}),
            )
        self.archive = stream.getvalue()
        self.run = {
            "id": 123, "head_branch": "dev", "head_sha": "a" * 40,
            "repository": {"id": 7}, "head_repository": {"id": 7},
        }
        self.artifact = {
            "name": "step-evidence-a2", "id": 9, "expired": False,
            "size_in_bytes": len(self.archive),
            "digest": "sha256:" + hashlib.sha256(self.archive).hexdigest(),
            "workflow_run": {
                "id": 123, "repository_id": 7, "head_repository_id": 7,
                "head_branch": "dev", "head_sha": "a" * 40,
            },
        }
        self.report = b"Ran 5 tests in 0.1s\n\nOK\n"
        self.verified = {
            "plan": {"parent_run": "123:2"},
            "results": {"ci": {
                "receipt": {"owner": "ci", "result": "passed"},
                "reports": {"ci.log": self.report},
                "artifact_id": 11, "digest": "sha256:" + "f" * 64,
            }},
        }

    def prepare(self, output, *, plans=None, module_run="124:1"):
        with patch.object(pr_followup, "load_parent_plan",
                          side_effect=plans or [self.plan, self.plan]), \
             patch.object(pr_followup, "parent_context",
                          return_value=(self.run, self.plan)), \
             patch.object(pr_followup, "verify_module_results",
                          return_value=self.verified) as verify, \
             patch.object(pr_followup, "api",
                          return_value=[{"artifacts": [self.artifact]}]), \
             patch.object(delivery.subprocess, "check_output",
                          return_value=self.archive):
            result = delivery.prepare_publication(
                self.repo, "123:2", module_run, output
            )
            if module_run:
                verify.assert_called_once_with(self.repo, self.plan, module_run, allow_handoff=True)
            else:
                verify.assert_not_called()
            return result

    def test_manual_recovery_checks_accepted_ancestry_before_checkout(self):
        source, evidence = "a" * 40, "d" * 40
        with patch.object(delivery, "require_ancestor") as ancestry:
            delivery.validate_recovery(self.repo, "", source, evidence)
            self.assertEqual(
                [call.args for call in ancestry.call_args_list],
                [
                    (self.repo, source, "heads/dev"),
                    (self.repo, evidence, "heads/build/dev"),
                ],
            )
            ancestry.reset_mock()
            with self.assertRaisesRegex(pr_followup.NotEligible, "no automatic parent"):
                delivery.validate_recovery(self.repo, "123:2", source, evidence)
            ancestry.assert_not_called()
            ancestry.side_effect = pr_followup.NotEligible("Candidate source")
            with self.assertRaisesRegex(pr_followup.NotEligible, "Candidate"):
                delivery.validate_recovery(self.repo, "", source, evidence)
            ancestry.assert_called_once_with(self.repo, source, "heads/dev")

    def test_published_evidence_requires_exact_parent_and_build_ancestry(self):
        evidence, tip = "d" * 40, "e" * 40
        published = dict(self.plan)
        responses = {
            "git/ref/heads/build/dev": {"object": {"sha": tip}},
            f"compare/{evidence}...{tip}": {"status": "ahead"},
            f"git/commits/{evidence}": {"tree": {"sha": "a" * 40}},
            f"git/trees/{'a' * 40}": {
                "tree": [{"path": "module-evidence", "type": "tree", "sha": "b" * 40}]
            },
            f"git/trees/{'b' * 40}": {
                "tree": [{"path": "current", "type": "tree", "sha": "c" * 40}]
            },
            f"git/trees/{'c' * 40}": {
                "tree": [{"path": "test-plan.json", "type": "blob"}]
            },
        }
        def api(repo, path):
            return responses[path]
        with patch.object(pr_followup, "api", side_effect=api), \
             patch.object(delivery, "read_published_plan", return_value=published):
            self.assertEqual(
                delivery.require_published(self.repo, self.plan, evidence), "current"
            )
            published["run_attempt"] = 1
            with self.assertRaisesRegex(pr_followup.NotEligible, "does not bind"):
                delivery.require_published(self.repo, self.plan, evidence)
            responses[f"compare/{evidence}...{tip}"]["status"] = "diverged"
            with self.assertRaisesRegex(pr_followup.NotEligible, "not retained"):
                delivery.require_published(self.repo, self.plan, evidence)

    def test_archive_and_agent_use_verified_published_plan(self):
        evidence = "d" * 40
        self.plan["tree_sha"] = "c" * 40
        source = self.plan["source_sha"]
        with patch.object(delivery, "permanent_plan", return_value=self.plan), \
             patch.object(delivery, "require_published", return_value="current"):
            delivery.validate_delivery(
                self.repo, "123:2", source, evidence, archive=False, software=True
            )
            with self.assertRaisesRegex(pr_followup.NotEligible, "Ordinary"):
                delivery.validate_delivery(
                    self.repo, "123:2", source, evidence, archive=True, software=True
                )
        tag = "e" * 40
        snapshot = {
            "parents": [{"sha": "f" * 40}, {"sha": source}],
            "tree": {"sha": self.plan["tree_sha"]},
            "message": f"Archive step0185\n\nAccepted source {source}\nEvidence {evidence}",
        }
        def api(repo, path):
            if path == "git/ref/tags/snapshot/step0185":
                return {"object": {"type": "commit", "sha": tag}}
            if path == f"git/commits/{tag}":
                return snapshot
            if path == "git/ref/heads/archive/steps":
                return {"object": {"sha": tag}}
            raise AssertionError(path)
        with patch.object(delivery, "permanent_plan", return_value=self.plan), \
             patch.object(delivery, "require_published", return_value="step0185"), \
             patch.object(pr_followup, "api", side_effect=api):
            delivery.validate_delivery(
                self.repo, "123:2", source, evidence, archive=True, software=True
            )
            delivery.validate_delivery(
                self.repo, "123:2", source, evidence, archive=False, software=True
            )
            snapshot["parents"][1]["sha"] = "0" * 40
            with self.assertRaisesRegex(pr_followup.NotEligible, "Required archive"):
                delivery.validate_delivery(
                    self.repo, "123:2", source, evidence, archive=False, software=True
                )

    def test_documentation_delivery_never_uses_product_evidence(self):
        source = self.plan["source_sha"]
        self.plan.update(steps={}, module_names=[], module_static_names=[])
        with patch.object(delivery, "permanent_plan", return_value=self.plan), \
             patch.object(delivery, "require_published") as verify:
            delivery.validate_delivery(
                self.repo, "123:2", source, "", archive=False, software=False
            )
            with self.assertRaisesRegex(pr_followup.NotEligible, "documentation"):
                delivery.validate_delivery(
                    self.repo, "123:2", source, "d" * 40, archive=False, software=False
                )
            verify.assert_not_called()

    def test_exact_attempt_and_package_reports_are_staged_together(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "staged"
            self.assertEqual(self.prepare(output), self.plan)
            modules = output / "module-evidence"
            self.assertEqual(json.loads((modules / "test-plan.json").read_text()), self.plan)
            self.assertEqual((modules / "owners/ci/ci.log").read_bytes(), self.report)
            records = json.loads((modules / "artifacts.json").read_text())
            self.assertEqual(records["product"]["artifact_id"], 9)
            self.assertEqual(records["modules"]["ci"]["artifact_id"], 11)
            self.assertTrue((output / "step0185/manifest.json").is_file())

    def test_stale_parent_never_leaves_a_publication_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "staged"
            with self.assertRaisesRegex(pr_followup.NotEligible, "changed"):
                self.prepare(output, plans=[self.plan, {**self.plan, "run_attempt": 3}])
            self.assertFalse(output.exists())

    def test_wrong_attempt_artifact_is_rejected(self):
        self.artifact["name"] = "step-evidence"
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "staged"
            with self.assertRaisesRegex(ValueError, "step-evidence-a2"):
                self.prepare(output)
            self.assertFalse(output.exists())

    def test_package_result_is_required_only_if_selected(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "staged"
            with self.assertRaisesRegex(pr_followup.NotEligible, "selection"):
                self.prepare(output, module_run="")
            self.assertFalse(output.exists())
            self.plan["module_names"] = []
            self.prepare(output, module_run="")
            self.assertEqual(
                sorted(item.name for item in (output / "module-evidence").iterdir()),
                ["test-plan.json"],
            )


if __name__ == "__main__":
    unittest.main()
