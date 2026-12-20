"""Verify independent Hugo staging, search isolation and legacy URLs."""

import shutil
import subprocess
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
        "layouts/_partials/custom/head-end.html",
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
        assert '<meta name="googlebot" content="noindex, follow">' in text
        assert (root / "steps/index.html").is_file()
        assert deep.read_text() == '<h2 id="configuration">Configuration</h2>'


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


@pytest.mark.skipif(shutil.which("hugo") is None, reason="Hugo not installed")
@pytest.mark.parametrize(
    "route,excluded",
    [
        ("", False),
        ("history/", False),
        ("dev/", True),
        ("dev/history/", True),
        ("test/", True),
        ("pr/", True),
    ],
)
@pytest.mark.parametrize("repository", ["lib.py.cad.cbpf", "cbpf"])
def test_rendered_googlebot_policy(tmp_path, route, excluded, repository):
    project = tmp_path / "hugo"
    partial = project / "layouts/_partials/custom/head-end.html"
    partial.parent.mkdir(parents=True)
    shutil.copyfile(
        ROOT / "site/shared/layouts/_partials/custom/head-end.html", partial
    )
    template = (
        '<html><head>{{ partial "custom/head-end.html" . }}</head>'
        "<body>Page</body></html>"
    )
    for name in ("home.html", "page.html"):
        (project / "layouts" / name).write_text(template)
    (project / "content").mkdir()
    (project / "content/reference.md").write_text(
        "---\ntitle: Reference\n---\nReference"
    )
    base = f"https://brainboxemb.github.io/{repository}/" + route
    (project / "hugo.toml").write_text(f'baseURL = "{base}"\n')
    subprocess.run(["hugo", "--source", str(project)], check=True, capture_output=True)
    directive = '<meta name="googlebot" content="noindex, follow">'
    for name in ("index.html", "reference/index.html"):
        page = (project / "public" / name).read_text()
        assert page.count(directive) == int(excluded)
