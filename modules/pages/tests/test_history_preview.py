"""Verify the experimental reader's path and byte accounting."""

import gzip
import hashlib

import pytest

from forge_dev_tools.pages.history_preview import prepare_gzip_preview


def test_preview_preserves_paths_and_exact_page_objects(tmp_path):
    source = tmp_path / "source"
    step = source / "history/step0113"
    step.mkdir(parents=True)
    page = step / "index.html"
    raw = "<html><main id='content'>Ω</main></html>".encode()
    page.write_bytes(raw)
    (source / "other.html").write_text("unchanged")
    loader = tmp_path / "loader.js"
    loader.write_text("// fixture")
    target = tmp_path / "preview"
    report = prepare_gzip_preview(
        source,
        target,
        loader,
        step="step0113",
        repository="owner/repo",
        published="a" * 40,
    )
    digest = hashlib.sha256(raw).hexdigest()
    entry = (target / "history/step0113/index.html").read_text()
    assert f'data-sha256="{digest}"' in entry
    assert f"../../_history_storage/{digest}.bin" in entry
    assert f"owner/repo/blob/{'a' * 40}/dev/history/step0113/index.html" in entry
    assert (
        gzip.decompress((target / "_history_storage" / (digest + ".bin")).read_bytes())
        == raw
    )
    assert page.read_bytes() == raw
    assert (target / "other.html").read_bytes() == b"unchanged"
    assert report["pages"] == report["objects"] == 1
    assert report["preview_bytes"] == sum(
        path.stat().st_size for path in target.rglob("*") if path.is_file()
    )
    assert report["publication_authorized"] is False


def test_preview_does_not_replace_an_existing_directory(tmp_path):
    with pytest.raises(ValueError, match="Invalid History preview"):
        prepare_gzip_preview(
            tmp_path,
            tmp_path,
            tmp_path / "loader.js",
            step="step0113",
            repository="owner/repo",
            published="a" * 40,
        )
