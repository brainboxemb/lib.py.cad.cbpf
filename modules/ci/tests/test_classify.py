"""Exercise the change guard with real commits, not invented file lists."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci.classify import needs_build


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
        self.assertFalse(needs_build("pull_request", self.pr(
            self.base, head, draft=True, action="synchronize", before=code
        )))
        self.git("checkout", "-q", self.branch)
        self.git("merge", "--no-ff", "-qm", "merge feature", "feature")
        self.assertTrue(needs_build("pull_request", self.pr(
            self.base, head, action="ready_for_review"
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
