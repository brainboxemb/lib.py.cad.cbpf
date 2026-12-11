"""Verify the read-only migration composition with actual Git trees."""

import json
import subprocess

from forge_dev_tools.pages import history_capacity, history_publish
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.hosting import _measure_tree


def _git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_candidate_preserves_other_paths_and_original_legacy_identity(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    old = tmp_path / "old"
    for folder in ("history/step0040", "steps/step0040", "test", "dev"):
        (old / folder).mkdir(parents=True)
        (old / folder / "index.html").write_text(folder)
    (old / "index.html").write_text("current")
    initial = stage(repo, old, None, "initial")
    record = {
        "step": "step0040",
        "row": "Scope | unavailable | — | — | —",
        "legacy": True,
        "history_tree": _git(repo, "rev-parse", f"{initial}:history/step0040"),
        "redirect_tree": _git(repo, "rev-parse", f"{initial}:steps/step0040"),
    }
    (old / "history/.forge-history-records.json").write_text(
        json.dumps({"step0040": record})
    )
    parent = stage(repo, old, None, "published")
    delta = tmp_path / "delta"
    (delta / "history/step0040").mkdir(parents=True)
    (delta / "history/step0040/index.html").write_text("smaller")
    (delta / "history/css").mkdir()
    (delta / "history/css/history.min.css").write_text("css")
    staged = stage(repo, delta, None, "candidate")
    receipt = {"record": record, "published_sha": parent}
    candidate = history_capacity._compose_replacement(
        repo, parent, parent, "main", staged, receipt
    )
    for path in ("index.html", "steps", "test", "dev"):
        assert _git(repo, "rev-parse", f"{candidate}:{path}") == _git(
            repo, "rev-parse", f"{parent}:{path}"
        )
    after = history_publish.read_history_records(repo, candidate, "main")["step0040"]
    assert after["row"] == record["row"]
    assert after["history_tree"] != record["history_tree"]
    assert after["redirect_tree"] == record["redirect_tree"]
    migration = json.loads(
        _git(repo, "show", f"{candidate}:history/.forge-history-migration.json")
    )
    assert migration["original_record"] == record
    assert migration["candidate_record"] == after
    assert (
        history_publish.read_history_records(repo, parent, "main")["step0040"] == record
    )


def test_candidate_size_counts_each_path_and_new_blob(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    root = tmp_path / "root"
    root.mkdir()
    (root / "index.html").write_text("same")
    (root / "alias.html").write_text("same")
    parent = stage(repo, root, None, "published")
    tree = _git(repo, "rev-parse", f"{parent}^{{tree}}")
    baseline = history_capacity._candidate_inventory(repo, tree, {})
    known = history_capacity._known_sizes(repo, tree, baseline)
    assert _measure_tree(baseline)[:2] == (8, 2)
    (root / "extra.html").write_text("new")
    new = stage(repo, root, None, "candidate")
    candidate = _git(repo, "rev-parse", f"{new}^{{tree}}")
    inventory = history_capacity._candidate_inventory(repo, candidate, known)
    assert _measure_tree(inventory)[:2] == (11, 3)


def test_batch_preserves_explicit_records_and_retains_legacy_identity(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    old = tmp_path / "old"
    for folder in (
        "history/step0040",
        "steps/step0040",
        "history/step0116",
        "steps/step0116",
    ):
        (old / folder).mkdir(parents=True)
        (old / folder / "index.html").write_text(folder)
    (old / "index.html").write_text("current")
    initial = stage(repo, old, None, "initial")
    legacy = {
        "step": "step0040",
        "row": "Scope | unavailable | — | — | —",
        "legacy": True,
        "history_tree": _git(repo, "rev-parse", f"{initial}:history/step0040"),
        "redirect_tree": _git(repo, "rev-parse", f"{initial}:steps/step0040"),
    }
    explicit = {
        "step": "step0116",
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Scope | passed | 1 | 0 | 0",
    }
    (old / "history/.forge-history-records.json").write_text(
        json.dumps({"step0040": legacy, "step0116": explicit})
    )
    parent = stage(repo, old, None, "published")
    delta = tmp_path / "delta"
    for step in ("step0040", "step0116"):
        folder = delta / "history" / step
        folder.mkdir(parents=True)
        (folder / "index.html").write_text("smaller")
    staged = stage(repo, delta, None, "candidate")
    receipts = [
        {"record": record, "published_sha": parent}
        for record in (legacy, explicit)
    ]
    candidate = history_capacity._compose_replacements(
        repo, parent, parent, "main", staged, receipts
    )
    records = history_publish.read_history_records(repo, candidate, "main")
    assert records["step0116"] == explicit
    assert records["step0040"]["row"] == legacy["row"]
    assert records["step0040"]["history_tree"] != legacy["history_tree"]
    assert _git(repo, "rev-parse", f"{candidate}:steps") == _git(
        repo, "rev-parse", f"{parent}:steps"
    )
    migration = json.loads(
        _git(repo, "show", f"{candidate}:history/.forge-history-migration.json")
    )
    assert [row["original_record"] for row in migration["replacements"]] == [
        legacy,
        explicit,
    ]
