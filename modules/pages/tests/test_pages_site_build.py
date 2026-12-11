"""Verify current Hugo staging and search isolation."""

import tomllib
from pathlib import Path

import pytest

from forge_dev_tools.pages import site_build

ROOT = Path(__file__).resolve().parents[3]


def test_stage_current_hugo_root(tmp_path: Path) -> None:
    current = site_build._stage(ROOT / "site", tmp_path / "current", "current")
    config = tomllib.loads((current / "hugo.toml").read_text())
    assert "JSON" in config["outputs"]["home"]
    assert config["cascade"]["params"]["breadcrumbs"] is True
    assert (current / "layouts/_partials/breadcrumb.html").is_file()
    assert not (ROOT / "site/history").exists()
    for path in (
        "assets/css/custom.css",
        "layouts/shortcodes/forge-route.html",
        "go.mod",
    ):
        assert (current / path).is_file()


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
