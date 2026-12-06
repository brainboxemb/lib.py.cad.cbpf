"""A real Git origin proves Pages needs only the documentation commits."""

import json
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.doc_compose import (
    compose_documents,
    compose_lane,
    prepare_documents,
)

REPO = "owner/repo"


def test_compose_exact_lanes_without_fetching_build_or_dev(tmp_path: Path):
    origin, _, checkout, refs = _repository(tmp_path)
    assert _git(checkout, "rev-parse", "HEAD") == refs["main"]
    expected = prepare_documents(checkout)
    assert expected == refs
    out = tmp_path / "site"
    compose_documents(checkout, REPO, expected, out)
    assert (out / "content/_index.md").read_text() == "main landing"
    assert (out / "content/dev/_index.md").read_text() == "dev landing"
    assert (out / "content/pr/_index.md").read_text() == "test landing"
    assert (out / "history-content/main/_index.md").read_text() == "main history"
    assert (out / "history-content/dev/_index.md").read_text() == "dev history"
    assert (out / "data/forge/modeling/main.json").is_file()
    assert (out / "data/forge/modeling/dev.json").is_file()
    assert (out / "data/forge/developer/dev.json").is_file()
    assert not (out / "source").exists()
    assert not (out / "agent").exists()
    assert not (out / "manifest.json").exists()
    for name in ("dev", "build/main", "build/dev", "build/test"):
        result = subprocess.run(
            ["git", "-C", str(checkout), "cat-file", "-e", refs[name]],
            capture_output=True,
            check=False,
        )
        assert result.returncode != 0, name
    assert _git(origin, "rev-parse", "main") == refs["main"]


def test_stale_documentation_is_not_substituted(tmp_path: Path):
    origin, _, checkout, refs = _repository(tmp_path)
    _git(origin, "update-ref", "refs/heads/dev", refs["main"])
    expected = prepare_documents(checkout)
    assert expected["dev"] != refs["dev"]
    out = tmp_path / "site"
    with pytest.raises(RuntimeError, match="Stale documentation projection"):
        compose_documents(checkout, REPO, expected, out)
    assert not out.exists()


def test_candidate_cannot_overwrite_stable_pages(tmp_path: Path):
    _, source, checkout, _ = _repository(tmp_path)
    _git(source, "switch", "doc-test")
    _write(source, "content/_index.md", "candidate pretending to be stable")
    _git(source, "add", ".")
    _git(source, "commit", "-m", "wrong lane content")
    _git(source, "push", "origin", "HEAD:doc/test")
    expected = prepare_documents(checkout)
    out = tmp_path / "site"
    with pytest.raises(ValueError, match="Unexpected document input in test"):
        compose_documents(checkout, REPO, expected, out)
    assert not out.exists()


def test_missing_document_lane_fails_before_fetch(tmp_path: Path):
    origin, _, checkout, _ = _repository(tmp_path)
    _git(origin, "update-ref", "-d", "refs/heads/doc/test")
    with pytest.raises(ValueError, match="Missing publication ref: doc/test"):
        prepare_documents(checkout)
    result = subprocess.run(
        ["git", "-C", str(checkout), "rev-parse", "--verify", "origin/doc/main"],
        capture_output=True,
        check=False,
    )
    assert result.returncode != 0


def test_moved_refs_abort_composition(tmp_path: Path):
    origin, _, checkout, refs = _repository(tmp_path)
    expected = prepare_documents(checkout)
    _git(origin, "update-ref", "refs/heads/build/test", refs["main"])
    out = tmp_path / "site"
    with pytest.raises(RuntimeError, match="inputs moved during composition"):
        compose_documents(checkout, REPO, expected, out)
    assert not out.exists()


def test_agent_links_pin_copied_reader_records_only(tmp_path: Path):
    origin, source, checkout, refs = _repository(tmp_path)
    old = _add_agent_data(source, refs)
    expected = prepare_documents(checkout)
    out = tmp_path / "site"
    compose_documents(checkout, REPO, expected, out)
    data = json.loads((out / "data/forge/developer/dev.json").read_text())
    prefix = f"https://github.com/{REPO}/blob/{expected['doc/dev']}/"
    assert data["bundle_link"] == prefix + "agent/index.md"
    assert data["projection_link"] == prefix + "manifest.json"
    assert data["accepted_baseline"]["evidence_root_link"] == (
        f"https://github.com/{REPO}/tree/{refs['build/dev']}"
    )
    assert (
        data["accepted_baseline"]["index_link"] == prefix + "agent/evidence/index.json"
    )
    assert (
        data["accepted_baseline"]["manifest_link"]
        == old["accepted_baseline"]["manifest_link"]
    )
    assert (
        data["accepted_baseline"]["verification_link"]
        == old["accepted_baseline"]["verification_link"]
    )
    assert data["stale"] is True
    assert data["source_sha"] == old["source_sha"]
    assert (
        json.loads(_git(origin, "show", "doc/dev:data/forge/developer/dev.json")) == old
    )


def test_agent_reader_missing_copy_fails_closed(tmp_path: Path):
    _, source, checkout, refs = _repository(tmp_path)
    _add_agent_data(source, refs)
    (source / "agent/evidence/index.json").unlink()
    _git(source, "add", "-A")
    _git(source, "commit", "-m", "incomplete agent projection")
    _git(source, "push", "origin", "HEAD:doc/dev")
    expected = prepare_documents(checkout)
    out = tmp_path / "site"
    with pytest.raises(ValueError, match="Invalid copied agent reader link"):
        compose_documents(checkout, REPO, expected, out)
    assert not out.exists()


def _add_agent_data(source, refs):
    _git(source, "switch", "doc-dev")
    manifest = json.loads((source / "manifest.json").read_text())
    manifest["agent"] = {
        "source_sha": refs["main"],
        "build_sha": refs["build/dev"],
        "stale": True,
    }
    prefix = f"https://github.com/{REPO}/blob/{refs['build/dev']}/"
    data = {
        "source_sha": refs["main"],
        "stale": True,
        "bundle_link": prefix + "agent/index.md",
        "accepted_baseline": {
            "index_link": prefix + "agent/evidence/index.json",
            "manifest_link": prefix + "step0107/manifest.json",
            "verification_link": prefix + "step0107/tests/verification.json",
        },
    }
    _write(source, "manifest.json", json.dumps(manifest))
    _write(source, "agent/manifest.json", json.dumps({"source_sha": refs["main"]}))
    _write(source, "agent/evidence/index.json", "{}")
    _write(source, "data/forge/developer/dev.json", json.dumps(data))
    _git(source, "add", ".")
    _git(source, "commit", "-m", "copy agent data and reader records")
    _git(source, "push", "origin", "HEAD:doc/dev")
    return data


def _repository(tmp_path):
    origin = tmp_path / "origin.git"
    source = tmp_path / "source"
    checkout = tmp_path / "checkout"
    _git(tmp_path, "init", "--bare", str(origin))
    _git(tmp_path, "init", "-b", "main", str(source))
    _git(source, "config", "user.name", "Test")
    _git(source, "config", "user.email", "test@example.invalid")
    _git(source, "remote", "add", "origin", str(origin))

    refs = {}
    _write(source, "README.md", "trusted renderer")
    _commit(source, "main")
    refs["main"] = _git(source, "rev-parse", "HEAD")
    _git(source, "push", "origin", "HEAD:main")
    _git(source, "switch", "-c", "dev")
    _write(source, "README.md", "development source")
    _commit(source, "dev")
    refs["dev"] = _git(source, "rev-parse", "HEAD")
    _git(source, "push", "origin", "HEAD:dev")
    for lane in ("main", "dev", "test"):
        _git(source, "switch", "--orphan", f"build-{lane}")
        _write(source, "native.sc", f"heavy {lane} evidence")
        _commit(source, f"build {lane}")
        refs[f"build/{lane}"] = _git(source, "rev-parse", "HEAD")
        _git(source, "push", "origin", f"HEAD:build/{lane}")
    for lane in ("main", "dev", "test"):
        _git(source, "switch", "--orphan", f"doc-{lane}")
        manifest = {
            "schema": 1,
            "kind": "documentation-projection",
            "repository": REPO,
            "lane": lane,
            "agent": None,
        }
        if lane == "test":
            manifest["owner"] = {
                "status": "published",
                "pr": 7,
                "base": "dev",
                "base_sha": refs["dev"],
                "head_sha": "a" * 40,
                "merge_sha": "b" * 40,
                "run_id": 1,
                "conclusion": "success",
            }
            names = {"build/test", "dev"}
            _write(source, "content/pr/_index.md", "test landing")
        else:
            names = {lane, "dev", f"build/{lane}"}
            folder = "content" if lane == "main" else "content/dev"
            _write(source, f"{folder}/_index.md", f"{lane} landing")
            _write(source, f"history-content/{lane}/_index.md", f"{lane} history")
            _write(source, f"data/forge/modeling/{lane}.json", "{}")
            _write(source, "source/README.md", "agent-readable source")
            if lane == "dev":
                _write(source, "agent/index.md", "agent context")
                _write(source, "data/forge/developer/dev.json", "{}")
        manifest["inputs"] = {name: refs[name] for name in names}
        manifest["inputs"]["renderer"] = refs["main"]
        _write(source, "manifest.json", json.dumps(manifest))
        _commit(source, f"doc {lane}")
        refs[f"doc/{lane}"] = _git(source, "rev-parse", "HEAD")
        _git(source, "push", "origin", f"HEAD:doc/{lane}")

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
    return origin, source, checkout, refs


def _write(root: Path, path: str, content: str) -> None:
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def _commit(repo: Path, message: str) -> None:
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", message)


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_test_lane_ignores_main_and_stale_other_documents(tmp_path):
    origin, _, checkout, refs = _repository(tmp_path)
    _git(origin, "update-ref", "-d", "refs/heads/doc/main")
    _git(origin, "update-ref", "-d", "refs/heads/doc/dev")
    out = tmp_path / "test-output"
    expected = compose_lane(checkout, REPO, "test", out)
    assert expected == {
        "build/test": refs["build/test"],
        "dev": refs["dev"],
        "doc/test": refs["doc/test"],
    }
    assert (out / "content/pr/_index.md").read_text() == "test landing"
    _git(origin, "update-ref", "refs/heads/dev", refs["main"])
    with pytest.raises(RuntimeError, match="Stale documentation lane"):
        compose_lane(checkout, REPO, "test", tmp_path / "stale")
