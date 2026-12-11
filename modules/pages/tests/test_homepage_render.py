"""Render the native homepage and preserve source/evidence distinctions."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from forge_dev_tools.pages.content.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource

ROOT = Path(__file__).resolve().parents[3]
SOURCE = "a" * 40
BUILD = "b" * 40
QUALIFIED = "c" * 40


@pytest.mark.parametrize("lane", ["main", "dev", "test"])
@pytest.mark.parametrize("available", [False, True])
def test_homepage_information(tmp_path, monkeypatch, lane, available):
    reader = GitSource(tmp_path)
    owner = {
        "status": "published",
        "pr": 42,
        "head_sha": SOURCE,
        "merge_sha": QUALIFIED,
        "base": "dev",
        "base_sha": QUALIFIED,
        "conclusion": "failure",
        "run_id": 123,
    }
    manifest = {"result": "passed", "source_sha": QUALIFIED}
    monkeypatch.setattr(
        reader,
        "revision",
        lambda ref: (BUILD if available else None) if "/build/" in ref else SOURCE,
    )
    evidence_files = ["step0001/manifest.json"]
    if lane == "test":
        evidence_files.append("owner.json")
    monkeypatch.setattr(
        reader, "files", lambda ref: evidence_files if ref == BUILD else []
    )
    monkeypatch.setattr(
        reader,
        "read",
        lambda ref, path: json.dumps(owner if lane == "test" else manifest),
    )
    monkeypatch.setattr(reader, "candidate_revision", lambda *args: QUALIFIED)
    generator = SiteGenerator(reader, "owner/repo")
    monkeypatch.setattr(
        generator._modeling, "read", lambda *args, **kwargs: {} if available else None
    )
    monkeypatch.setattr(
        "forge_dev_tools.pages.content.generator.write_modeling_pages",
        lambda *args, **kwargs: False,
    )
    monkeypatch.setattr(generator, "_authoring_page", lambda *args: False)

    def candidate_step(step, head, build, files, evidence, folder, *, candidate):
        assert candidate
        for relative in (
            "_index.md",
            "api/_index.md",
            "cheatsheet/index.md",
            "specifications/_index.md",
        ):
            target = folder / "steps" / step / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("---\ntitle: Reference\n---\n\nPublished content.\n")
        return "passed | 0 | 0 | 0"

    if lane == "test":
        monkeypatch.setattr(generator, "_step", candidate_step)
    root = tmp_path / "content"
    generator.generate_lane(
        lane, root, tmp_path / "history", independent=True, include_history=False
    )
    folder = root if lane == "main" else root / lane
    page = (folder / "_index.md").read_text()
    assert page.count("{{< forge-home-info >}}") == 1
    assert page.count("{{< /forge-home-info >}}") == 1
    if available:
        assert page.index("{{< /forge-routes >}}") < page.index(
            "{{< forge-home-info >}}"
        )
        if lane == "test":
            assert '"steps/step0001/api/"' in page
            assert '"steps/step0001/cheatsheet/"' in page
            assert '"steps/step0001/specifications/"' in page
            assert "verification-matrix/" not in page
            assert "examples/" not in page
    assert ("No PR output has been published." in page) == (
        lane == "test" and not available
    )
    assert ("No qualified build is published" in page) == (
        lane != "test" and not available
    )
    if available:
        assert BUILD in page and QUALIFIED in page
        if lane == "test":
            assert "Qualification: **failure**" in page
            assert "Stale: the target branch has changed." in page
            assert "not a qualified main/dev release" in page
        else:
            assert "Latest published qualification:" in page
            assert f"/blob/{BUILD}/step0001/manifest.json" in page
            assert "history/step0001/" not in page
    else:
        assert BUILD not in page and QUALIFIED not in page

    if shutil.which("hugo") is None:
        return
    if available and lane != "test":
        for relative in ("api/_index.md", "cheatsheet/index.md", "examples/_index.md"):
            target = folder / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("---\ntitle: Reference\n---\n\nPublished content.\n")
    project = tmp_path / "hugo"
    project.mkdir()
    (project / "hugo.toml").write_text('baseURL = "https://example.invalid/"\n')
    layouts = project / "layouts"
    layouts.mkdir()
    (layouts / "baseof.html").write_text(
        '<html><body>{{ block "main" . }}{{ end }}</body></html>'
    )
    (layouts / "page.html").write_text('{{ define "main" }}{{ .Content }}{{ end }}')
    (layouts / "section.html").write_text('{{ define "main" }}{{ .Content }}{{ end }}')
    for relative in ("home.html", "shortcodes/forge-home-info.html"):
        target = layouts / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "site/current/layouts" / relative, target)
    for name in ("forge-route.html", "forge-routes.html"):
        shutil.copyfile(
            ROOT / "site/shared/layouts/shortcodes" / name,
            layouts / "shortcodes" / name,
        )
    data = project / "data/forge"
    data.mkdir(parents=True)
    (data / "publication.json").write_text(json.dumps({"lane": lane}))
    subprocess.run(
        ["hugo", "--source", str(project), "--contentDir", str(folder)], check=True
    )
    html = (project / "public/index.html").read_text()
    assert html.count("<h1 ") == 1
    assert f'data-forge-home="{lane}"' in html
    assert html.count("data-forge-home-info") == 1
    assert html.count("data-forge-development-warning") == 1
    assert html.index("data-forge-development-warning") < html.index("forge-home-hero")
    assert "CBPF is under active development and testing." in html
    assert "production-readiness claim." in html
    if available:
        assert html.index('class="forge-route-grid"') < html.index(
            "data-forge-home-info"
        )
    assert ("not a stable release" in html) == (lane == "test")
    assert ('class="forge-home-actions"' in html) == available
    prefix = "steps/step0001/" if lane == "test" else ""
    for route in ("api", "cheatsheet", "examples"):
        expected = available and (lane != "test" or route != "examples")
        assert (f'href="/{prefix}{route}/"' in html) == expected
        if lane == "test":
            assert f'href="/{route}/"' not in html
    if available:
        assert BUILD in html and QUALIFIED in html
    elif lane == "test":
        assert "No PR output has been published." in html
    else:
        assert "No qualified build is published" in html
