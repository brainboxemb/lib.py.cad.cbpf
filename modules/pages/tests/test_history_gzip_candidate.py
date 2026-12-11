"""Check full gzip composition with actual immutable lane trees."""

import base64
import gzip
import hashlib
import json
import re
import subprocess

import pytest

from forge_dev_tools.pages import history_gzip_candidate, history_publish, publish
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.git_source import GitSource


def _git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


@pytest.mark.parametrize("inline", [False, True])
def test_full_gzip_candidate_preserves_record_and_unrelated_paths(tmp_path, inline):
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
        (site / prefix / "history/index.html").write_text("history overview")
        (site / prefix / "steps/index.html").write_text("alias overview")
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
        repo, parent, "owner/repo", loader, inline=inline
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
    for lane, prefix in (("main", ""), ("dev", "dev/")):
        stored = f"{prefix}history/_history_storage/{key}.bin"
        if not inline:
            assert gzip.decompress(reader.read_bytes(candidate, stored)) == raw
        else:
            assert stored not in reader.files(candidate)
        old = history_publish.read_history_records(repo, parent, lane)["step0040"]
        new = history_publish.read_history_records(repo, candidate, lane)["step0040"]
        assert new["row"] == old["row"]
        assert new["redirect_tree"] == old["redirect_tree"]
        assert new["history_tree"] != old["history_tree"]
        entry = reader.read(candidate, prefix + "history/step0040/index.html")
        assert key in entry
        if inline:
            encoded = re.search(
                r"data:application/gzip;base64,([A-Za-z0-9+/=]+)", entry
            )
            assert encoded is not None
            assert gzip.decompress(base64.b64decode(encoded[1], validate=True)) == raw
        assert f"/blob/{parent}/{prefix}history/step0040/index.html" in entry
    assert report["pages"] == 2
    assert report["records"] == 2
    assert report["objects"] == (0 if inline else 2)
    assert report["storage_ownership"] == "per-lane History"
    # Replacing either current lane must retain both immutable History stores.
    current = tmp_path / "new-current"
    current.mkdir()
    (current / "index.html").write_text("new current")
    delta = stage(repo, current, None, "current-only fixture")
    for lane in ("main", "dev"):
        previous = publish._tree_entries(repo, candidate)
        _, history = publish._split_history(repo, candidate, previous, lane)
        lane_tree = publish._write_tree(
            repo, {**publish._tree_entries(repo, delta), **history}
        )
        replaced = publish._write_tree(
            repo, publish._replace_lane_entries(repo, previous, lane_tree, lane)
        )
        for checked in ("main", "dev"):
            assert history_publish.history_identity(repo, replaced, checked) == (
                history_publish.history_identity(repo, candidate, checked)
            )
    # Existing append composes the new milestone and leaves all old assets intact.
    append = tmp_path / "append"
    for route in ("history/step0041", "steps/step0041"):
        folder = append / route
        folder.mkdir(parents=True)
        (folder / "index.html").write_text("new step")
    (append / "history/index.html").write_text("updated history overview")
    (append / "steps/index.html").write_text("updated alias overview")
    storage = append / "history/_history_storage"
    storage.mkdir()
    (storage / "new-object.bin").write_bytes(b"fixture object")
    delta = stage(repo, append, None, "append fixture")
    updated = history_publish.compose_append(
        repo,
        candidate,
        "dev",
        delta,
        {
            "step": "step0041",
            "snapshot": "a" * 40,
            "source": "b" * 40,
            "evidence": "c" * 40,
            "row": "Scope | passed | 1 | 0 | 0",
        },
    )
    routes = ["dev/history/step0040/index.html"]
    if not inline:
        routes.extend(
            [
                f"dev/history/_history_storage/{key}.bin",
                f"history/_history_storage/{key}.bin",
            ]
        )
    for route in routes:
        assert reader.read_bytes(updated, route) == reader.read_bytes(candidate, route)
    assert (
        reader.read_bytes(updated, "dev/history/_history_storage/new-object.bin")
        == b"fixture object"
    )
    assert _git(repo, "for-each-ref") == ""
