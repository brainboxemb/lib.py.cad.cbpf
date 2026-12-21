"""Exercise the change guard with real commits, not invented file lists."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci.classify import main, needs_build
from forge_dev_tools.change_paths import changed_paths


class ChangeGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        old = Path.cwd()
        self.addCleanup(os.chdir, old)
        os.chdir(self.temp.name)
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.base = self.commit("main.py", "x = 1")
        self.branch = self.git("branch", "--show-current")

    def git(self, *args):
        return subprocess.check_output(["git", *args], text=True).strip()

    def commit(self, path, value):
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value)
        self.git("add", "-A")
        self.git("commit", "-qm", path)
        return self.git("rev-parse", "HEAD")

    def pr(self, base, head, *, draft=False, action="opened", before=None):
        return {
            "action": action,
            "before": before,
            "pull_request": {
                "draft": draft,
                "base": {"sha": base},
                "head": {"sha": head},
            },
        }

    def test_push_markdown_only_and_executable_contract(self):
        doc = self.commit("AGENTS.md", "guidance")
        self.assertFalse(needs_build("push", {"before": self.base, "after": doc}))
        contract = self.commit("step0082/api/contract.yml", "schema: 1")
        self.assertTrue(needs_build("push", {"before": doc, "after": contract}))

    def test_integration_dispatch_compares_exact_first_parent_only(self):
        doc = self.commit("README.md", "documentation")
        event = {"inputs": {"mode": "qualification"}}
        with patch.dict(os.environ, {"GITHUB_REF_NAME": "dev"}):
            self.assertFalse(needs_build("workflow_dispatch", event, integration_source=doc))
            self.assertTrue(needs_build("workflow_dispatch", {}))
            with self.assertRaisesRegex(ValueError, "checkout differs"):
                needs_build("workflow_dispatch", event, integration_source=self.base)
            code = self.commit("main.py", "x = 2")
            self.assertTrue(needs_build("workflow_dispatch", event, integration_source=code))
            with self.assertRaisesRegex(ValueError, "permanent source"):
                needs_build("pull_request", {}, integration_source=code)
        with patch.dict(os.environ, {"GITHUB_REF_NAME": "issue/7"}):
            with self.assertRaisesRegex(ValueError, "permanent source"):
                needs_build("workflow_dispatch", event, integration_source=code)

    def test_docs_only_pr_excludes_unrelated_base_changes(self):
        self.git("checkout", "-qb", "docs")
        head = self.commit("docs/plan.md", "new plan")
        self.git("checkout", "-q", self.branch)
        base = self.commit("main.py", "x = 2")
        self.git("merge", "--no-ff", "-qm", "merge docs", "docs")
        self.assertFalse(needs_build("pull_request", self.pr(base, head)))

    def test_draft_docs_update_but_ready_code_pr_qualifies(self):
        self.git("checkout", "-qb", "feature")
        code = self.commit("main.py", "x = 2")
        head = self.commit("docs/plan.md", "plan")
        self.git("checkout", "-q", self.branch)
        self.git("merge", "--no-ff", "-qm", "merge feature", "feature")
        self.assertFalse(needs_build("pull_request", self.pr(
            self.base, head, draft=True, action="synchronize", before=code
        )))
        self.assertEqual(
            set(changed_paths(Path.cwd(), self.pr(
                self.base, head, draft=True, action="synchronize", before=code
            ))),
            {"main.py", "docs/plan.md"},
        )
        self.assertTrue(needs_build("pull_request", self.pr(
            self.base, head, action="ready_for_review"
        )))

    def test_stale_pr_metadata_rejects_both_comparisons(self):
        self.git("checkout", "-qb", "docs")
        head = self.commit("docs/plan.md", "report")
        self.git("checkout", "-q", self.branch)
        base = self.commit("main.py", "x = 2")
        self.git("merge", "--no-ff", "-qm", "merge docs", "docs")
        self.assertFalse(needs_build("pull_request", self.pr(base, head)))
        for left, right in ((self.base, head), (base, self.base)):
            for draft in (False, True):
                event = self.pr(
                    left, right, draft=draft, action="synchronize", before=head
                )
                with self.subTest(left=left, right=right, draft=draft):
                    with self.assertRaisesRegex(ValueError, "checkout parents differ"):
                        needs_build("pull_request", event)
                    with self.assertRaisesRegex(ValueError, "checkout parents differ"):
                        changed_paths(Path.cwd(), event)

    def test_missing_or_unproven_pr_comparison_is_not_a_qualification(self):
        for event in ({}, self.pr("0" * 40, self.base), self.pr(self.base, self.base)):
            with self.assertRaises(ValueError):
                needs_build("pull_request", event)
            with self.assertRaises(ValueError):
                changed_paths(Path.cwd(), event)
        self.git("checkout", "-qb", "docs")
        head = self.commit("docs/plan.md", "report")
        self.git("checkout", "-q", self.branch)
        self.git("merge", "--no-ff", "-qm", "merge docs", "docs")
        with patch("forge_dev_tools.change_paths._diff_paths", side_effect=OSError):
            with self.assertRaisesRegex(
                ValueError, "Cannot compare verified PR revisions"
            ):
                needs_build("pull_request", self.pr(self.base, head))
            with self.assertRaisesRegex(
                ValueError, "Cannot compare verified PR revisions"
            ):
                changed_paths(Path.cwd(), self.pr(self.base, head))

    def test_stale_pr_cli_never_emits_a_software_decision(self):
        self.git("checkout", "-qb", "docs")
        head = self.commit("docs/plan.md", "report")
        self.git("checkout", "-q", self.branch)
        self.commit("main.py", "x = 2")
        self.git("merge", "--no-ff", "-qm", "merge docs", "docs")
        event = Path("event.json")
        event.write_text(json.dumps(self.pr(self.base, head)))
        output = Path("github-output")
        with patch.dict(os.environ, {
            "GITHUB_EVENT_NAME": "pull_request",
            "GITHUB_EVENT_PATH": str(event),
            "GITHUB_OUTPUT": str(output),
        }):
            with self.assertRaisesRegex(ValueError, "checkout parents differ"):
                main()
        self.assertFalse(output.exists())

    def test_unavailable_previous_draft_uses_verified_complete_diff(self):
        self.git("checkout", "-qb", "docs")
        doc = self.commit("docs/plan.md", "report")
        self.git("checkout", "-q", self.branch)
        self.git("merge", "--no-ff", "-qm", "merge docs", "docs")
        for before in (None, "0" * 40, "f" * 40):
            self.assertFalse(needs_build("pull_request", self.pr(
                self.base, doc, draft=True, action="synchronize", before=before
            )))
        base = self.git("rev-parse", "HEAD")
        self.git("checkout", "-qb", "software")
        code = self.commit("main.py", "x = 2")
        self.git("checkout", "-q", self.branch)
        self.git("merge", "--no-ff", "-qm", "merge code", "software")
        for before in (None, "0" * 40, "f" * 40):
            self.assertTrue(needs_build("pull_request", self.pr(
                base, code, draft=True, action="synchronize", before=before
            )))

    def test_rename_to_code_builds(self):
        doc = self.commit("guide.md", "x = 1")
        self.git("mv", "guide.md", "guide.py")
        self.git("commit", "-qm", "rename")
        self.assertTrue(needs_build("push", {
            "before": doc, "after": self.git("rev-parse", "HEAD")
        }))

    def test_manual_unknown_and_missing_git_fail_closed(self):
        self.assertTrue(needs_build("workflow_dispatch", {}))
        self.assertTrue(needs_build("push", {}))
        with patch("forge_dev_ci.classify.subprocess.run", side_effect=OSError):
            self.assertTrue(needs_build("push", {
                "before": self.base, "after": self.base
            }))


if __name__ == "__main__":
    unittest.main()
