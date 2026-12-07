"""Verify durable documentation refresh against a real Git origin."""

import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages import doc_publish


def test_refresh_is_atomic_idempotent_and_source_only(tmp_path: Path) -> None:
    origin, source, checkout = _repository(tmp_path)
    main = _git(origin, "rev-parse", "main")
    dev = _git(origin, "rev-parse", "dev")
    assert doc_publish.refresh(checkout, "owner/repo")
    before = _tips(origin)
    for lane in ("main", "dev"):
        manifest = json.loads(_git(origin, "show", f"doc/{lane}:manifest.json"))
        assert manifest["inputs"]["renderer"] == main
        assert manifest["inputs"]["dev"] == dev
        assert manifest["inputs"][f"build/{lane}"] is None
        assert manifest["lane"] == lane
    assert _git(origin, "show", "doc/main:source/README.md") == "main source"
    assert _git(origin, "show", "doc/dev:source/README.md") == "dev source"
    assert not doc_publish.refresh(checkout, "owner/repo")
    assert _tips(origin) == before

    _git(source, "switch", "dev")
    (source / "README.md").write_text("new development source")
    _git(source, "commit", "-am", "source-only edit")
    _git(source, "push", "origin", "HEAD:dev")
    assert doc_publish.refresh(checkout, "owner/repo")
    after = _tips(origin)
    assert after != before
    for lane, old in zip(("main", "dev"), before, strict=True):
        assert _git(origin, "rev-parse", f"doc/{lane}^") == old
    assert _git(origin, "show", "doc/dev:source/README.md") == "new development source"
    assert _git(origin, "rev-parse", "main") == main
    assert _git(checkout, "rev-parse", "HEAD") == main


def test_refresh_rejects_moved_input_without_partial_publication(
    monkeypatch, tmp_path: Path
) -> None:
    origin, source, checkout = _repository(tmp_path)
    assert doc_publish.refresh(checkout, "owner/repo")
    before = _tips(origin)
    _git(source, "switch", "dev")
    (source / "README.md").write_text("new development source")
    _git(source, "commit", "-am", "source-only edit")
    _git(source, "push", "origin", "HEAD:dev")
    original = doc_publish.project_lane

    def moved(*args, **kwargs):
        manifest = original(*args, **kwargs)
        _git(origin, "update-ref", "refs/heads/dev", "main")
        return manifest

    monkeypatch.setattr(doc_publish, "project_lane", moved)
    with pytest.raises(RuntimeError, match="inputs moved before publication"):
        doc_publish.refresh(checkout, "owner/repo")
    assert _tips(origin) == before


def test_current_projections_do_not_fetch_evidence(monkeypatch, tmp_path: Path):
    _, _, checkout = _repository(tmp_path)
    assert doc_publish.refresh(checkout, "owner/repo")

    def unexpected(*args, **kwargs):
        pytest.fail("Current documentation fetched the evidence corpus")

    monkeypatch.setattr(doc_publish, "prepare_checkout", unexpected)
    assert not doc_publish.refresh(checkout, "owner/repo")


def test_only_changed_evidence_lane_is_refreshed(tmp_path: Path) -> None:
    origin, source, checkout = _repository(tmp_path)
    assert doc_publish.refresh(checkout, "owner/repo")
    before = _tips(origin)
    _git(source, "switch", "--orphan", "new-evidence")
    (source / "readme.txt").write_text("new development evidence")
    _git(source, "add", ".")
    _git(source, "commit", "-m", "development evidence")
    _git(source, "push", "origin", "HEAD:build/dev")
    evidence = _git(origin, "rev-parse", "build/dev")
    assert doc_publish.refresh(checkout, "owner/repo")
    after = _tips(origin)
    assert after[0] == before[0]
    assert after[1] != before[1]
    manifest = json.loads(_git(origin, "show", "doc/dev:manifest.json"))
    assert manifest["inputs"]["build/dev"] == evidence
    assert _git(origin, "show", "build/dev:readme.txt") == "new development evidence"


def _repository(tmp_path: Path) -> tuple[Path, Path, Path]:
    origin = tmp_path / "origin.git"
    source = tmp_path / "source"
    checkout = tmp_path / "checkout"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(origin, "config", "uploadpack.allowFilter", "true")
    _git(tmp_path, "init", "-b", "main", str(source))
    _git(source, "config", "user.name", "Test")
    _git(source, "config", "user.email", "test@example.invalid")
    (source / "README.md").write_text("main source")
    (source / "step.txt").write_text("step0107\n")
    _git(source, "add", ".")
    _git(source, "commit", "-m", "stable")
    _git(source, "remote", "add", "origin", origin.as_uri())
    _git(source, "push", "origin", "HEAD:main")
    _git(source, "switch", "-c", "dev")
    (source / "README.md").write_text("dev source")
    _git(source, "commit", "-am", "development")
    _git(source, "push", "origin", "HEAD:dev")
    _git(
        tmp_path,
        "clone",
        "--depth=1",
        "--single-branch",
        "-b",
        "main",
        origin.as_uri(),
        str(checkout),
    )
    return origin, source, checkout


def _tips(origin: Path) -> tuple[str, str]:
    return (
        _git(origin, "rev-parse", "doc/main"),
        _git(origin, "rev-parse", "doc/dev"),
    )


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_accept_and_compose_one_lane_while_other_source_is_missing(tmp_path):
    from forge_dev_tools.pages.doc_compose import compose_lane
    from forge_dev_tools.pages.doc_projection import project_lane
    from forge_dev_tools.pages.git_source import GitSource
    from forge_dev_tools.pages.prepare_checkout import prepare_checkout

    origin, _, checkout = _repository(tmp_path)
    _git(origin, "update-ref", "-d", "refs/heads/dev")
    prepare_checkout(checkout, lane="main")
    projection = tmp_path / "projection"
    project_lane(
        GitSource(checkout), "owner/repo", "main", projection, independent=True
    )
    source, revision = doc_publish.accept_projection(
        checkout, "owner/repo", "main", projection
    )
    assert source == _git(origin, "rev-parse", "main")
    assert revision == _git(origin, "rev-parse", "doc/main")
    out = tmp_path / "composed"
    refs = compose_lane(checkout, "owner/repo", "main", out, doc_sha=revision)
    assert refs == {"main": source, "doc/main": revision, "build/main": ""}
    assert (out / "content/_index.md").is_file()
    assert not (out / "content/dev").exists()
    assert not (out / "source").exists()
    assert doc_publish.accept_projection(
        checkout, "owner/repo", "main", projection
    ) == (source, revision)
    (projection / "unexpected.py").write_text("raise RuntimeError('never execute')")
    with pytest.raises(ValueError, match="artifact root"):
        doc_publish.accept_projection(checkout, "owner/repo", "main", projection)
    (projection / "unexpected.py").unlink()
    _git(origin, "update-ref", "-d", "refs/heads/main")
    with pytest.raises(RuntimeError, match="source or evidence moved"):
        doc_publish.accept_projection(checkout, "owner/repo", "main", projection)
    assert _git(origin, "rev-parse", "doc/main") == revision


def test_current_projection_is_scoped_end_to_end(tmp_path):
    from forge_dev_tools.pages.doc_compose import compose_lane
    from forge_dev_tools.pages.doc_projection import project_lane
    from forge_dev_tools.pages.git_source import GitSource
    from forge_dev_tools.pages.prepare_checkout import prepare_checkout

    origin, _, checkout = _repository(tmp_path)
    prepare_checkout(checkout, lane="main", current_only=True)
    projection = tmp_path / "projection"
    manifest = project_lane(
        GitSource(checkout),
        "owner/repo",
        "main",
        projection,
        independent=True,
        current_only=True,
    )
    assert manifest["scope"] == "current"
    assert not (projection / "history-content").exists()
    with pytest.raises(ValueError, match="scope differs"):
        doc_publish.accept_projection(checkout, "owner/repo", "main", projection)
    source, revision = doc_publish.accept_projection(
        checkout, "owner/repo", "main", projection, current_only=True
    )
    with pytest.raises(ValueError, match="scope differs"):
        compose_lane(checkout, "owner/repo", "main", tmp_path / "full")
    out = tmp_path / "current"
    refs = compose_lane(checkout, "owner/repo", "main", out, current_only=True)
    assert refs == {"main": source, "doc/main": revision, "build/main": ""}
    assert not (out / "history-content").exists()
    assert (out / "content/_index.md").is_file()
    history = projection / "history-content/main"
    history.mkdir(parents=True)
    (history / "_index.md").write_text("Unexpected history")
    with pytest.raises(ValueError, match="overlaps history"):
        doc_publish.accept_projection(
            checkout, "owner/repo", "main", projection, current_only=True
        )
    assert _git(origin, "rev-parse", "doc/main") == revision
