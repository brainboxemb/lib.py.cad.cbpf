"""Verify incremental history composition using real immutable Git trees."""

import json
import subprocess
import pytest

from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.history_publish import compose_append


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
        assert json.loads(
            _git(repo, "show", f"{tree}:{prefix}history/.forge-history-records.json")
        ) == records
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
