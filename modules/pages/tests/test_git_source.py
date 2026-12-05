"""Provenance must cover both legacy and current qualification tooling."""

import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.git_source import GitSource


@pytest.mark.parametrize(
    "relative", ["tools/src/runner.py", "modules/build/src/runner.py"]
)
def test_active_signature_covers_tooling(tmp_path: Path, relative: str) -> None:
    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(tmp_path), *args], text=True
        ).strip()

    def commit(path: str, content: str) -> str:
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        git("add", path)
        git("commit", "-qm", path)
        return git("rev-parse", "HEAD")

    git("init", "-q")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    source = GitSource(tmp_path)
    original = commit(relative, "first")
    notes = commit("docs/notes/plan.md", "unrelated")
    modified = commit(relative, "second")
    assert source.active_signature(original) == source.active_signature(notes)
    assert source.active_signature(notes) != source.active_signature(modified)
