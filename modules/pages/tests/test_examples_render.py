"""Exercise the actual Hugo example join, including multi-VER evidence."""

import json
import shutil
import subprocess
from pathlib import Path
from xml.etree import ElementTree

import pytest

from forge_dev_tools.pages.reader_audit import audit_examples

ROOT = Path(__file__).resolve().parents[3]
SHA = "a" * 40
ARTIFACT = "https://example.invalid/build/box.sc"


@pytest.mark.skipif(shutil.which("hugo") is None, reason="Hugo not installed")
def test_examples_exact_multi_verification_and_workspace(tmp_path: Path) -> None:
    """One canonical card, all exact VER records, no unrelated/stale evidence."""
    (tmp_path / "hugo.toml").write_text('baseURL = "https://example.invalid/"\n')
    layouts = tmp_path / "layouts"
    layouts.mkdir()
    for name in ("page.html", "section.html"):
        (layouts / name).write_text("{{ .Content }}")
    (layouts / "_default").mkdir()
    for name in ("single.html", "list.html"):
        (layouts / "_default" / name).write_text("{{ .Content }}")
    for relative in (
        "shortcodes/forge-examples-index.html",
        "shortcodes/forge-example-detail.html",
        "partials/forge/example-catalog.html",
        "partials/forge/example-primary.html",
        "partials/forge/example-expression.html",
        "partials/forge/example-related.html",
        "partials/forge/developer-case.html",
    ):
        target = layouts / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "site/current/layouts" / relative, target)
    categories = tmp_path / "data/forge/example_categories.yml"
    categories.parent.mkdir(parents=True)
    shutil.copyfile(ROOT / "site/current/data/forge/example_categories.yml", categories)
    asset = tmp_path / "assets/js/forge-workspace.js"
    asset.parent.mkdir(parents=True)
    shutil.copyfile(ROOT / "site/shared/assets/js/forge-workspace.js", asset)
    for lane in ("dev", "candidate"):
        data = _payload()
        if lane == "candidate":
            data["source_sha"] = "b" * 40
        target = tmp_path / f"data/forge/modeling/{lane}.json"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data))
        for route in ("examples", "workspace"):
            folder = tmp_path / f"content/{lane}/{route}"
            folder.mkdir(parents=True)
            workspace = str(route == "workspace").lower()
            params = (
                f"exampleLane: {lane}\nexamplePrefix: {lane}/\n"
                f"exampleWorkspace: {workspace}\n"
            )
            (folder / "_index.md").write_text(
                f"---\ntitle: Index\n{params}---\n\n{{{{< forge-examples-index >}}}}\n"
            )
            for slug in ("demo-box", "unlinked", "alpha-model", "zeta-model"):
                (folder / f"{slug}.md").write_text(
                    f"---\ntitle: Example\n{params}exampleID: {slug}\n---\n\n"
                    "{{< forge-example-detail >}}\n"
                )
    subprocess.run(["hugo", "--source", str(tmp_path)], check=True)
    public = tmp_path / "public"
    audit_examples(public / "dev", _payload())
    index = (public / "dev/examples/index.html").read_text()
    assert index.count('data-example-id="demo-box"') == 1
    assert "SamplePlate.png" in index
    assert index.count('data-example-id="unlinked"') == 1
    assert (
        index.index('id="category-basic-geometry"')
        < index.index('data-example-id="unlinked"')
        < index.index('id="category-anchors-local-frames"')
    )
    assert index.index('id="category-anchors-local-frames"') < index.index(
        'data-example-id="demo-box"'
    )
    expected = [
        "basic-geometry",
        "alpha-category",
        "zeta-category",
        "anchors-local-frames",
    ]
    for route in ("examples", "workspace"):
        html = (public / f"dev/{route}/index.html").read_text()
        assert [
            html.index(f'id="category-{category}"') for category in expected
        ] == sorted(html.index(f'id="category-{category}"') for category in expected)
        assert [
            html.index(f'href="#category-{category}"') for category in expected
        ] == sorted(html.index(f'href="#category-{category}"') for category in expected)
    normal = (public / "dev/examples/demo-box/index.html").read_text()
    workspace = (public / "dev/workspace/demo-box/index.html").read_text()
    assert workspace.index('<optgroup label="Alpha category">') < workspace.index(
        '<optgroup label="Zeta category">'
    )
    for html in (normal, workspace):
        for identifier in ("VER-FIRST", "VER-SECOND"):
            assert html.count(f'data-example-verification="{identifier}"') == 1
        assert "SPEC-FIRST" in html and "SPEC-SECOND" in html
        assert "REQ-001" in html and "REQ-002" in html
        for identifier in (
            "SPEC-FIRST",
            "SPEC-SECOND",
            "BKS-SECOND",
            "REQ-001",
            "REQ-002",
        ):
            assert html.count(f'data-workspace-record="{identifier}"') == 1
        assert "Exact authored requirement criterion" in html
        assert html.count("Exact authored model description") == 1
        assert "Unrelated API usage description" not in html
        assert "Requirement definition unavailable" in html
        assert "Unrelated requirement title" not in html
        assert "Published geometry report result" in html
        assert "Volume (mm³)" in html
        assert "<td>ObservedBox</td>" in html
        assert "<td>96000</td>" in html
        assert "Min: [-30,-20,0]" in html
        assert "Max: [30,20,40]" in html
        assert "Published technical drawing of Demo Box" in html
        assert "SamplePlate.pdf" in html
        for variant in ("Alpha", "Bravo", "Charlie"):
            assert f"{variant} — SolidCraft capture" in html
        assert "Declared parameters from the expected model IR" in html
        assert "width_mm" in html and "floor((width_mm / 2 mm))" in html
        assert "Active configuration:" in html and "Medium" in html
        assert "test_matching" in html
        assert "test_unrelated" not in html
        assert "VER-UNRELATED" not in html
    assert 'class="forge-workspace-pane"' not in normal
    assert workspace.count('class="forge-workspace-pane"') == 2
    assert "data-forge-divider" in workspace
    assert "data-forge-record-picker" in workspace
    assert "data-forge-primary-picker" in workspace
    assert "data-forge-model-content" in workspace
    assert "data-forge-primary-record" in workspace
    assert 'id="example-api-primitives3d-box"' in workspace
    for html in (normal, workspace):
        assert "/dev/api/plastic/#features-boss" in html
    assert 'data-workspace-record="VER-SECOND"' in workspace
    assert "data-forge-record-picker" not in normal
    assert "data-forge-primary-picker" not in normal
    assert "Open normal example page" in workspace
    unlinked = (public / "dev/examples/unlinked/index.html").read_text()
    assert "No body measurements are available in this report" in unlinked
    assert 'class="forge-geometry-evidence"' not in unlinked
    for route in ("dev/examples/unlinked", "candidate/workspace/demo-box"):
        html = (public / route / "index.html").read_text()
        assert "No explicit example-to-verification evidence link" in html
        assert "data-example-verification" not in html

    # Compare independent builds of the same input, including the category picker.
    repeated = tmp_path / "repeated"
    subprocess.run(
        ["hugo", "--source", str(tmp_path), "--destination", str(repeated)],
        check=True,
    )
    for lane in ("dev", "candidate"):
        for route in ("examples", "workspace"):
            folder = public / lane / route
            for path in folder.rglob("*.html"):
                assert (
                    path.read_bytes()
                    == (repeated / path.relative_to(public)).read_bytes()
                )

    # Operation insertion order must not decide ties between category IDs.
    for lane in ("dev", "candidate"):
        target = tmp_path / f"data/forge/modeling/{lane}.json"
        data = json.loads(target.read_text())
        data["operations"][-2:] = reversed(data["operations"][-2:])
        target.write_text(json.dumps(data))
    reordered = tmp_path / "reordered"
    subprocess.run(
        ["hugo", "--source", str(tmp_path), "--destination", str(reordered)],
        check=True,
    )
    for lane in ("dev", "candidate"):
        for route in ("examples", "workspace"):
            index_path = Path(lane) / route / "index.html"
            assert (public / index_path).read_bytes() == (
                reordered / index_path
            ).read_bytes()
        for path in (public / lane / "workspace").glob("*/index.html"):
            before = path.read_text()
            after = (reordered / path.relative_to(public)).read_text()
            picker_start = '<select id="forge-example-select"'
            assert (
                before.split(picker_start)[1].split("</select>")[0]
                == (after.split(picker_start)[1].split("</select>")[0])
            )


def _payload() -> dict:
    category = {"id": "primitives3d", "title": "Primitives 3D", "order": 10}
    example = {
        "file": "examples/demo_box/model.py",
        "name": "Demo Box",
        "code": "Box(1, 2, 3)",
        "artifacts": {"Native model": ARTIFACT},
        "variant_previews": [
            "https://example.invalid/build/preview-alpha.png",
            "https://example.invalid/build/preview-bravo.png",
            "https://example.invalid/build/preview-charlie.png",
        ],
        "drawing_exports": [
            {
                "name": "SamplePlate",
                "png": "https://example.invalid/build/SamplePlate.png",
                "pdf": "https://example.invalid/build/SamplePlate.pdf",
            }
        ],
        "expected": {
            "parameters": [
                {
                    "name": "width_mm",
                    "unit": "mm",
                    "expression": {"type": "literal", "value": 10},
                },
                {
                    "name": "count",
                    "unit": "",
                    "expression": {
                        "type": "function",
                        "name": "floor",
                        "arguments": [
                            {
                                "type": "binary",
                                "operator": "/",
                                "left": {"type": "parameter", "name": "width_mm"},
                                "right": {
                                    "type": "dimensioned_literal",
                                    "value": 2,
                                    "unit": "mm",
                                },
                            }
                        ],
                    },
                },
            ],
            "configuration": {
                "active": "Medium",
                "columns": ["parameter:width_mm", "feature:0/0:pin"],
                "rows": {"Small": [5, False], "Medium": [10, True]},
            },
        },
        "geometry_verification": {
            "result": "passed",
            "observed": {
                "bodies": [
                    {
                        "name": "ObservedBox",
                        "closed": True,
                        "volume_mm3": 96000,
                        "minimum": [-30, -20, 0],
                        "maximum": [30, 20, 40],
                    }
                ],
                "history": {"marker": 2},
            },
        },
    }
    operations = [
        {
            "id": "primitives3d.box",
            "name": "Box",
            "summary": "Box geometry",
            "usage": [
                {
                    "code": "Box(1, 2, 3)",
                    "description": "Exact authored model description",
                },
                {
                    "code": "Box(100, 100, 100)",
                    "description": "Unrelated API usage description",
                },
            ],
            "categories": [category],
            "examples": [
                example,
                {
                    "file": "examples/unlinked/model.py",
                    "name": "Unlinked",
                    "code": "Box(2, 3, 4)",
                    "geometry_verification": {
                        "result": "passed",
                        "observed": {"history": {"marker": 1}},
                    },
                },
            ],
        },
        {
            "id": "features.boss",
            "name": "Boss",
            "summary": "Other operation",
            "usage": [
                {
                    "code": "Box(1, 2, 3)",
                    "description": "Exact authored model description",
                },
            ],
            "categories": [{"id": "features", "title": "Features", "order": 16}],
            "examples": [{**example, "catalog_category": "anchors-local-frames"}],
        },
    ]
    for name in ("zeta", "alpha"):
        operations.append(
            {
                "id": f"arbitrary.{name}",
                "name": name.title(),
                "summary": "Example for a tied category",
                "categories": [
                    {
                        "id": f"{name}-category",
                        "title": f"{name.title()} category",
                        "order": 20,
                    }
                ],
                "examples": [
                    {
                        "file": f"examples/{name}_model/model.py",
                        "name": f"{name.title()} model",
                        "code": "Box(1, 1, 1)",
                    }
                ],
            }
        )
    return {
        "step": "step0111",
        "source_sha": SHA,
        "qualification": "passed",
        "requirements": {
            "REQ-001": {
                "title": "Public CAD API",
                "first_proof": "S1",
                "criterion": "Exact authored requirement criterion",
            },
            "REQ-999": {"title": "Unrelated requirement title"},
        },
        "operations": operations,
        "api_reader_categories": {"features.boss": "plastic"},
        "specifications": {
            "families": [
                {
                    "key": "primitives3d/box",
                    "specifications": [
                        {
                            "id": "SPEC-FIRST",
                            "statement": "First",
                            "refines": ["REQ-001"],
                        },
                        {
                            "id": "SPEC-SECOND",
                            "statement": "Second",
                            "refines": ["REQ-002"],
                        },
                    ],
                },
            ],
            "backends": [{"id": "BKS-SECOND", "realizes": ["SPEC-SECOND"]}],
            "verifications": [
                {
                    "id": "VER-FIRST",
                    "verifies": ["SPEC-FIRST"],
                    "method": "First method",
                    "criteria": ["First criterion"],
                },
                {
                    "id": "VER-SECOND",
                    "verifies": ["BKS-SECOND"],
                    "method": "Second method",
                    "criteria": ["Second criterion"],
                },
            ],
        },
        "verification": {
            "source_sha": SHA,
            "source_clean": True,
            "exploratory": False,
            "tests": [
                {
                    "id": "TEST-MATCHING",
                    "verifies": ["VER-FIRST", "VER-SECOND"],
                    "cases": [_case("test_matching", ARTIFACT)],
                },
                {
                    "id": "TEST-UNRELATED",
                    "verifies": ["VER-SECOND", "VER-UNRELATED"],
                    "cases": [
                        _case("test_unrelated", "https://example.invalid/other.sc")
                    ],
                },
            ],
        },
    }


def _case(node: str, link: str) -> dict:
    return {
        "nodeid": node,
        "status": "passed",
        "native": True,
        "artifacts": [{"link": link}, {"link": link}],
    }


@pytest.mark.skipif(shutil.which("hugo") is None, reason="Hugo not installed")
@pytest.mark.parametrize(
    ("first", "second", "message"),
    [
        ("basic-geometry", "anchors-local-frames", "Conflicting example category"),
        ("not-declared", "not-declared", "Unknown example category"),
    ],
)
def test_invalid_example_category_is_rejected(
    tmp_path: Path, first: str, second: str, message: str
) -> None:
    (tmp_path / "hugo.toml").write_text('baseURL = "https://example.invalid/"\n')
    layout = tmp_path / "layouts"
    partials = layout / "partials/forge"
    partials.mkdir(parents=True)
    shutil.copyfile(
        ROOT / "site/current/layouts/partials/forge/example-catalog.html",
        partials / "example-catalog.html",
    )
    for name in ("home.html", "index.html"):
        (layout / name).write_text(
            '{{ partial "forge/example-catalog.html" hugo.Data.forge.modeling }}'
        )
    folder = tmp_path / "data/forge"
    folder.mkdir(parents=True)
    shutil.copyfile(
        ROOT / "site/current/data/forge/example_categories.yml",
        folder / "example_categories.yml",
    )
    data = _payload()
    data["operations"][0]["examples"][0]["catalog_category"] = first
    data["operations"][1]["examples"][0]["catalog_category"] = second
    (folder / "modeling.json").write_text(json.dumps(data))
    result = subprocess.run(
        ["hugo", "--source", str(tmp_path)], capture_output=True, text=True
    )
    assert result.returncode != 0
    assert message in result.stderr


@pytest.mark.skipif(shutil.which("hugo") is None, reason="Hugo not installed")
@pytest.mark.parametrize("lane", ["", "dev/", "test/"])
def test_compact_sitemap_preserves_html(tmp_path: Path, lane: str) -> None:
    base = "https://brainboxemb.github.io/lib.py.cad.cbpf/" + lane
    (tmp_path / "hugo.toml").write_text(f'baseURL = "{base}"\n')
    layouts = tmp_path / "layouts"
    layouts.mkdir()
    for name in ("home.html", "page.html", "section.html", "taxonomy.html", "term.html"):
        (layouts / name).write_text("<html><body>{{ .Title }}</body></html>")
    for name in (
        "api/_index.md",
        "api/box.md",
        "examples/_index.md",
        "examples/box.md",
        "guide/_index.md",
        "guide/design.md",
        "specifications/_index.md",
        "specifications/box.md",
        "workspace/_index.md",
        "workspace/box.md",
        "cheatsheet.md",
        "model-authoring.md",
        "modeling-guide.md",
    ):
        page = tmp_path / "content" / name
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text("---\ntitle: Fixture\n---\nContent.\n")
    disabled = tmp_path / "content/api/disabled.md"
    disabled.write_text("---\ntitle: Disabled\nsitemap:\n  disable: true\n---\n")

    def render(destination: Path) -> set[str]:
        subprocess.run(
            ["hugo", "--source", str(tmp_path), "--destination", str(destination)],
            check=True,
            capture_output=True,
        )
        root = ElementTree.parse(destination / "sitemap.xml").getroot()
        return {
            node.text or ""
            for node in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        }

    before = tmp_path / "before"
    after = tmp_path / "after"
    original = render(before)
    shutil.copyfile(
        ROOT / "site/current/layouts/sitemap.xml", layouts / "sitemap.xml"
    )
    selected = render(after)
    expected = {
        base + route
        for route in (
            "",
            "api/",
            "api/box/",
            "examples/",
            "guide/",
            "specifications/",
            "cheatsheet/",
            "model-authoring/",
            "modeling-guide/",
        )
    }
    assert expected <= original
    assert base + "workspace/box/" in original
    assert base + "examples/box/" in original
    assert base + "api/disabled/" not in original
    assert selected == (original if lane else expected)
    assert {
        page.relative_to(before): page.read_bytes()
        for page in before.rglob("*.html")
    } == {
        page.relative_to(after): page.read_bytes()
        for page in after.rglob("*.html")
    }
