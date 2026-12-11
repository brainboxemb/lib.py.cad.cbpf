"""Verify the release boundary without building CAD models or publishing anything."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci.release import (
    ensure_assets,
    parse_request,
    primary_evidence,
    validate_primary,
)

SHA = "a" * 40


class ReleaseTests(unittest.TestCase):
    def manifest(self):
        return {
            "source_sha": SHA,
            "branch": "main",
            "step": "step0137",
            "exploratory": False,
            "result": "passed",
            "native_scope": "primary",
            "contract_scope": "active",
            "docs_scope": "evidence",
            "gates": dict.fromkeys(
                ("static", "unit", "docs", "integration", "backend"), "passed"
            ),
        }

    def test_exact_release_command(self):
        self.assertEqual(parse_request(f"/release v0.1.0 {SHA}"), ("0.1.0", SHA))
        for value in ("/release v0.1.0 main", f"/release v0.1.0 {SHA} extra"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_request(value)

    def test_only_exact_complete_stable_primary_is_accepted(self):
        manifest = self.manifest()
        validate_primary(manifest, "step0137", SHA)
        for key, value in (
            ("source_sha", "b" * 40),
            ("branch", "dev"),
            ("step", "step0136"),
            ("exploratory", True),
            ("result", "failed"),
            ("native_scope", "extended"),
            ("contract_scope", "focused"),
            ("docs_scope", "source"),
            ("gates", {"unit": "passed"}),
        ):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_primary({**manifest, key: value}, "step0137", SHA)

    def test_current_manifest_cannot_fall_back_to_old_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "ci.yml").write_text(
                "active_step: step0137\n"
                "steps:\n  step0137: [static, unit, docs, integration, backend]\n"
            )
            evidence = root / "evidence"
            archived = evidence / "step0137" / "manifest.json"
            archived.parent.mkdir(parents=True)
            archived.write_text(json.dumps(self.manifest()))
            current = evidence / "current" / "step0137" / "manifest.json"
            current.parent.mkdir(parents=True)
            with patch("forge_dev_ci.release._head", return_value="b" * 40):
                self.assertEqual(
                    primary_evidence(root, evidence, SHA),
                    ("step0137", "b" * 40),
                )
                current.write_text(json.dumps({**self.manifest(), "source_sha": "c" * 40}))
                with self.assertRaisesRegex(ValueError, "source_sha"):
                    primary_evidence(root, evidence, SHA)

    def test_conflicting_existing_asset_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cbpf.whl"
            path.write_bytes(b"wheel")
            with (
                patch("forge_dev_ci.release._assets", return_value={path.name: "other"}),
                patch("forge_dev_ci.release.subprocess.run") as upload,
            ):
                with self.assertRaisesRegex(ValueError, "Existing release asset differs"):
                    ensure_assets("owner/repo", "v0.1.0", [path])
                upload.assert_not_called()


if __name__ == "__main__":
    unittest.main()
