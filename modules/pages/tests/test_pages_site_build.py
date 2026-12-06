"""Verify independent Hugo staging, search isolation and legacy URLs."""

import json
import tomllib
from pathlib import Path

import pytest

from forge_dev_tools.pages import site_build

ROOT = Path(__file__).resolve().parents[3]


def test_stage_distinct_hugo_roots(tmp_path: Path) -> None:
    current = site_build._stage(ROOT / "site", tmp_path / "current", "current")
    history = site_build._stage(ROOT / "site", tmp_path / "history", "history")
    current_config = tomllib.loads((current / "hugo.toml").read_text())
    history_config = tomllib.loads((history / "hugo.toml").read_text())
    assert "JSON" in current_config["outputs"]["home"]
    assert "JSON" not in history_config["outputs"]["home"]
    assert current_config["cascade"]["params"]["breadcrumbs"] is True
    assert "cascade" not in history_config
    assert (current / "layouts/_partials/breadcrumb.html").is_file()
    assert not (history / "layouts/_partials/breadcrumb.html").exists()
    assert history_config["params"]["search"]["enable"] is False
    assert current_config["module"] == history_config["module"]
    for path in (
        "assets/css/custom.css",
        "layouts/shortcodes/forge-route.html",
        "go.mod",
    ):
        assert (current / path).read_bytes() == (history / path).read_bytes()


def test_exclude_candidate_pages_only(tmp_path: Path) -> None:
    text = '---\ntitle: "Example"\n---\n\nBody.\n'
    paths = [
        tmp_path / "pr/steps/step0096/index.md",
        tmp_path / "candidate-specification-preview/api/box/index.md",
        tmp_path / "dev/api/box/index.md",
    ]
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    site_build._exclude_candidates(tmp_path)
    site_build._exclude_candidates(tmp_path)
    for path in paths[:2]:
        assert path.read_text() == text.replace(
            "---\n", "---\nexcludeSearch: true\n", 1
        )
    assert paths[2].read_text() == text


def test_legacy_redirects_preserve_deep_route_and_fragment(tmp_path: Path) -> None:
    for lane in ("", "dev/"):
        root = tmp_path / lane
        history = root / "history"
        deep = history / "step0095/specifications/features/configuration/index.html"
        deep.parent.mkdir(parents=True)
        deep.write_text('<h2 id="configuration">Configuration</h2>')
        (history / "index.html").write_text("History")
        site_build._legacy_redirects(tmp_path, f"{lane}history")
        redirect = (
            root / "steps/step0095/specifications/features/configuration/index.html"
        )
        assert redirect.is_file()
        text = redirect.read_text()
        assert (
            'href="../../../../../history/step0095/specifications/features/configuration/"'
            in text
        )
        assert "location.search + location.hash" in text
        assert "Moved to history" in text
        assert (root / "steps/index.html").is_file()
        assert deep.read_text() == '<h2 id="configuration">Configuration</h2>'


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
    site_build.audit(tmp_path, base)
    for route in (
        "history/",
        "dev/history/",
        "dev/steps/",
        "pr/",
        "candidate-specification-preview/",
    ):
        index.write_text(json.dumps({f"{base}{route}": {}}))
        with pytest.raises(ValueError, match="Non-current search route"):
            site_build.audit(tmp_path, base)
    index.write_text(json.dumps({base: {}}))
    (tmp_path / "history/en.search-data.min.hash.json").write_text("{}")
    with pytest.raises(ValueError, match="History unexpectedly contains"):
        site_build.audit(tmp_path, base)


@pytest.mark.parametrize("lane", ["main", "dev", "test"])
def test_lane_configuration_has_independent_assets_and_navigation(tmp_path, lane):
    project = site_build._stage(ROOT / "site", tmp_path / lane, "current")
    content = tmp_path / "content"
    if lane != "test":
        for relative in ("api/_index.md", "cheatsheet/index.md"):
            page = content / relative
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text("reference")
    base = site_build._lane_configuration(project, lane, content)
    config = tomllib.loads((project / "hugo.toml").read_text())
    root = config["baseURL"].rstrip("/") + "/"
    assert base == (root if lane == "main" else root + lane + "/")
    menu = {row["name"]: row for row in config["menu"]["main"]}
    assert menu["Stable"]["url"] == root
    assert menu["Development"]["url"] == root + "dev/"
    assert menu["Test"]["url"] == root + "test/"
    assert "PR preview" not in menu
    if lane != "test":
        assert menu["API Reference"]["pageRef"] == "/api/"
        assert menu["Cheatsheet"]["pageRef"] == "/cheatsheet/"
        assert menu["API Reference"]["weight"] < menu["Cheatsheet"]["weight"]
        assert menu["Cheatsheet"]["weight"] < menu["Stable"]["weight"]
    else:
        assert "API Reference" not in menu
        assert "Cheatsheet" not in menu
    if lane == "test":
        assert config["outputs"]["home"] == ["HTML"]
        assert config["params"]["search"]["enable"] is False
        assert "Search" not in menu


def test_missing_reference_is_not_advertised(tmp_path):
    project = site_build._stage(ROOT / "site", tmp_path / "current", "current")
    site_build._lane_configuration(project, "dev", tmp_path / "empty")
    config = tomllib.loads((project / "hugo.toml").read_text())
    names = {row["name"] for row in config["menu"]["main"]}
    assert "API Reference" not in names
    assert "Cheatsheet" not in names


def test_independent_search_only_reads_current_lane(tmp_path):
    (tmp_path / "index.html").write_text("lane")
    index = tmp_path / "en.search-data.json"
    index.write_text(json.dumps({"/forge/dev/": {}}))
    site_build._audit_independent_lane(tmp_path, "/forge/dev/", "dev")
    index.write_text(json.dumps({"/forge/": {}}))
    with pytest.raises(ValueError, match="outside lane"):
        site_build._audit_independent_lane(tmp_path, "/forge/dev/", "dev")
    with pytest.raises(ValueError, match="unexpectedly contains"):
        site_build._audit_independent_lane(tmp_path, "/forge/test/", "test")
    index.unlink()
    site_build._audit_independent_lane(tmp_path, "/forge/test/", "test")
