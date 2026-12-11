"""Verify incremental history composition using real immutable Git trees."""

import json
import subprocess

import pytest

from forge_dev_tools.pages import history_publish
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.history_publish import compose_append, history_identity
from forge_dev_tools.pages.publish import publish_lane


def _git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def _record(step):
    return {
        "step": step,
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Scope | passed | 1 | 0 | 0",
    }


def _output(root, step):
    for route in ("history", "steps"):
        folder = root / route / step
        folder.mkdir(parents=True)
        (folder / "index.html").write_text(f"{route} {step}")
        (folder.parent / "index.html").write_text(f"overview {step}")
    css = root / "history/css" / f"{step}.css"
    css.parent.mkdir()
    css.write_text(step)
    sitemap = root / "history/sitemap.xml"
    sitemap.write_text(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>https://example.org/history/{step}/</loc></url></urlset>"
    )


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_two_appends_preserve_all_previous_step_trees(tmp_path, lane):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    prefix = "dev/" if lane == "dev" else ""
    existing = tmp_path / "existing"
    root = existing / prefix
    _output(root, "step0112")
    records = {"step0112": _record("step0112")}
    index = root / "history/.forge-history-records.json"
    index.write_text(json.dumps(records))
    (root / "index.html").write_text("current")
    (existing / "test").mkdir()
    (existing / "test/index.html").write_text("test lane")
    parent = stage(repo, existing, None, "bootstrap")
    original_current = _git(repo, "rev-parse", f"{parent}:{prefix}index.html")
    original_test = _git(repo, "rev-parse", f"{parent}:test")
    old_steps = {}
    for step in ("step0113", "step0114"):
        prior = "step0112" if step == "step0113" else "step0113"
        for route in ("history", "steps"):
            path = f"{prefix}{route}/{prior}"
            old_steps[path] = _git(repo, "rev-parse", f"{parent}:{path}")
        delta = tmp_path / step
        _output(delta, step)
        staged = stage(repo, delta, None, "new step")
        tree = compose_append(repo, parent, lane, staged, _record(step))
        assert _git(repo, "rev-parse", f"{tree}:{prefix}index.html") == original_current
        assert _git(repo, "rev-parse", f"{tree}:test") == original_test
        for path, identity in old_steps.items():
            assert _git(repo, "rev-parse", f"{tree}:{path}") == identity
        assert _git(repo, "show", f"{tree}:{prefix}history/{step}/index.html")
        assert _git(repo, "show", f"{tree}:{prefix}steps/{step}/index.html")
        records[step] = _record(step)
        assert (
            json.loads(
                _git(
                    repo, "show", f"{tree}:{prefix}history/.forge-history-records.json"
                )
            )
            == records
        )
        assert compose_append(repo, tree, lane, staged, _record(step)) == tree
        parent = tree
    sitemap = _git(repo, "show", f"{parent}:{prefix}history/sitemap.xml")
    for step in records:
        assert step in sitemap
        assert _git(repo, "show", f"{parent}:{prefix}history/css/{step}.css") == step
    with pytest.raises(ValueError, match="Existing history identity differs"):
        compose_append(
            repo,
            parent,
            lane,
            staged,
            {**_record("step0114"), "source": "d" * 40},
        )


def test_history_append_retries_disjoint_current_publication(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    origin = tmp_path / "origin.git"
    repo.mkdir()
    origin.mkdir()
    _git(origin, "init", "--bare", "-q")
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "user.email", "test@example.invalid")
    (repo / "source.txt").write_text("source")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "source")
    source = _git(repo, "rev-parse", "HEAD")
    _git(repo, "remote", "add", "origin", str(origin))
    _git(repo, "tag", "snapshot/step0114", source)
    _git(
        repo,
        "push",
        "origin",
        "main",
        "HEAD:build/main",
        "HEAD:doc/main",
        "refs/tags/snapshot/step0114",
    )
    refs = dict.fromkeys(("main", "build/main", "doc/main"), source)
    existing = tmp_path / "existing"
    _output(existing, "step0113")
    (existing / "index.html").write_text("old current")
    (existing / "history/.forge-history-records.json").write_text(
        json.dumps({"step0113": _record("step0113")})
    )
    assert publish_lane(repo, existing, "main", refs)
    parent = _git(origin, "rev-parse", "gh-pages")
    lease = history_identity(repo, parent, "main")
    old_step = _git(repo, "rev-parse", f"{parent}:history/step0113")
    new = tmp_path / "new"
    _output(new, "step0114")
    current = tmp_path / "current"
    current.mkdir()
    (current / "index.html").write_text("new current")
    push = history_publish.push_snapshots
    injected = False

    def concurrent(root, expected, commits):
        nonlocal injected
        if not injected:
            injected = True
            assert publish_lane(repo, current, "main", refs, current_only=True)
        return push(root, expected, commits)

    monkeypatch.setattr(history_publish, "push_snapshots", concurrent)
    record = {**_record("step0114"), "snapshot": source}
    assert history_publish.publish_append(repo, new, "main", record, lease)
    assert injected
    parent = _git(origin, "rev-parse", "gh-pages")
    assert _git(origin, "show", "gh-pages:index.html") == "new current"
    assert _git(origin, "rev-parse", "gh-pages:history/step0113") == old_step
    assert _git(origin, "show", "gh-pages:history/step0114/index.html")
    with pytest.raises(RuntimeError, match="History moved"):
        history_publish.publish_append(repo, new, "main", record, lease)
    assert not history_publish.publish_append(
        repo, new, "main", record, history_identity(repo, parent, "main")
    )


def test_stable_backfill_preserves_later_step_and_other_lanes(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    existing = tmp_path / "existing"
    _output(existing, "step0137")
    old = {"step0137": _record("step0137")}
    (existing / "history/.forge-history-records.json").write_text(json.dumps(old))
    for lane in ("dev", "test"):
        (existing / lane).mkdir()
        (existing / lane / "index.html").write_text(lane)
    (existing / "index.html").write_text("stable current")
    parent = stage(repo, existing, None, "published")
    delta = tmp_path / "delta"
    _output(delta, "step0126")
    for route in ("history", "steps"):
        folder = delta / route / "step0136"
        folder.mkdir()
        (folder / "index.html").write_text("new step")
    additions = [_record("step0126"), _record("step0136")]
    staged = stage(repo, delta, None, "missing steps")
    combined = history_publish.compose_stable_fill(repo, parent, staged, additions)
    for path in ("history/step0137", "steps/step0137", "index.html", "dev", "test"):
        assert _git(repo, "rev-parse", f"{combined}:{path}") == _git(
            repo, "rev-parse", f"{parent}:{path}"
        )
    after = history_publish.read_history_records(repo, combined, "main")
    assert set(after) == {"step0126", "step0136", "step0137"}
    assert after["step0137"] == old["step0137"]
    assert (
        history_publish.compose_stable_fill(repo, combined, staged, additions)
        == combined
    )
