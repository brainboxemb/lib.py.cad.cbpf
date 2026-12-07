"""Exercise standalone history orchestration against a real Git origin."""

import json
import os
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages import history_update
from forge_dev_tools.pages.git_snapshot import stage

_OVERVIEW = """<html><table><thead><tr>
<th>Step</th><th>Scope</th><th>Qualification</th><th>Passed</th>
<th>Failed/errors</th><th>Skipped</th></tr></thead><tbody>
<tr><td><a href="step0113/">step0113</a></td><td>Prior step</td>
<td>passed</td><td>12</td><td>0</td><td>1</td></tr>
</tbody></table></html>"""


def _git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def _commit(repo: Path, path: str, text: str) -> str:
    target = repo / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", path)
    return _git(repo, "rev-parse", "HEAD")


def _manifest(source: str, lane: str) -> str:
    return json.dumps(
        {
            "step": "step0114",
            "source_sha": source,
            "branch": lane,
            "exploratory": False,
            "result": "passed",
            "native_scope": "primary",
            "gates": dict.fromkeys(
                ("static", "unit", "integration", "docs", "backend"), "passed"
            ),
        }
    )


@pytest.fixture
def history_origin(tmp_path):
    origin = tmp_path / "origin.git"
    repo = tmp_path / "source"
    origin.mkdir()
    repo.mkdir()
    _git(origin, "init", "--bare", "-q")
    _git(origin, "config", "uploadpack.allowFilter", "true")
    _git(origin, "config", "uploadpack.allowReachableSHA1InWant", "true")
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    source = _commit(repo, "step.txt", "step0114")
    _git(repo, "remote", "add", "origin", origin.as_uri())
    _git(repo, "push", "origin", "HEAD:main", "HEAD:dev")
    _git(repo, "switch", "--orphan", "dev-evidence")
    _commit(repo, "step0113/prior.json", '{"old": "unique prior evidence"}')
    _commit(repo, "step0114/docs/current.json", '{"new": "selected text"}')
    _commit(repo, "step0114/examples/preview.png", "unique binary placeholder")
    evidence = _commit(repo, "step0114/manifest.json", _manifest(source, "dev"))
    _git(repo, "push", "origin", "HEAD:build/dev")
    _git(repo, "switch", "--orphan", "main-evidence")
    stable = _commit(repo, "step0114/manifest.json", _manifest(source, "main"))
    _git(repo, "push", "origin", "HEAD:build/main")
    tree = _git(repo, "rev-parse", f"{source}^{{tree}}")
    snapshot = _git(
        repo,
        "commit-tree",
        tree,
        "-p",
        source,
        "-m",
        f"Archive step0114\n\nAccepted source {source}\nEvidence {evidence}",
    )
    _git(repo, "tag", "snapshot/step0114", snapshot)
    _git(repo, "tag", "snapshot/step0112", stable)
    _git(repo, "push", "origin", "--tags")
    site = tmp_path / "existing"
    for prefix in ("", "dev/"):
        root = site / prefix
        root.mkdir(parents=True, exist_ok=True)
        (root / "index.html").write_text(f"current {prefix}")
        for route in ("history", "steps"):
            prior = root / route / "step0113"
            prior.mkdir(parents=True)
            (prior / "index.html").write_text(f"immutable {route}")
            (prior.parent / "index.html").write_text(_OVERVIEW)
    published = stage(repo, site, None, "published")
    _git(repo, "push", "origin", f"{published}:refs/heads/gh-pages")
    checkout = tmp_path / "checkout"
    _git(
        tmp_path,
        "clone",
        "--depth=1",
        "--no-tags",
        "-b",
        "main",
        origin.as_uri(),
        str(checkout),
    )
    return origin, checkout, (snapshot, source, evidence), stable


def _render_stub(site, projection, build, lane, records, record):
    assert set(records) == {"step0113"}
    assert (projection / "content/step0114/_index.md").is_file()
    for route in ("history", "steps"):
        step = build / "public" / route / record["step"]
        step.mkdir(parents=True)
        (step / "index.html").write_text(f"new {route}")
        (step.parent / "index.html").write_text("new overview")
    return {**records, record["step"]: record}


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_standalone_history_update_and_noop(
    tmp_path, history_origin, monkeypatch, lane
):
    origin, checkout, identity, stable = history_origin
    prefix = "dev/" if lane == "dev" else ""
    prior = _git(origin, "rev-parse", f"gh-pages:{prefix}history/step0113")
    current = _git(origin, "rev-parse", f"gh-pages:{prefix}index.html")
    assert history_update.publish_bootstrap(checkout, lane)
    assert not history_update.publish_bootstrap(checkout, lane)
    before = _git(origin, "rev-parse", "gh-pages")
    monkeypatch.setattr(history_update, "render_append", _render_stub)
    bundle = tmp_path / "bundle"
    history_update.prepare_update(checkout, "owner/repo", lane, "step0114", bundle)
    assert _git(origin, "rev-parse", "gh-pages") == before
    manifest = json.loads((bundle / "manifest.json").read_text())
    assert (
        tuple(manifest[key] for key in ("snapshot", "source", "evidence")) == identity
    )
    if lane == "main":
        assert manifest["visibility"] == {"source": identity[1], "evidence": stable}
    else:
        assert manifest["visibility"] is None
    # The unrelated historical tag was not fetched.
    result = subprocess.run(
        ["git", "rev-parse", "--verify", "refs/tags/snapshot/step0112"],
        cwd=checkout,
        capture_output=True,
        check=False,
    )
    assert result.returncode != 0
    page = bundle / "public/history/step0114/index.html"
    original = page.read_text()
    page.write_text("changed after qualification")
    with pytest.raises(ValueError, match="output identities differ"):
        history_update.publish_update(checkout, lane, "step0114", bundle)
    assert _git(origin, "rev-parse", "gh-pages") == before
    page.write_text(original)
    assert history_update.publish_update(checkout, lane, "step0114", bundle)
    assert _git(origin, "rev-parse", f"gh-pages:{prefix}history/step0113") == prior
    assert _git(origin, "rev-parse", f"gh-pages:{prefix}index.html") == current
    assert _git(origin, "show", f"gh-pages:{prefix}history/step0114/index.html")
    accepted = _git(origin, "rev-parse", "gh-pages")

    retry = tmp_path / "retry"
    history_update.prepare_update(checkout, "owner/repo", lane, "step0114", retry)
    assert {path.name for path in retry.iterdir()} == {"manifest.json"}
    assert not history_update.publish_update(checkout, lane, "step0114", retry)
    assert _git(origin, "rev-parse", "gh-pages") == accepted


def test_stable_visibility_requires_exact_primary_qualification(history_origin):
    origin, checkout, identity, stable = history_origin
    assert history_update.stable_visibility(checkout, "step0114") == {
        "source": identity[1],
        "evidence": stable,
    }
    _git(origin, "update-ref", "refs/heads/build/main", identity[2])
    with pytest.raises(ValueError, match="not fully qualified"):
        history_update.stable_visibility(checkout, "step0114")


def test_history_fetch_excludes_previous_evidence_and_unread_binary(history_origin):
    origin, checkout, identity, _ = history_origin
    _, _, evidence = history_update.resolve_accepted(checkout, "step0114")
    assert evidence == identity[2]

    def available(path):
        oid = _git(origin, "rev-parse", f"{evidence}:{path}")
        return (
            subprocess.run(
                ["git", "cat-file", "-e", oid],
                cwd=checkout,
                env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
                capture_output=True,
                check=False,
            ).returncode
            == 0
        )

    assert not available("step0113/prior.json")
    assert not available("step0114/docs/current.json")
    assert not available("step0114/examples/preview.png")
    history_update.prefetch_step_evidence(checkout, evidence, "step0114")
    assert available("step0114/docs/current.json")
    assert not available("step0113/prior.json")
    assert not available("step0114/examples/preview.png")
