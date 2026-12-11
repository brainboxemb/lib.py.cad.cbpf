"""Verify newly rendered compressed bundles with real Git composition."""

import base64
import gzip
import hashlib
import json
import re
import shutil
import subprocess

import pytest

from forge_dev_tools.pages import history_publish
from forge_dev_tools.pages.git_snapshot import stage
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.history_append_preview import prepare_append_preview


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


def _render(root, steps):
    raw = (
        '<html><title>History &amp; Geometry</title><main id="content">Ω</main></html>'
    )
    for folder in ("history", "steps"):
        (root / folder).mkdir(parents=True)
        (root / folder / "index.html").write_text(folder + " overview")
        for step in steps:
            target = root / folder / step
            target.mkdir()
            (target / "index.html").write_text(
                raw if folder == "history" else "alias " + step
            )
    return raw.encode()


@pytest.mark.parametrize("inline", [False, True])
@pytest.mark.parametrize("lane", ["main", "dev"])
def test_append_bundle_reconstructs_pages_and_retains_prior_objects(
    tmp_path, lane, inline
):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    prefix = "dev/" if lane == "dev" else ""
    baseline = tmp_path / "baseline"
    baseline.mkdir()
    (baseline / "index.html").write_text("current")
    (baseline / ".nojekyll").write_bytes(b"")
    old_loader = tmp_path / "old.js"
    old_loader.write_text("// old reader")
    new_loader = tmp_path / "new.js"
    new_loader.write_text("// new reader")
    old_render = tmp_path / "old"
    _render(old_render, ["step0040"])
    old_preview = tmp_path / "old-preview"
    prepare_append_preview(
        old_render,
        old_preview,
        old_loader,
        lane=lane,
        repository="owner/repo",
        records=[_record("step0040")],
        inline=inline,
    )
    for folder in ("history", "steps"):
        shutil.copytree(old_preview / folder, baseline / prefix / folder)
    (baseline / prefix / "history/.forge-history-records.json").write_text(
        json.dumps({"step0040": _record("step0040")})
    )
    parent = stage(repo, baseline, None, "published")
    source = tmp_path / "render"
    steps = ["step0041", "step0042"] if lane == "main" else ["step0041"]
    raw = _render(source, steps)
    records = [_record(step) for step in steps]
    target = tmp_path / "preview"
    report = prepare_append_preview(
        source,
        target,
        new_loader,
        lane=lane,
        repository="owner/repo",
        records=records,
        inline=inline,
    )
    assert report["pages"] == len(steps)
    assert report["objects"] == (0 if inline else 1)
    assert report["publication_authorized"] is False
    key = hashlib.sha256(raw).hexdigest()
    for step in steps:
        entry = (target / "history" / step / "index.html").read_text()
        assert "History &amp; Geometry" in entry
        assert 'download="index.html.gz"' in entry
        assert f"/tree/{'b' * 40}" in entry
        assert f"/tree/{'c' * 40}" in entry
        assert f"/commit/{'a' * 40}" in entry
        assert "Original published HTML source" not in entry
        if inline:
            encoded = re.search(
                r"data:application/gzip;base64,([A-Za-z0-9+/=]+)", entry
            )
            assert encoded is not None
            assert gzip.decompress(base64.b64decode(encoded[1], validate=True)) == raw
        else:
            assert f"../_history_storage/{key}.bin" in entry
        assert (source / "history" / step / "index.html").read_bytes() == raw
    delta = stage(repo, target, None, "read-only append")
    if lane == "main":
        candidate = history_publish.compose_stable_fill(repo, parent, delta, records)
    else:
        candidate = history_publish.compose_append(
            repo, parent, lane, delta, records[0]
        )
    reader = GitSource(repo)
    store = prefix + "history/_history_storage/"
    if inline:
        assert store + key + ".bin" not in reader.files(candidate)
    else:
        assert (
            gzip.decompress(reader.read_bytes(candidate, store + key + ".bin")) == raw
        )
    for path in reader.files(parent):
        if path.startswith(store) or path.startswith(prefix + "history/step0040/"):
            assert reader.read_bytes(candidate, path) == reader.read_bytes(parent, path)
    for step in steps:
        assert (
            reader.read_bytes(candidate, prefix + "steps/" + step + "/index.html")
            == (source / "steps" / step / "index.html").read_bytes()
        )
    assert history_publish.read_history_records(repo, candidate, lane) == {
        record["step"]: record for record in [_record("step0040"), *records]
    }
    assert (
        len(
            [
                path
                for path in reader.files(candidate)
                if path.startswith(store + "loader-")
            ]
        )
        == 2
    )
    assert _git(repo, "for-each-ref") == ""


def test_rejects_inventory_mismatch(tmp_path):
    source = tmp_path / "render"
    _render(source, ["step0041"])
    loader = tmp_path / "loader.js"
    loader.write_text("// fixture")
    with pytest.raises(ValueError, match="selected records differ"):
        prepare_append_preview(
            source,
            tmp_path / "preview",
            loader,
            lane="dev",
            repository="owner/repo",
            records=[_record("step0042")],
        )
