"""The doc projection must not rewrite accepted evidence or invent qualification."""

import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.doc_projection import project_lane
from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource


@pytest.mark.parametrize(
    "guide_path", ["model-authoring.md", "docs/dhf/model-authoring.md"]
)
def test_dev_projection_preserves_pages_and_separates_stale_agent(
    tmp_path: Path, guide_path: str
):
    repo = tmp_path / "repo"
    repo.mkdir()
    git = _init(repo)
    old = git("rev-parse", "HEAD")
    _write(repo, guide_path, "current source guide")
    api_prefix = "" if guide_path == "model-authoring.md" else "api/"
    for name in ("api-bindings.yml", "api-concepts.yml"):
        _write(repo, api_prefix + name, "exact metadata")
    git("add", ".")
    git("commit", "-m", "source-only change")
    current = git("rev-parse", "HEAD")
    git("update-ref", "refs/remotes/origin/dev", current)
    git("switch", "--orphan", "evidence")
    _write(repo, "agent/manifest.json", json.dumps({"source_sha": old}))
    (repo / "agent/index.md").write_bytes(b"old source agent records\r\n")
    _write(repo, "agent/test.json", '{"test": "observed"}')
    _write(repo, "agent/preview.png", "not documentation")
    _write(repo, "step0107/model.sc", "native model")
    git("add", ".")
    git("commit", "-m", "evidence")
    build = git("rev-parse", "HEAD")
    git("update-ref", "refs/remotes/origin/build/dev", build)
    git("switch", "dev")

    reader = GitSource(repo)
    normal = tmp_path / "normal"
    SiteGenerator(reader, "owner/repo").generate(
        normal / "content", normal / "history-content", data_root=normal / "data"
    )
    out = tmp_path / "doc"
    manifest = project_lane(reader, "owner/repo", "dev", out)
    assert manifest["inputs"] == {
        "dev": current,
        "build/dev": build,
        "renderer": current,
    }
    assert manifest["agent"] == {
        "source_sha": old,
        "build_sha": build,
        "stale": True,
    }
    assert json.loads((out / "manifest.json").read_text()) == manifest
    for folder in ("content/dev", "history-content/dev"):
        assert _files(out / folder) == _files(normal / folder)
    assert (out / "source" / guide_path).read_text() == "current source guide"
    assert len(list((out / "source").rglob("model-authoring.md"))) == 1
    assert (out / "source/api/Box.md").is_file()
    for name in ("api-bindings.yml", "api-concepts.yml"):
        assert (out / "source" / (api_prefix + name)).read_text() == "exact metadata"
        assert len(list((out / "source").rglob(name))) == 1
    assert (out / "source/docs/dhf/requirements/README.md").is_file()
    assert not (out / "source/docs/notes").exists()
    assert not (out / "source/src").exists()
    assert (out / "agent/index.md").read_bytes() == b"old source agent records\r\n"
    assert (out / "agent/test.json").read_text() == '{"test": "observed"}'
    assert not (out / "agent/preview.png").exists()
    assert not (out / "step0107").exists()
    assert git("rev-parse", "HEAD") == current
    assert git("rev-parse", "refs/remotes/origin/build/dev") == build
    with pytest.raises(ValueError, match="destination"):
        project_lane(reader, "owner/repo", "dev", out)


def test_main_projection_without_build_is_source_only(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git = _init(repo)
    head = git("rev-parse", "HEAD")
    out = tmp_path / "doc"
    manifest = project_lane(GitSource(repo), "owner/repo", "main", out)
    assert manifest["inputs"] == {
        "main": head,
        "dev": head,
        "build/main": None,
        "renderer": head,
    }
    assert manifest["agent"] is None
    assert (out / "content/_index.md").is_file()
    assert (out / "history-content/main/_index.md").is_file()
    assert not (out / "content/dev").exists()
    assert not (out / "agent").exists()
    assert not (out / "source/docs/notes").exists()


def test_projection_rejects_moved_inputs_without_partial_output(
    tmp_path: Path, monkeypatch
):
    repo = tmp_path / "repo"
    repo.mkdir()
    git = _init(repo)
    head = git("rev-parse", "HEAD")
    (repo / "README.md").write_text("new source")
    git("commit", "-am", "second source")
    newer = git("rev-parse", "HEAD")
    reader = GitSource(repo)
    original = SiteGenerator.generate_lane

    def moved(generator, *args, **kwargs):
        original(generator, *args, **kwargs)
        git("update-ref", "refs/remotes/origin/dev", newer, head)

    monkeypatch.setattr(SiteGenerator, "generate_lane", moved)
    out = tmp_path / "doc"
    with pytest.raises(RuntimeError, match="inputs moved"):
        project_lane(reader, "owner/repo", "dev", out)
    assert not out.exists()


def _init(repo: Path):
    def git(*args: str) -> str:
        return subprocess.check_output(
            ["git", "-C", str(repo), *args], text=True
        ).strip()

    git("init", "-b", "dev")
    git("config", "user.name", "Test")
    git("config", "user.email", "test@example.invalid")
    for path, content in (
        ("step.txt", "step0107\n"),
        ("README.md", "CBPF source"),
        ("api/Box.md", "public API"),
        ("src/model.py", "not copied"),
        ("docs/dhf/requirements/README.md", "controlled requirements"),
        ("docs/notes/plan.md", "private planning"),
    ):
        _write(repo, path, content)
    git("add", ".")
    git("commit", "-m", "source")
    head = git("rev-parse", "HEAD")
    for lane in ("main", "dev"):
        git("update-ref", f"refs/remotes/origin/{lane}", head)
    return git


def _write(root: Path, path: str, content: str) -> None:
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def _files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file()
    }


def test_independent_main_projection_has_no_development_ref(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    git = _init(repo)
    head = git("rev-parse", "HEAD")
    git("update-ref", "-d", "refs/remotes/origin/dev")
    out = tmp_path / "doc"
    manifest = project_lane(
        GitSource(repo), "owner/repo", "main", out, independent=True
    )
    assert manifest["inputs"] == {"main": head, "build/main": None, "renderer": head}
    assert (out / "content/_index.md").is_file()
    assert "dev/guide/plan/" in (out / "content/_index.md").read_text()
    assert not (out / "content/guide/plan/index.md").exists()
