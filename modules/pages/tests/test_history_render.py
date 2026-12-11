"""Prove history append renders only the new step and the compact overview."""

import html
import re
import shutil
from pathlib import Path

import pytest

from forge_dev_tools.pages import history_render
from forge_dev_tools.pages.content.api_pages import write_modeling_pages


def _record(step: str) -> dict[str, str]:
    return {
        "step": step,
        "snapshot": "a" * 40,
        "source": "b" * 40,
        "evidence": "c" * 40,
        "row": "Scope | passed | 1 | 0 | 0",
    }


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_render_new_history_step_only(tmp_path, monkeypatch, lane):
    projection = tmp_path / "projection"
    step = projection / "content/step0114/_index.md"
    step.parent.mkdir(parents=True)
    step.write_text("New step")
    old = {"step0113": _record("step0113")}
    calls = []

    def stage(site, project, kind):
        assert kind == "history"
        project.mkdir(parents=True)
        (project / "hugo.toml").write_text('baseURL = "https://example.org/forge/"')
        return project

    def hugo(project, content, output, base):
        calls.append(base)
        assert not (content / "step0113").exists()
        overview = (content / "_index.md").read_text()
        assert overview.index("step0114/") < overview.index("step0113/")
        assert "step0091 |" in overview
        for relative in ("index.html", "step0114/index.html"):
            page = output / relative
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text("Rendered page")

    monkeypatch.setattr(history_render, "_stage", stage)
    monkeypatch.setattr(history_render, "_hugo", hugo)
    site = tmp_path / "site"
    config = site / "current/hugo.toml"
    config.parent.mkdir(parents=True)
    config.write_text('baseURL = "https://example.org/forge/"')
    build = tmp_path / "build"
    new = _record("step0114")
    updated = history_render.render_append(site, projection, build, lane, old, new)
    assert updated == {**old, "step0114": new}
    assert set(old) == {"step0113"}
    prefix = "dev/" if lane == "dev" else ""
    assert calls == [f"https://example.org/forge/{prefix}history/"]
    assert (build / "public/steps/step0114/index.html").is_file()
    assert not (build / "public/history/step0113").exists()
    retry = tmp_path / "retry"
    assert (
        history_render.render_append(site, projection, retry, lane, updated, new)
        is updated
    )
    assert not retry.exists()


@pytest.mark.skipif(
    shutil.which("hugo") is None or shutil.which("go") is None,
    reason="Actual history rendering requires Hugo and Go",
)
@pytest.mark.parametrize("lane", ["main", "dev"])
def test_real_hugo_history_append_has_only_new_step(tmp_path, lane):
    site = Path(__file__).resolve().parents[3] / "site"
    projection = tmp_path / "projection"
    page = projection / "content/step0114/_index.md"
    page.parent.mkdir(parents=True)
    page.write_text('---\ntitle: "step0114"\n---\n\nAccepted new step.\n')
    old = {"step0113": _record("step0113")}
    new = _record("step0114")
    build = tmp_path / "render"
    history_render.render_append(site, projection, build, lane, old, new)
    output = build / "public"
    overview = (output / "history/index.html").read_text()
    assert 'href="step0113/"' in overview
    assert 'href="step0114/"' in overview
    assert not (output / "history/step0113").exists()
    assert "Accepted new step." in (output / "history/step0114/index.html").read_text()
    redirect = (output / "steps/step0114/index.html").read_text()
    assert "../../history/step0114/" in redirect
    assert not list(output.rglob("*search-data*.json"))


@pytest.mark.skipif(
    shutil.which("hugo") is None or shutil.which("go") is None,
    reason="Actual history rendering requires Hugo and Go",
)
def test_real_stable_fill_renders_gaps_not_existing_steps(tmp_path):
    site = Path(__file__).resolve().parents[3] / "site"
    projection = tmp_path / "projection"
    additions = [_record("step0126"), _record("step0136")]
    for record in additions:
        page = projection / "content" / record["step"] / "_index.md"
        page.parent.mkdir(parents=True)
        page.write_text('---\ntitle: "Missing step"\n---\n\nHistorical evidence.\n')
    old = {"step0137": _record("step0137")}
    build = tmp_path / "render"
    updated = history_render.render_stable_fill(site, projection, build, old, additions)
    assert set(updated) == {"step0126", "step0136", "step0137"}
    overview = (build / "public/history/index.html").read_text()
    for step in updated:
        assert f'href="{step}/"' in overview
    assert not (build / "public/history/step0137").exists()
    for record in additions:
        assert (build / "public/history" / record["step"] / "index.html").is_file()
        assert (build / "public/steps" / record["step"] / "index.html").is_file()


@pytest.mark.skipif(
    shutil.which("hugo") is None or shutil.which("go") is None,
    reason="Actual history rendering requires Hugo and Go",
)
def test_real_hugo_compact_history_api_preserves_fragments(tmp_path):
    site = Path(__file__).resolve().parents[3] / "site"
    step = "step0114"
    data = {
        "step": step,
        "source_sha": "b" * 40,
        "qualification": "passed",
        "operations": [
            {
                "id": "primitives.box",
                "name": "Box",
                "categories": [{"id": "primitives", "title": "Primitives"}],
                "description": "Create a box.",
                "syntax": "Box(length=10)",
                "parameters": [
                    {"name": "length", "type": "float", "description": "Length."}
                ],
                "returns": "Shape",
                "return_description": "Box body.",
                "examples": [{"name": "Box", "code": "Box(length=10)"}],
                "support": {"Frontend": "available"},
                "evidence": {},
            }
        ],
        "geometry_types": [
            {
                "name": "Axis",
                "value_type": "enum",
                "description": "Cartesian direction.",
                "members": [],
                "values": [{"name": "X", "value": "X"}],
                "usage": [],
            }
        ],
    }
    outputs = []
    for compact in (False, True):
        scratch = tmp_path / str(compact)
        projection = scratch / "projection"
        folder = projection / "content" / step
        folder.mkdir(parents=True)
        (folder / "_index.md").write_text(
            '---\ntitle: "step0114"\n---\n\nAccepted step.\n'
        )
        write_modeling_pages(folder, data, compact_history_index=compact)
        build = scratch / "render"
        history_render.render_append(site, projection, build, "dev", {}, _record(step))
        outputs.append(build / "public/history" / step)

    full, compact = outputs
    assert {p.relative_to(full) for p in full.rglob("index.html")} == {
        p.relative_to(compact) for p in compact.rglob("index.html")
    }
    full_root = full / "api/index.html"
    compact_root = compact / "api/index.html"
    html = compact_root.read_text()
    for fragment, target in (
        ("primitives-box", "primitives/"),
        ("geometry-axis", "geometry/axis/"),
    ):
        assert f'id="{fragment}"' in full_root.read_text()
        assert f'id="{fragment}"' in html
        assert f'href="{target}#{fragment}"' in html
        detail = compact / "api" / target / "index.html"
        assert f'id="{fragment}"' in detail.read_text()
    for fragment in ("modeling-api", "primitives", "geometry"):
        assert f'id="{fragment}"' in html
    assert "b" * 40 in html and "passed" in html
    assert "Box(length=10)" not in html
    assert compact_root.stat().st_size < full_root.stat().st_size
    cheatsheet = (compact / "cheatsheet/index.html").read_text()
    assert 'href="../api/primitives/#primitives-box"' in cheatsheet
    assert 'href="../api/geometry/axis/#geometry-axis"' in cheatsheet
    assert 'id="examples"' in cheatsheet
    geometry = (compact / "api/geometry/index.html").read_text()
    assert 'id="geometry-axis"' in geometry
    assert 'href="axis/#geometry-axis"' in geometry
    assert (
        'id="geometry-axis"' in (compact / "api/geometry/axis/index.html").read_text()
    )


@pytest.mark.skipif(
    shutil.which("hugo") is None or shutil.which("go") is None,
    reason="Actual history rendering requires Hugo and Go",
)
def test_history_plain_code_preserves_source_and_attributed_fences(tmp_path):
    site = Path(__file__).resolve().parents[3] / "site"
    projection = tmp_path / "projection"
    page = projection / "content/step0114/_index.md"
    page.parent.mkdir(parents=True)
    source = 'value = "<tag> & text"'
    page.write_text(
        '---\ntitle: "Code"\n---\n\n'
        f"```python\n{source}\n```\n\n"
        '```python {filename="example.py"}\nvalue = 1\n```\n'
    )
    build = tmp_path / "render"
    history_render.render_append(
        site, projection, build, "dev", {}, _record("step0114")
    )
    output = (build / "public/history/step0114/index.html").read_text()
    ordinary = re.search(
        r'<pre><code class="language-python">(.*?)</code></pre>', output, re.S
    )
    assert ordinary is not None
    assert html.unescape(ordinary[1]).strip() == source
    assert "<tag>" not in ordinary[1] and "<span" not in ordinary[1]
    assert "example.py" in output and 'class="chroma"' in output
    assert output.count('aria-label="Copy code"') == 2


@pytest.mark.skipif(
    shutil.which("hugo") is None or shutil.which("go") is None,
    reason="Actual history rendering requires Hugo and Go",
)
def test_history_compact_toc_preserves_heading_links(tmp_path):
    site = Path(__file__).resolve().parents[3] / "site"
    original = tmp_path / "original-site"
    shutil.copytree(site, original)
    (original / "history/layouts/_partials/toc.html").unlink()

    step = "step0114"
    projection = tmp_path / "projection"
    page = projection / "content" / step / "_index.md"
    page.parent.mkdir(parents=True)
    headings = "\n\n".join(
        f"## Section {number}\n\n### Detail {number}\n\nHistorical content."
        for number in range(24)
    )
    page.write_text(f'---\ntitle: "History"\n---\n\n{headings}\n')
    rendered = []
    for name, template in (("original", original), ("compact", site)):
        build = tmp_path / name
        history_render.render_append(
            template, projection, build, "dev", {}, _record(step)
        )
        output = (build / "public/history" / step / "index.html").read_text()
        toc = re.search(r'<nav class="hextra-toc[^"]*".*?</nav>', output, re.S)
        assert toc is not None
        links = re.findall(r'href="#([^"]+)"', toc[0])
        assert len(links) == 48
        assert all(f'id="{fragment}"' in output for fragment in links)
        assert 'id="backToTop"' in toc[0]
        rendered.append((links, len(toc[0].encode("utf-8"))))

    assert rendered[0][0] == rendered[1][0]
    assert rendered[1][1] < rendered[0][1]


def test_history_copy_button_and_sidebar_keep_reader_controls(tmp_path):
    if shutil.which("hugo") is None or shutil.which("go") is None:
        pytest.skip("Actual history rendering requires Hugo and Go")
    site = Path(__file__).resolve().parents[3] / "site"
    original = tmp_path / "original-site"
    shutil.copytree(site, original)
    (original / "history/layouts/_partials/sidebar.html").unlink()
    (original / "history/layouts/_markup/render-codeblock.html").unlink()
    step = "step0114"
    projection = tmp_path / "projection"
    root = projection / "content" / step
    root.mkdir(parents=True)
    (root / "_index.md").write_text('---\ntitle: "History"\n---\n\nOverview.\n')
    section = root / "api"
    section.mkdir()
    (section / "_index.md").write_text('---\ntitle: "API"\n---\n\nAPI.\n')
    page = section / "box.md"
    page.write_text(
        '---\ntitle: "Box"\n---\n\n## Example\n\n'
        '```python\nvalue = "<tag> & text"\n\nprint(value)\n```\n'
    )
    rendered = []
    for name, template in (("original", original), ("compact", site)):
        build = tmp_path / name
        history_render.render_append(
            template, projection, build, "dev", {}, _record(step)
        )
        output = (build / "public/history" / step / "api/box/index.html").read_text()
        sidebar = re.search(
            r'<aside class="hextra-sidebar-container[^"]*".*?</aside>', output, re.S
        )
        assert sidebar is not None
        copy = re.search(
            r'<div class="hextra-code-copy-btn-container[^"]*".*?</button>\s*</div>',
            output,
            re.S,
        )
        assert copy is not None
        assert 'aria-label="Copy code"' in copy[0]
        assert "hextra-copy-icon" in copy[0] and "hextra-success-icon" in copy[0]
        assert "hextra-sidebar-active-item" in sidebar[0]
        assert 'id="example"' in output
        rendered.append(
            (
                re.findall(r'href="([^"]+)"', sidebar[0]),
                re.findall(r'aria-expanded="([^"]+)"', sidebar[0]),
                len(sidebar[0].encode("utf-8")),
                len(copy[0].encode("utf-8")),
            )
        )
        if name == "compact":
            assert "forge-history-copy" in copy[0]
            assert 'class="language-python"' in output
            assert "history.min." in output
            assert list((build / "public/history/css").glob("history.min.*.css"))

    # Keep the original site navigation and toggles exactly. The mobile
    # page-heading list is now independent of the menu tree.
    assert [link for link in rendered[0][0] if not link.startswith("#")] == [
        link for link in rendered[1][0] if not link.startswith("#")
    ]
    assert [link for link in rendered[1][0] if link.startswith("#")] == ["#example"]
    assert rendered[0][1] == rendered[1][1]
    assert rendered[1][2] < rendered[0][2]
    assert rendered[1][3] < rendered[0][3]
