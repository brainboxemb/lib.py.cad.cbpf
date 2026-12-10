"""Check actual search indexes without staging or running Hugo."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.verification.search import (
    audit_combined_site,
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
