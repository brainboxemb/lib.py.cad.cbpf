"""Verify the release boundary without building CAD models or publishing anything."""

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from forge_dev_ci.release import (
    _validate_metadata,
    ensure_assets,
    parse_request,
    primary_evidence,
    publish,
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
            other = Path(directory) / "cbpf.tar.gz"
            other.write_bytes(b"sdist")
            with (
                patch("forge_dev_ci.release._assets", return_value={path.name: "other"}),
                patch("forge_dev_ci.release.subprocess.run") as upload,
            ):
                with self.assertRaisesRegex(ValueError, "Existing release asset differs"):
                    ensure_assets("owner/repo", "v0.1.0", [other, path])
                upload.assert_not_called()


    def test_candidate_cannot_enter_publication(self):
        with patch.dict(os.environ, {"GITHUB_EVENT_NAME": "pull_request"}):
            with self.assertRaisesRegex(ValueError, "must never publish"):
                publish(Path("."), Path("missing-artifacts"))

    def test_license_metadata_is_required(self):
        valid = (
            b"Metadata-Version: 2.4\nName: cbpf\nVersion: 0.1.0\n"
            b"License-Expression: MIT\nLicense-File: LICENSE\n\n"
        )
        _validate_metadata(valid, "0.1.0")
        for invalid in (
            valid.replace(b"License-Expression: MIT", b"License-Expression: Apache-2.0"),
            valid.replace(b"License-File: LICENSE\n", b""),
            valid.replace(b"Version: 0.1.0", b"Version: 0.2.0"),
        ):
            with self.assertRaises(ValueError):
                _validate_metadata(invalid, "0.1.0")


if __name__ == "__main__":
    unittest.main()
