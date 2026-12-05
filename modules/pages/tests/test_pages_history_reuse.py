"""Verify the exact-input history reuse boundary using real Git objects."""

import subprocess
from pathlib import Path

from forge_dev_tools.pages import site_build


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_history_key_tracks_every_input(tmp_path: Path) -> None:
    project = tmp_path / "project"
    content = tmp_path / "content"
    project.mkdir()
    content.mkdir()
    theme = project / "hugo.toml"
    page = content / "_index.md"
    theme.write_text("theme")
    page.write_text("history")
    base = "https://example.invalid/history/"
    key = site_build._history_key(project, content, base, "runtime")
    assert key == site_build._history_key(project, content, base, "runtime")
    assert key != site_build._history_key(project, content, base + "dev/", "runtime")
    assert key != site_build._history_key(project, content, base, "new runtime")
    theme.write_text("different theme")
    assert key != site_build._history_key(project, content, base, "runtime")
    theme.write_text("theme")
    page.write_text("different history")
    assert key != site_build._history_key(project, content, base, "runtime")
    page.write_text("history")
    page.rename(content / "index.md")
    assert key != site_build._history_key(project, content, base, "runtime")


def test_restore_history_from_exact_published_commit(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "gh-pages")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    content = tmp_path / "content"
    content.mkdir()
    (content / "_index.md").write_text("overview")
    (content / "step0096").mkdir()
    (content / "step0096/_index.md").write_text("step")
    published = repo / "dev/history"
    (published / "step0096").mkdir(parents=True)
    (published / "index.html").write_text("overview")
    (published / "step0096/index.html").write_text("step")
    site_build._write_history_manifest(published, content, "exact-key")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "published")
    revision = _git(repo, "rev-parse", "HEAD")
    assert site_build._published_revision(repo) is None
    _git(repo, "update-ref", "refs/remotes/origin/gh-pages", revision)
    assert site_build._published_revision(repo) == revision
    output = tmp_path / "output"
    assert not site_build._restore_history(
        repo, revision, "dev/history", output, content, "different-key"
    )
    assert not output.exists()
    assert site_build._restore_history(
        repo, revision, "dev/history", output, content, "exact-key"
    )
    assert (output / "step0096/index.html").read_text() == "step"

    (published / "step0096/index.html").write_text("changed")
    _git(repo, "commit", "-am", "damaged output")
    damaged = _git(repo, "rev-parse", "HEAD")
    rejected = tmp_path / "rejected"
    assert not site_build._restore_history(
        repo, damaged, "dev/history", rejected, content, "exact-key"
    )
    assert not rejected.exists()
    (published / "step0096/index.html").unlink()
    _git(repo, "commit", "-am", "incomplete output")
    incomplete = _git(repo, "rev-parse", "HEAD")
    assert not site_build._restore_history(
        repo, incomplete, "dev/history", rejected, content, "exact-key"
    )
    assert not rejected.exists()
    # The previously selected immutable revision is still valid.
    assert site_build._restore_history(
        repo, revision, "dev/history", rejected, content, "exact-key"
    )
