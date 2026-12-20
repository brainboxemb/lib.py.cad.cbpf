import json
import os
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages import publish as publisher
from forge_dev_tools.pages.publication.documents import accept_projection
from forge_dev_tools.pages.publish import publish, publish_lane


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


@pytest.fixture
def lane_repository(tmp_path: Path):
    origin = tmp_path / "origin.git"
    repo = tmp_path / "source"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(repo.parent, "init", "-b", "main", str(repo))
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "source.txt").write_text("source")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "source")
    _git(repo, "remote", "add", "origin", str(origin))
    names = (
        "main",
        "dev",
        "build/main",
        "build/dev",
        "build/test",
        "doc/main",
        "doc/dev",
        "doc/test",
    )
    _git(repo, "push", "origin", *(f"HEAD:{name}" for name in names))
    refs = {name: _git(origin, "rev-parse", name) for name in names}
    return origin, repo, refs


def _lane_refs(refs, lane):
    names = {f"build/{lane}", f"doc/{lane}"}
    if lane != "test":
        names.add(lane)
    return {name: refs[name] for name in names}


def _lane_output(root, name):
    site = root / name
    site.mkdir()
    (site / "index.html").write_text(name)
    (site / "old.html").write_text("old")
    (site / "assets").mkdir()
    (site / "assets/style.css").write_text(name)
    return site


def test_each_lane_replaces_only_its_own_tree(tmp_path, lane_repository):
    origin, repo, refs = lane_repository
    main, dev, test = (_lane_output(tmp_path, lane) for lane in ("main", "dev", "test"))
    for lane, site in (("dev", dev), ("test", test), ("main", main)):
        assert publish_lane(repo, site, lane, _lane_refs(refs, lane))
    assert _git(origin, "show", "gh-pages:test/index.html") == "test"
    redirect = _git(origin, "show", "gh-pages:pr/index.html")
    assert 'href="../test/"' in redirect
    assert '<meta name="googlebot" content="noindex, follow">' in redirect
    assert _git(origin, "show", "gh-pages:dev/index.html") == "dev"
    assert _git(origin, "show", "gh-pages:index.html") == "main"
    assert _git(origin, "show", "gh-pages:dev/assets/style.css") == "dev"
    assert _git(origin, "show", "gh-pages:assets/style.css") == "main"
    assert ".nojekyll" in _git(origin, "ls-tree", "--name-only", "gh-pages")
    dev_tree = _git(origin, "rev-parse", "gh-pages:dev")
    test_tree = _git(origin, "rev-parse", "gh-pages:test")
    _git(origin, "update-ref", "-d", "refs/heads/doc/dev")
    _git(origin, "update-ref", "-d", "refs/heads/build/test")
    (main / "index.html").write_text("main update")
    (main / "old.html").unlink()
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    assert _git(origin, "rev-parse", "gh-pages:dev") == dev_tree
    assert _git(origin, "rev-parse", "gh-pages:test") == test_tree
    assert "old.html" not in _git(origin, "ls-tree", "--name-only", "gh-pages")
    assert not publish_lane(repo, main, "main", _lane_refs(refs, "main"))


def test_stale_own_lane_and_reserved_routes_rejected(tmp_path, lane_repository):
    origin, repo, refs = lane_repository
    main = _lane_output(tmp_path, "main")
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    before = _git(origin, "rev-parse", "gh-pages")
    (main / "dev").mkdir()
    (main / "dev/index.html").write_text("overwrite dev")
    with pytest.raises(ValueError, match="reserved route"):
        publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    (main / "dev/index.html").unlink()
    (main / "dev").rmdir()
    (main / "symlink").symlink_to(repo / "source.txt")
    with pytest.raises(ValueError, match="Unsafe generated"):
        publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    (main / "symlink").unlink()
    _git(origin, "update-ref", "-d", "refs/heads/doc/main")
    with pytest.raises(RuntimeError, match="doc/main:"):
        publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    with pytest.raises(ValueError, match="lane input refs"):
        publish_lane(repo, main, "main", refs)
    assert _git(origin, "rev-parse", "gh-pages") == before


def test_disjoint_concurrent_lane_updates_retry_without_lost_output(
    tmp_path, lane_repository, monkeypatch
):
    origin, repo, refs = lane_repository
    main = _lane_output(tmp_path, "main")
    dev = _lane_output(tmp_path, "dev")
    test = _lane_output(tmp_path, "test")
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    push = publisher.push_snapshots
    injected = False

    def concurrent(root, expected, commits):
        nonlocal injected
        if not injected:
            injected = True
            assert publish_lane(repo, test, "test", _lane_refs(refs, "test"))
        return push(root, expected, commits)

    monkeypatch.setattr(publisher, "push_snapshots", concurrent)
    assert publish_lane(repo, dev, "dev", _lane_refs(refs, "dev"))
    assert injected
    assert _git(origin, "show", "gh-pages:index.html") == "main"
    assert _git(origin, "show", "gh-pages:dev/index.html") == "dev"
    assert _git(origin, "show", "gh-pages:test/index.html") == "test"


def test_concurrent_same_lane_is_not_overwritten(
    tmp_path, lane_repository, monkeypatch
):
    origin, repo, refs = lane_repository
    main = _lane_output(tmp_path, "main")
    dev = _lane_output(tmp_path, "dev")
    other = _lane_output(tmp_path, "new dev")
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    push = publisher.push_snapshots
    injected = False

    def concurrent(root, expected, commits):
        nonlocal injected
        if not injected:
            injected = True
            assert publish_lane(repo, other, "dev", _lane_refs(refs, "dev"))
        return push(root, expected, commits)

    monkeypatch.setattr(publisher, "push_snapshots", concurrent)
    with pytest.raises(RuntimeError, match="same Pages lane moved"):
        publish_lane(repo, dev, "dev", _lane_refs(refs, "dev"))
    assert _git(origin, "show", "gh-pages:dev/index.html") == "new dev"


def test_migration_retains_only_old_shared_fingerprinted_assets(
    tmp_path, lane_repository
):
    origin, repo, refs = lane_repository
    legacy = _lane_output(tmp_path, "legacy")
    for route in ("dev", "pr"):
        (legacy / route).mkdir()
        (legacy / route / "index.html").write_text(route)
    css = "css/compiled/main.min." + "a" * 64 + ".css"
    search = "en.search.min." + "b" * 64 + ".js"
    (legacy / css).parent.mkdir(parents=True)
    (legacy / css).write_text("legacy CSS")
    (legacy / search).write_text("legacy search")
    publish(repo, legacy, refs)
    old_dev = _git(origin, "rev-parse", "gh-pages:dev")
    old_pr = _git(origin, "rev-parse", "gh-pages:pr")

    main = _lane_output(tmp_path, "main")
    new_css = "css/compiled/main.min." + "c" * 64 + ".css"
    (main / new_css).parent.mkdir(parents=True)
    (main / new_css).write_text("new CSS")
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    assert _git(origin, "show", f"gh-pages:{css}") == "legacy CSS"
    assert _git(origin, "show", f"gh-pages:{search}") == "legacy search"
    assert _git(origin, "show", f"gh-pages:{new_css}") == "new CSS"
    assert _git(origin, "rev-parse", "gh-pages:dev") == old_dev
    assert _git(origin, "rev-parse", "gh-pages:pr") == old_pr

    dev = _lane_output(tmp_path, "dev")
    (dev / "css").mkdir()
    (dev / "css/local.css").write_text("local dev CSS")
    test = _lane_output(tmp_path, "test")
    assert publish_lane(repo, dev, "dev", _lane_refs(refs, "dev"))
    assert publish_lane(repo, test, "test", _lane_refs(refs, "test"))
    assert publish_lane(repo, main, "main", _lane_refs(refs, "main"))
    paths = _git(origin, "ls-tree", "-r", "--name-only", "gh-pages").splitlines()
    assert css not in paths
    assert search not in paths
    assert new_css in paths


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def _history_output(site: Path, step: str = "step0113") -> None:
    for route in ("history", "steps"):
        folder = site / route / step
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(f"{route} {step}")


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_current_only_publication_retains_history_trees(
    tmp_path, lane_repository, lane
):
    origin, repo, refs = lane_repository
    site = _lane_output(tmp_path, lane)
    expected = _lane_refs(refs, lane)
    with pytest.raises(RuntimeError, match="History bootstrap required"):
        publish_lane(repo, site, lane, expected, current_only=True)
    full = _lane_output(tmp_path, "full")
    _history_output(full)
    assert publish_lane(repo, full, lane, expected)
    prefix = "dev/" if lane == "dev" else ""
    old = {
        route: _git(origin, "rev-parse", f"gh-pages:{prefix}{route}")
        for route in ("history", "steps")
    }
    (site / "old.html").unlink()
    assert publish_lane(repo, site, lane, expected, current_only=True)
    assert _git(origin, "show", f"gh-pages:{prefix}index.html") == lane
    for route, tree in old.items():
        assert _git(origin, "rev-parse", f"gh-pages:{prefix}{route}") == tree
    assert not publish_lane(repo, site, lane, expected, current_only=True)
    _history_output(site, "step0114")
    before = _git(origin, "rev-parse", "gh-pages")
    with pytest.raises(ValueError, match="overlaps history routes"):
        publish_lane(repo, site, lane, expected, current_only=True)
    assert _git(origin, "rev-parse", "gh-pages") == before


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_current_only_retries_after_concurrent_history_update(
    tmp_path, lane_repository, monkeypatch, lane
):
    origin, repo, refs = lane_repository
    full = _lane_output(tmp_path, "full")
    _history_output(full)
    expected = _lane_refs(refs, lane)
    assert publish_lane(repo, full, lane, expected)
    current = _lane_output(tmp_path, "current")
    push = publisher.push_snapshots
    injected = False

    def concurrent(root, expected_refs, commits):
        nonlocal injected
        if not injected:
            injected = True
            _history_output(full, "step0114")
            assert publish_lane(repo, full, lane, expected)
        return push(root, expected_refs, commits)

    monkeypatch.setattr(publisher, "push_snapshots", concurrent)
    assert publish_lane(repo, current, lane, expected, current_only=True)
    assert injected
    prefix = "dev/" if lane == "dev" else ""
    assert _git(origin, "show", f"gh-pages:{prefix}index.html") == "current"
    for route in ("history", "steps"):
        assert (
            _git(origin, "show", f"gh-pages:{prefix}{route}/step0114/index.html")
            == f"{route} step0114"
        )


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_initialized_history_rejects_obsolete_full_publisher(
    tmp_path, lane_repository, lane
):
    origin, repo, refs = lane_repository
    full = _lane_output(tmp_path, "full")
    _history_output(full)
    (full / "history/.forge-history-records.json").write_text("{}")
    expected = _lane_refs(refs, lane)
    assert publish_lane(repo, full, lane, expected)
    before = _git(origin, "rev-parse", "gh-pages")
    with pytest.raises(RuntimeError, match="full-lane publication disabled"):
        publish_lane(repo, full, lane, expected)
    assert _git(origin, "rev-parse", "gh-pages") == before
    current = _lane_output(tmp_path, "current")
    assert publish_lane(repo, current, lane, expected, current_only=True)


def test_independent_document_acceptance_without_producer(tmp_path, lane_repository):
    origin, repo, refs = lane_repository
    projection = tmp_path / "projection"
    content = projection / "content/dev"
    content.mkdir(parents=True)
    (content / "_index.md").write_text("Prepared development documentation")
    manifest = {
        "schema": 1,
        "kind": "documentation-projection",
        "repository": "owner/repo",
        "lane": "dev",
        "scope": "current",
        "inputs": {
            "dev": refs["dev"],
            "build/dev": refs["build/dev"],
            "renderer": refs["dev"],
        },
    }
    (projection / "manifest.json").write_text(json.dumps(manifest))
    source, revision = accept_projection(
        repo, "owner/repo", "dev", projection, current_only=True
    )
    assert source == refs["dev"]
    assert _git(origin, "rev-parse", "doc/dev") == revision
    assert _git(origin, "rev-parse", "doc/main") == refs["doc/main"]
    assert _git(origin, "show", "doc/dev:content/dev/_index.md") == (
        "Prepared development documentation"
    )
    assert accept_projection(
        repo, "owner/repo", "dev", projection, current_only=True
    ) == (source, revision)
    (content / "unsafe").symlink_to(repo / "source.txt")
    with pytest.raises(ValueError, match="Unsafe documentation artifact"):
        accept_projection(repo, "owner/repo", "dev", projection, current_only=True)
    (content / "unsafe").unlink()
    _git(origin, "update-ref", "-d", "refs/heads/build/dev")
    with pytest.raises(RuntimeError, match="source or evidence moved"):
        accept_projection(repo, "owner/repo", "dev", projection, current_only=True)
    assert _git(origin, "rev-parse", "doc/dev") == revision
    assert _git(origin, "rev-parse", "doc/main") == refs["doc/main"]
