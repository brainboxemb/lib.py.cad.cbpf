import os
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.publish import publish


def test_publish_generated_branch(tmp_path: Path) -> None:
    origin = tmp_path / "origin.git"
    repo = tmp_path / "source"
    site = tmp_path / "rendered"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "source.txt").write_text("source", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "source")
    _git(repo, "remote", "add", "origin", str(origin))
    _git(repo, "push", "-u", "origin", "main")
    _git(repo, "push", "origin", "HEAD:dev")
    _git(repo, "fetch", "origin")
    (site / "dev").mkdir(parents=True)
    (site / "pr").mkdir()
    (site / "pr/index.html").write_text("PR preview", encoding="utf-8")
    (site / "index.html").write_text("Stable", encoding="utf-8")
    (site / "dev/index.html").write_text("Development", encoding="utf-8")
    (site / "old.html").touch()

    publish(repo, site)
    assert _git(origin, "show", "gh-pages:dev/index.html") == "Development"
    assert _git(origin, "show", "gh-pages:pr/index.html") == "PR preview"
    assert ".nojekyll" in _git(origin, "ls-tree", "--name-only", "gh-pages")
    assert "source.txt" not in _git(origin, "ls-tree", "--name-only", "gh-pages")

    (site / "old.html").unlink()
    (site / "dev/index.html").write_text("Updated", encoding="utf-8")
    publish(repo, site)
    assert _git(origin, "show", "gh-pages:dev/index.html") == "Updated"
    assert "old.html" not in _git(origin, "ls-tree", "--name-only", "gh-pages")
    (repo / "source.txt").write_text("new", encoding="utf-8")
    _git(repo, "commit", "-am", "new source")
    _git(repo, "push", "origin", "main")
    # Simulate the captured source revision becoming stale.
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD~1")
    before = _git(origin, "rev-parse", "gh-pages")
    with pytest.raises(RuntimeError, match="moved") as caught:
        publish(repo, site)
    assert f"main: {_git(repo, 'rev-parse', 'HEAD~1')} -> " in str(caught.value)
    assert _git(origin, "rev-parse", "main") in str(caught.value)
    assert _git(origin, "rev-parse", "gh-pages") == before

    # A separate publication runner may have fresh or missing local refs.
    # It must use the identities captured by the renderer instead.
    rendered = {
        "main": _git(origin, "rev-parse", "main"),
        "dev": _git(origin, "rev-parse", "dev"),
        "build/main": "",
        "build/dev": "",
        "build/test": "",
    }
    (site / "dev/index.html").write_text("Explicit render", encoding="utf-8")
    publish(repo, site, rendered)
    assert _git(origin, "show", "gh-pages:dev/index.html") == "Explicit render"
    before = _git(origin, "rev-parse", "gh-pages")
    with pytest.raises(ValueError, match="input refs"):
        publish(repo, site, {"main": rendered["main"]})
    with pytest.raises(ValueError, match="input identity"):
        publish(repo, site, {**rendered, "dev": "not-a-sha"})
    with pytest.raises(ValueError, match="input identity"):
        publish(repo, site, {**rendered, "main": ""})
    (site / ".git").write_text("not a static site file", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsafe generated site entry"):
        publish(repo, site, rendered)
    (site / ".git").unlink()
    (site / "link").symlink_to(repo / "source.txt")
    with pytest.raises(ValueError, match="Unsafe generated site entry"):
        publish(repo, site, rendered)
    (site / "link").unlink()
    _git(repo, "push", "origin", "HEAD:build/test")
    with pytest.raises(RuntimeError, match="build/test: absent"):
        publish(repo, site, rendered)
    assert _git(origin, "rev-parse", "gh-pages") == before


def test_publication_does_not_fetch_replaced_old_blobs(tmp_path: Path) -> None:
    origin = tmp_path / "origin.git"
    repo = tmp_path / "source"
    site = tmp_path / "rendered"
    fresh = tmp_path / "fresh"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(origin, "config", "uploadpack.allowFilter", "true")
    _git(tmp_path, "init", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "source.txt").write_text("source", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "source")
    _git(repo, "remote", "add", "origin", origin.as_uri())
    _git(repo, "push", "-u", "origin", "main")
    _git(repo, "push", "origin", "HEAD:dev")
    _git(repo, "fetch", "origin")
    for page in ("index.html", "dev/index.html", "pr/index.html"):
        destination = site / page
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(page, encoding="utf-8")
    (site / "old.html").write_text("unique removed page", encoding="utf-8")
    publish(repo, site)
    previous = _git(origin, "rev-parse", "gh-pages")
    old_blob = _git(origin, "rev-parse", "gh-pages:old.html")
    _git(
        tmp_path,
        "clone",
        "--depth=1",
        "--single-branch",
        "-b",
        "main",
        origin.as_uri(),
        str(fresh),
    )
    refs = {
        "main": _git(origin, "rev-parse", "main"),
        "dev": _git(origin, "rev-parse", "dev"),
        "build/main": "",
        "build/dev": "",
        "build/test": "",
    }
    (site / "old.html").unlink()
    (site / "dev/index.html").write_text("New development", encoding="utf-8")
    publish(fresh, site, refs)
    new = _git(origin, "rev-parse", "gh-pages")
    assert _git(origin, "rev-parse", "gh-pages^") == previous
    assert _git(origin, "show", "gh-pages:dev/index.html") == "New development"
    assert "old.html" not in _git(origin, "ls-tree", "--name-only", "gh-pages")
    publish(fresh, site, refs)
    assert _git(origin, "rev-parse", "gh-pages") == new
    # Inspect the local object store without triggering lazy blob retrieval.
    missing = subprocess.run(
        ["git", "cat-file", "-e", old_blob],
        cwd=fresh,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
        capture_output=True,
        check=False,
    )
    assert missing.returncode != 0, "Previous site blob was downloaded"


def test_document_inputs_require_all_refs_and_reject_moved_document_tip(tmp_path):
    origin = tmp_path / "origin.git"
    repo = tmp_path / "source"
    site = tmp_path / "rendered"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "source.txt").write_text("source")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "source")
    _git(repo, "remote", "add", "origin", str(origin))
    required = ("main", "dev", "build/test", "doc/main", "doc/dev", "doc/test")
    _git(repo, "push", "origin", *(f"HEAD:{name}" for name in required))
    refs = {name: _git(origin, "rev-parse", name) for name in required}
    refs.update({"build/main": "", "build/dev": ""})
    for page in ("index.html", "dev/index.html", "pr/index.html"):
        destination = site / page
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(page)
    publish(repo, site, refs)
    before = _git(origin, "rev-parse", "gh-pages")
    with pytest.raises(ValueError, match="input refs"):
        publish(repo, site, {k: v for k, v in refs.items() if k != "doc/test"})
    for name in ("doc/main", "doc/dev", "doc/test", "build/test"):
        with pytest.raises(ValueError, match="input identity"):
            publish(repo, site, {**refs, name: ""})
    (repo / "source.txt").write_text("next projection")
    _git(repo, "commit", "-am", "next projection")
    _git(repo, "push", "origin", "HEAD:doc/dev")
    with pytest.raises(RuntimeError, match="doc/dev:"):
        publish(repo, site, refs)
    assert _git(origin, "rev-parse", "gh-pages") == before
    _git(repo, "push", "origin", "HEAD:build/test")
    with pytest.raises(RuntimeError, match="build/test:"):
        publish(repo, site, {**refs, "doc/dev": _git(origin, "rev-parse", "doc/dev")})
    assert _git(origin, "rev-parse", "gh-pages") == before


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
