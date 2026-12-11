"""Check full gzip composition with actual immutable lane trees."""

import gzip
import hashlib
import json
import subprocess

from forge_dev_tools.pages import history_gzip_candidate, history_publish
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.git_source import GitSource


def _git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def test_full_gzip_candidate_preserves_record_and_unrelated_paths(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    site = tmp_path / "site"
    raw = "<html><main>Exact Ω</main></html>".encode()
    for prefix in ("", "dev/"):
        for route in ("history/step0040", "steps/step0040"):
            folder = site / prefix / route
            folder.mkdir(parents=True)
            (folder / "index.html").write_bytes(raw)
        (site / prefix / "index.html").write_text("current " + prefix)
    (site / "test").mkdir()
    (site / "test/index.html").write_text("unchanged")
    (site / ".nojekyll").write_bytes(b"")
    first = stage(repo, site, None, "initial")
    for prefix in ("", "dev/"):
        record = {
            "step": "step0040",
            "row": "Scope | unavailable | — | — | —",
            "legacy": True,
            "history_tree": _git(
                repo, "rev-parse", f"{first}:{prefix}history/step0040"
            ),
            "redirect_tree": _git(repo, "rev-parse", f"{first}:{prefix}steps/step0040"),
        }
        (site / prefix / "history/.forge-history-records.json").write_text(
            json.dumps({"step0040": record})
        )
    parent = stage(repo, site, None, "published")
    loader = tmp_path / "loader.js"
    loader.write_text("// fixture")
    candidate, report = history_gzip_candidate.compose_gzip_candidate(
        repo, parent, "owner/repo", loader
    )
    reader = GitSource(repo)
    for route in (
        ".nojekyll",
        "index.html",
        "dev/index.html",
        "test/index.html",
        "steps/step0040/index.html",
    ):
        assert reader.read_bytes(candidate, route) == reader.read_bytes(parent, route)
    key = hashlib.sha256(raw).hexdigest()
    assert (
        gzip.decompress(reader.read_bytes(candidate, f"_history_storage/{key}.bin"))
        == raw
    )
    for lane, prefix in (("main", ""), ("dev", "dev/")):
        old = history_publish.read_history_records(repo, parent, lane)["step0040"]
        new = history_publish.read_history_records(repo, candidate, lane)["step0040"]
        assert new["row"] == old["row"]
        assert new["redirect_tree"] == old["redirect_tree"]
        assert new["history_tree"] != old["history_tree"]
        entry = reader.read(candidate, prefix + "history/step0040/index.html")
        assert key in entry
        assert f"/blob/{parent}/{prefix}history/step0040/index.html" in entry
    assert report["pages"] == 2
    assert report["records"] == 2
    assert report["objects"] == 1
    assert _git(repo, "for-each-ref") == ""
