"""Verify the supplemental selector independently of CAD and primary CI."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci.module_selection import main
from forge_dev_tools.change_paths import changed_paths
from forge_dev_tools.module_selection import (
    execution_matrix,
    load_modules,
    manual_selection,
    resolve_module_request,
    resolve_policy_modules,
    resolve_static_owners,
    select_modules,
)


class ModuleSelectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.owner("common", "full")
        self.owner("documentation", "self", ["common"], ["api/**"])
        self.owner("build", "full", ["documentation"])
        self.owner("pages", "self", ["documentation"], ["site/**"])
        self.owner("ci", "full", [], [".github/workflows/module-checks.yml"])

    def owner(self, name, impact, dependencies=(), watch=()):
        folder = self.root / "modules" / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "ci.yml").write_text(json.dumps({
            "schema": 1, "id": name, "kind": "python",
            "impact": impact, "watch": list(watch),
        }))
        deps = json.dumps([f"forge-dev-{dep}==0.1.0" for dep in dependencies])
        (folder / "pyproject.toml").write_text(
            f'[project]\nname = "forge-dev-{name}"\ndependencies = {deps}\n'
        )

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def commit(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(value)
        self.git("add", "-A")
        self.git("commit", "-qm", path)
        return self.git("rev-parse", "HEAD")

    def test_explicit_module_request_does_not_expand_dependencies(self):
        modules = load_modules(self.root)
        self.assertEqual(resolve_module_request(modules, ["pages", "build"]), ("build", "pages"))
        self.assertEqual(resolve_module_request(modules, []), ())
        self.assertEqual(resolve_module_request(modules, "all"), tuple(sorted(modules)))
        self.assertEqual(resolve_module_request(modules, "auto", ("build.yml",)), ())
        self.assertEqual(
            resolve_module_request(modules, "auto", ("api/feature/x.yml",)),
            ("build", "documentation", "pages"),
        )
        for request in ("pages", ["pages", "pages"], ["missing"], [1], None):
            with self.subTest(request=request), self.assertRaises(ValueError):
                resolve_module_request(modules, request)

    def test_mandatory_and_affected_owners_share_one_policy(self):
        modules = load_modules(self.root)
        config = {"modules": {
            "draft": "auto",
            "static": ["common", "build", "pages"],
            "ready": {"required": ["ci", "build"], "affected": True},
            "permanent": {"required": ["build"], "affected": False},
        }}
        paths = ("modules/pages/src/a.py", "build.yml")
        self.assertEqual(resolve_policy_modules(modules, config, "draft", paths), ("pages",))
        self.assertEqual(
            resolve_policy_modules(modules, config, "ready", paths),
            ("build", "ci", "pages"),
        )
        self.assertEqual(resolve_policy_modules(modules, config, "permanent", paths), ("build",))
        self.assertEqual(resolve_static_owners(modules, config, "draft", ("pages",)), ("pages",))
        static = resolve_static_owners(modules, config, "permanent", ("build",))
        self.assertEqual(static, ("build", "common", "pages"))
        matrix = execution_matrix(modules, static, suite_owners=("build",), static_owners=static)
        self.assertEqual([(row["module"], row["suite"], row["static"]) for row in matrix],
                         [("build", "true", "true"), ("common", "false", "true"), ("pages", "false", "true")])

    def test_self_and_watch_include_reverse_dependency_closure(self):
        modules = load_modules(self.root)
        self.assertEqual(select_modules(modules, ("modules/pages/src/a.py",)), ("pages",))
        self.assertEqual(
            select_modules(modules, ("api/feature/x.yml",)),
            ("build", "documentation", "pages"),
        )
        self.assertEqual(select_modules(modules, ("site/layouts/index.html",)), ("pages",))

    def test_markdown_and_unknown_paths_and_full_impact(self):
        modules = load_modules(self.root)
        all_owners = tuple(sorted(modules))
        self.assertEqual(select_modules(modules, ("modules/pages/README.md",)), ())
        self.assertEqual(select_modules(modules, ()), ())
        for paths in (None, ("modules/common/src/a.py",), ("unknown.py",),
                      (".github/workflows/module-checks.yml",)):
            self.assertEqual(select_modules(modules, paths), all_owners)

    def test_product_paths_do_not_expand_mixed_module_selection(self):
        modules = load_modules(self.root)
        product = ("src/cbpf/model.py", "tests/unit/test_model.py",
                   "examples/box/model.py", "step.txt")
        self.assertEqual(select_modules(modules, product), ())
        self.assertEqual(
            select_modules(modules, product + ("modules/pages/source.py",)),
            ("pages",),
        )
        self.assertEqual(
            select_modules(modules, product + ("api/feature/x.yml",)),
            ("build", "documentation", "pages"),
        )
        self.assertEqual(
            select_modules(modules, product + ("unknown.py",)),
            tuple(sorted(modules)),
        )
        self.owner("pages", "self", ["documentation"], ["src/cbpf/model.py"])
        self.assertEqual(select_modules(load_modules(self.root), product), ("pages",))

    def test_repository_build_request_and_product_changes_select_build_only(self):
        modules = load_modules(Path(__file__).resolve().parents[3])
        paths = ("build.yml", "ci.yml", "step.txt", "src/cbpf/model.py",
                 "tests/unit/test_model.py")
        self.assertEqual(resolve_module_request(modules, "auto", ("build.yml",)), ())
        self.assertEqual(resolve_module_request(modules, "auto", paths), ("build",))
        self.assertEqual(
            resolve_module_request(modules, "auto", paths + ("api/modeling/shape3d/box.yml",)),
            ("build", "documentation", "pages", "verification"),
        )
        self.assertEqual(
            resolve_module_request(modules, "auto", paths + (".github/workflows/ci.yml",)),
            tuple(sorted(modules)),
        )

    def test_independent_workflow_watches_have_actual_owners(self):
        modules = load_modules(Path(__file__).resolve().parents[3])
        self.assertIn(".github/workflows/publish-results.yml", modules["build"].watch)
        self.assertNotIn("build.yml", modules["build"].watch)
        self.assertIn(".github/workflows/archive.yml", modules["archive"].watch)
        self.assertIn(".github/workflows/publish-agent.yml", modules["verification"].watch)
        self.assertIn(".github/workflows/module-tests.yml", modules["ci"].watch)
        self.assertIn(".github/workflows/pr-follow-up.yml", modules["ci"].watch)

    def test_actual_test_configuration_watches(self):
        modules = load_modules(Path(__file__).resolve().parents[3])
        self.assertEqual(
            select_modules(modules, ("tests/qualification.yml",)),
            ("build", "pages", "verification"),
        )
        self.assertEqual(
            select_modules(modules, ("tests/composition.yml",)), ("build", "pages")
        )
        paths = (
            "tests/qualification.yml", "tests/composition.yml",
            "docs/dhf/changes/0343-infra0016-copy-parameter-edit-test-ownership.md",
            "tests/native_legacy/test_body_copy_native.py",
            "tests/integration/forge/test_body_copy_native.py",
            "tests/native_legacy/test_parameter_transforms_native.py",
            "tests/integration/forge/test_parameter_transforms_native.py",
            "tests/native_legacy/test_parameter_sketch_move_native.py",
            "tests/integration/forge/test_parameter_sketch_move_native.py",
        )
        self.assertEqual(
            select_modules(modules, paths), ("build", "pages", "verification")
        )
        self.assertEqual(
            select_modules(modules, paths + ("unknown-root.yml",)),
            tuple(sorted(modules)),
        )
        self.assertEqual(
            select_modules(modules, paths + (".github/workflows/ci.yml",)),
            tuple(sorted(modules)),
        )

    def test_manual_install_closure_does_not_run_dependencies(self):
        modules = load_modules(self.root)
        selection = manual_selection(modules, "pages")
        self.assertEqual(selection, ("pages",))
        self.assertEqual(execution_matrix(modules, selection), [{
            "module": "pages",
            "packages": "./modules/common ./modules/documentation ./modules/pages",
            "runner": "unittest",
            "mode": "installed",
        }])
        self.assertEqual(manual_selection(modules, "all"), tuple(sorted(modules)))
        with self.assertRaises(ValueError):
            manual_selection(modules, "missing")

    def test_source_matrix_preserves_owner_and_dependency_closure(self):
        modules = load_modules(self.root)
        installed, = execution_matrix(modules, ("pages",))
        source, = execution_matrix(modules, ("pages",), mode="source")
        self.assertEqual(source, installed | {"mode": "source"})
        with self.assertRaisesRegex(ValueError, "Unknown module test mode"):
            execution_matrix(modules, ("pages",), mode="invalid")

    def test_draft_markdown_update_does_not_repeat_owner_tests(self):
        event = self.root / "event.json"
        output = self.root / "github-output"
        old = Path.cwd()
        try:
            os.chdir(self.root)
            for draft, action, latest, expected in (
                (True, "synchronize", ("review.md",), []),
                (True, "synchronize", ("modules/pages/source.py",), ["pages"]),
                (True, "opened", ("review.md",), ["pages"]),
                (False, "synchronize", ("review.md",), ["pages"]),
                (False, "ready_for_review", ("review.md",), ["pages"]),
            ):
                with self.subTest(draft=draft, action=action, latest=latest):
                    event.write_text(json.dumps({
                        "action": action, "pull_request": {"draft": draft},
                    }))
                    output.unlink(missing_ok=True)
                    with patch.dict(os.environ, {
                        "GITHUB_EVENT_NAME": "pull_request",
                        "GITHUB_EVENT_PATH": str(event),
                        "GITHUB_OUTPUT": str(output),
                    }):
                        with patch(
                            "forge_dev_ci.module_selection.changed_paths",
                            side_effect=[("modules/pages/source.py",), latest],
                        ):
                            main()
                    matrix = json.loads(output.read_text().splitlines()[1][7:])
                    self.assertEqual(
                        [row["module"] for row in matrix["include"]], expected
                    )
        finally:
            os.chdir(old)

    def test_pr_and_manual_module_modes(self):
        event = self.root / "event.json"
        output = self.root / "github-output"
        old = Path.cwd()
        try:
            os.chdir(self.root)
            for event_name, draft, paths, expected in (
                ("pull_request", True, ("modules/pages/source.py",), "source"),
                ("pull_request", True, ("modules/pages/source.py", "build.yml"), "installed"),
                ("pull_request", False, ("modules/pages/source.py",), "installed"),
                ("workflow_dispatch", True, (), "installed"),
            ):
                with self.subTest(event_name=event_name, draft=draft, paths=paths):
                    event.write_text(json.dumps({
                        "action": "opened", "pull_request": {"draft": draft},
                        "inputs": {"module": "pages"},
                    }))
                    output.unlink(missing_ok=True)
                    with patch.dict(os.environ, {
                        "GITHUB_EVENT_NAME": event_name,
                        "GITHUB_EVENT_PATH": str(event),
                        "GITHUB_OUTPUT": str(output),
                    }):
                        with patch(
                            "forge_dev_ci.module_selection.changed_paths",
                            return_value=paths,
                        ):
                            main()
                    matrix = json.loads(output.read_text().splitlines()[1][7:])
                    self.assertTrue(matrix["include"])
                    self.assertEqual(
                        {row["mode"] for row in matrix["include"]}, {expected}
                    )
        finally:
            os.chdir(old)

    def test_followup_selects_affected_owners_not_all_requested_modules(self):
        event = self.root / "event.json"
        event.write_text(json.dumps({"inputs": {"module": "all"}}))
        output = self.root / "github-output"
        old = Path.cwd()
        try:
            os.chdir(self.root)
            with patch.dict(os.environ, {
                "GITHUB_EVENT_NAME": "workflow_dispatch",
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_OUTPUT": str(output),
                "PARENT_RUN": "123:1",
                "PR_BASE_SHA": "a" * 40,
                "PR_HEAD_SHA": "b" * 40,
                "PR_DRAFT": "true",
            }):
                with patch(
                    "forge_dev_ci.module_selection.changed_paths",
                    return_value=("modules/pages/source.py",),
                ) as diff:
                    main()
                diff.assert_called_once_with(self.root, {"pull_request": {
                    "base": {"sha": "a" * 40}, "head": {"sha": "b" * 40},
                }})
            matrix = json.loads(output.read_text().splitlines()[1][7:])
            self.assertEqual([row["module"] for row in matrix["include"]], ["pages"])
            self.assertEqual(matrix["include"][0]["mode"], "source")
        finally:
            os.chdir(old)

    def test_metadata_rejects_unknown_dependencies_and_cycles(self):
        self.owner("pages", "self", ["missing"])
        with self.assertRaisesRegex(ValueError, "Unknown local dependency"):
            load_modules(self.root)
        self.owner("pages", "self", ["documentation"])
        self.owner("documentation", "self", ["pages"])
        with self.assertRaisesRegex(ValueError, "Cyclic local module"):
            load_modules(self.root)

    def test_exact_merge_excludes_unrelated_base_changes_and_detects_rename(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.commit("guide.md", "old")
        self.git("checkout", "-qb", "candidate")
        self.git("mv", "guide.md", "modules/pages/source.py")
        self.git("commit", "-qm", "rename")
        head = self.git("rev-parse", "HEAD")
        self.git("checkout", "-q", "main")
        base = self.commit("unrelated.py", "base-only")
        self.git("merge", "--no-ff", "-qm", "merge candidate", "candidate")
        event = {"pull_request": {"base": {"sha": base}, "head": {"sha": head}}}
        paths = changed_paths(self.root, event)
        self.assertEqual(set(paths), {"guide.md", "modules/pages/source.py"})
        self.assertEqual(select_modules(load_modules(self.root), paths), ("pages",))
        event["pull_request"]["head"]["sha"] = "0" * 40
        with self.assertRaisesRegex(ValueError, "Invalid PR base/head"):
            changed_paths(self.root, event)
        with self.assertRaisesRegex(ValueError, "Missing PR base/head"):
            changed_paths(self.root, {})

    def test_stale_pr_cli_never_emits_a_matrix(self):
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        old_base = self.commit("guide.md", "old")
        self.git("checkout", "-qb", "candidate")
        head = self.commit("report.md", "report")
        self.git("checkout", "-q", "main")
        self.commit("unrelated.py", "base-only")
        self.git("merge", "--no-ff", "-qm", "merge candidate", "candidate")
        event = self.root / "event.json"
        event.write_text(json.dumps({
            "pull_request": {"base": {"sha": old_base}, "head": {"sha": head}},
        }))
        output = self.root / "github-output"
        old = Path.cwd()
        try:
            os.chdir(self.root)
            with patch.dict(os.environ, {
                "GITHUB_EVENT_NAME": "pull_request",
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_OUTPUT": str(output),
            }):
                with self.assertRaisesRegex(ValueError, "checkout parents differ"):
                    main()
        finally:
            os.chdir(old)
        self.assertFalse(output.exists())

    def test_actual_repository_module_dependencies(self):
        root = Path(__file__).resolve().parents[3]
        modules = load_modules(root)
        row, = execution_matrix(modules, ("pages",))
        self.assertIn("./modules/archive", row["packages"])
        self.assertIn("./modules/verification", row["packages"])
        self.assertNotIn("./modules/build", row["packages"])
        self.assertEqual(row["runner"], "pytest")
        self.assertEqual(select_modules(modules, ("modules/pages/src/render.py",)), ("pages",))


if __name__ == "__main__":
    unittest.main()
