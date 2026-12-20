"""Check actual search indexes without staging or running Hugo."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.verification.search import (
    audit_combined_site,
    audit_google_indexing,
    audit_independent_lane,
)


def test_search_audit_rejects_non_current_routes(tmp_path: Path) -> None:
    base = "/forge/"
    for name in (
        "index.html",
        "dev/index.html",
        "pr/index.html",
        "history/index.html",
        "dev/history/index.html",
        "steps/index.html",
        "dev/steps/index.html",
    ):
        page = tmp_path / name
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text("page")
    index = tmp_path / "en.search-data.min.hash.json"
    index.write_text(json.dumps({base: {}, f"{base}dev/": {}}))
    audit_combined_site(tmp_path, base)
    for route in (
        "history/",
        "dev/history/",
        "dev/steps/",
        "pr/",
        "candidate-specification-preview/",
    ):
        index.write_text(json.dumps({f"{base}{route}": {}}))
        with pytest.raises(ValueError, match="Non-current search route"):
            audit_combined_site(tmp_path, base)
    index.write_text(json.dumps({base: {}}))
    (tmp_path / "history/en.search-data.min.hash.json").write_text("{}")
    with pytest.raises(ValueError, match="History unexpectedly contains"):
        audit_combined_site(tmp_path, base)


def test_independent_search_only_reads_current_lane(tmp_path):
    (tmp_path / "index.html").write_text("lane")
    index = tmp_path / "en.search-data.json"
    index.write_text(json.dumps({"/forge/dev/": {}}))
    audit_independent_lane(tmp_path, "/forge/dev/", "dev")
    index.write_text(json.dumps({"/forge/": {}}))
    with pytest.raises(ValueError, match="outside lane"):
        audit_independent_lane(tmp_path, "/forge/dev/", "dev")
    with pytest.raises(ValueError, match="unexpectedly contains"):
        audit_independent_lane(tmp_path, "/forge/test/", "test")
    index.unlink()
    audit_independent_lane(tmp_path, "/forge/test/", "test")


def test_google_indexing_audit_checks_metadata_and_stable_sitemap(tmp_path):
    page = tmp_path / "index.html"
    page.write_text("<html><head></head></html>")
    sitemap = tmp_path / "sitemap.xml"
    base = "/lib.py.cad.cbpf/"

    def sitemap_with(route):
        sitemap.write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            f'<url><loc>https://brainboxemb.github.io{base}{route}</loc></url></urlset>'
        )

    sitemap_with("api/")
    audit_google_indexing(tmp_path, base, "main")
    sitemap_with("dev/api/")
    with pytest.raises(ValueError, match="Nonproduction URL"):
        audit_google_indexing(tmp_path, base, "main")
    with pytest.raises(ValueError, match="Incorrect Googlebot"):
        audit_google_indexing(tmp_path, base + "dev/", "dev")
    page.write_text('<meta name="googlebot" content="noindex, follow">')
    audit_google_indexing(tmp_path, base + "dev/", "dev")
    audit_google_indexing(tmp_path, base + "test/", "test")
    with pytest.raises(ValueError, match="Incorrect Googlebot"):
        audit_google_indexing(tmp_path, base, "main")
