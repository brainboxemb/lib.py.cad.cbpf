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
                verify.assert_called_once_with(self.repo, self.plan, module_run)
            else:
                verify.assert_not_called()
            return result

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
