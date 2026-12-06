"""Retain the one-time S83 proof that repository migration is not CAD change."""

import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def test_s83_source_equivalence() -> None:
    marker = ROOT / "step.txt"
    if not marker.is_file() or marker.read_text().strip() != "step0083":
        pytest.skip("S83 migration proof belongs to its immutable snapshot")
    proof = json.loads((ROOT / "docs/history/s82-equivalence.json").read_text())
    for path, expected in proof["unchanged"].items():
        result = subprocess.check_output(
            ["git", "rev-parse", f"HEAD:{path}"], cwd=ROOT, text=True
        ).strip()
        assert result == expected, path


def test_s84_modeling_source_equivalence() -> None:
    marker = ROOT / "step.txt"
    if not marker.is_file() or marker.read_text().strip() != "step0084":
        pytest.skip("S84 maintenance proof belongs to its immutable snapshot")
    proof = json.loads((ROOT / "docs/history/s83-equivalence.json").read_text())
    for path, expected in proof["unchanged"].items():
        result = subprocess.check_output(
            ["git", "rev-parse", f"HEAD:{path}"], cwd=ROOT, text=True
        ).strip()
        assert result == expected, path
