"""Verify independent reader expectations without executing Hugo or CAD."""

import pytest

from forge_dev_tools.pages.reader_audit import (
    _Reader,
    audit_navigation,
    audit_reference,
    audit_test_readers,
    expected_examples,
    expected_guide,
    expected_matrix,
    expected_related_records,
)


def _data() -> dict:
    return {
        "operations": [{"id": "box", "examples": [{"code": "Box(1, 2, 3)"}]}],
        "specifications": {
            "families": [
                {
                    "key": "primitives3d/box",
                    "title": "Box",
                    "api": ["box"],
                    "specifications": [{"id": "SPEC-BOX"}],
                    "guide": {
                        "example_api": "box",
                        "example_title": "Make a box",
                        "overview": "A simple\n box.",
                    },
                },
                {
                    "key": "features/other",
                    "title": "Other",
                    "api": ["box"],
                    "specifications": [{"id": "SPEC-OTHER"}],
                },
            ],
            "backends": [{"id": "BKS-BOX", "realizes": ["SPEC-BOX"]}],
            "verifications": [
                {"id": "VER-BOX", "verifies": ["BKS-BOX", "box"]},
                {"id": "VER-OTHER", "verifies": ["SPEC-OTHER"]},
            ],
        },
    }


def test_matrix_keeps_shared_family_links_and_exact_counts() -> None:
    data = _data()
    assert expected_matrix(data)[0][1][-3:] == ("Unavailable", "—", "—")
    data["verification"] = {
        "tests": [
            {
                "verifies": ["VER-BOX"],
                "cases": [{"status": "passed"}, {"status": "failed"}],
            },
            {"verifies": ["VER-BOX"], "cases": []},
        ]
    }
    rows = expected_matrix(data)
    assert rows[0] == (
        "VER-BOX",
        (
            "VER-BOX",
            "BKS-BOX, box",
            "Box, Other",
            "2",
            "failed: 1, not collected (logical test): 1, passed: 1",
            "—",
        ),
        ("../primitives3d/box/#ver-box", "../features/other/#ver-box"),
    )
    assert rows[1][1][-3:] == ("Unmapped", "—", "—")


def test_guide_uses_only_authored_runnable_examples() -> None:
    data = _data()
    assert expected_guide(data) == [
        ("../specifications/primitives3d/box/", "Make a box →", "A simple box.")
    ]
    data["operations"][0]["examples"] = []
    assert expected_guide(data) == []


def test_reader_parses_exact_cells_and_cards() -> None:
    reader = _Reader()
    reader.feed(
        '<h1>Verification matrix</h1><span id="verification-matrix"></span>'
        '<tr data-verification-id="VER-BOX"><td>VER-BOX</td>'
        '<td><a href="../box/#ver-box">Box</a></td><td>failed: 1</td></tr>'
        '<a class="forge-route" href="../specifications/box/">'
        "<span>Make a box →</span><span>A simple box.</span></a>"
    )
    assert reader.h1_count == 1
    assert "verification-matrix" in reader.ids
    assert reader.rows == [
        ("VER-BOX", ("VER-BOX", "Box", "failed: 1"), ("../box/#ver-box",))
    ]
    assert reader.cards == [("../specifications/box/", "Make a box →", "A simple box.")]


def test_shared_test_reader_audit_requires_candidate_navigation_and_compact_pages(
    tmp_path,
):
    base = "/cbpf/test/"
    step = tmp_path / "steps/step0136"
    landing = tmp_path / "index.html"
    landing.write_text("<h1>Shared PR preview</h1>")
    audit_test_readers(tmp_path, base)
    cards = (
        '<a class="forge-route" href="steps/step0136/api/">'
        "<span>API Reference →</span><span>Details.</span></a>"
        '<a class="forge-route" href="steps/step0136/cheatsheet/">'
        "<span>Cheatsheet →</span><span>Syntax.</span></a>"
    )
    landing.write_text(cards)
    with pytest.raises(ValueError, match="unavailable candidate documentation"):
        audit_test_readers(tmp_path, base)

    api = step / "api/index.html"
    detail = step / "api/primitives3d/index.html"
    cheat = step / "cheatsheet/index.html"
    for path in (api, detail, cheat):
        path.parent.mkdir(parents=True, exist_ok=True)
    api.write_text('<h1>API Reference</h1><span id="modeling-api"></span>')
    detail.write_text("<h1>Primitives 3D</h1>")
    cheat.write_text('<h1>Cheatsheet</h1><span id="modeling-cheatsheet"></span>')
    audit_test_readers(tmp_path, base)

    detail.write_text("<h1>Primitives 3D</h1><h1>Modeling API</h1>")
    with pytest.raises(ValueError, match="one TEST API page heading"):
        audit_test_readers(tmp_path, base)
    detail.write_text("<h1>Primitives 3D</h1>")
    landing.write_text(cards.replace("steps/step0136/", "../dev/"))
    with pytest.raises(ValueError, match="Missing TEST candidate reader navigation"):
        audit_test_readers(tmp_path, base)


def test_rendered_reference_navigation(tmp_path):
    base = "/cbpf/dev/"
    nav = (
        '<nav><a href="/cbpf/dev/api/">API Reference</a>'
        '<a href="/cbpf/dev/cheatsheet/">Cheatsheet</a></nav>'
    )
    cards = (
        '<a class="forge-route" href="api/">'
        "<span>API Reference →</span><span>Details.</span></a>"
        '<a class="forge-route" href="cheatsheet/">'
        "<span>Cheatsheet →</span><span>Syntax.</span></a>"
    )
    landing = tmp_path / "index.html"
    landing.write_text(nav + cards, encoding="utf-8")
    root = [(base, "Development")]
    trails = (
        ("api", root, "API Reference"),
        ("cheatsheet", root, "Cheatsheet"),
        (
            "api/primitives3d",
            root + [(base + "api/", "API Reference")],
            "Primitives 3D",
        ),
        (
            "specifications/primitives3d/box",
            root
            + [
                (base + "specifications/", "Specifications"),
                (base + "specifications/primitives3d/", "Primitives 3D"),
            ],
            "Box",
        ),
    )
    for route, ancestors, title in trails:
        page = tmp_path / route / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(nav + _breadcrumb(ancestors, title), encoding="utf-8")
    audit_navigation(tmp_path, base, "dev")

    landing.write_text(nav + cards.replace("API Reference →", "Look up a signature →"))
    with pytest.raises(ValueError, match="first landing cards"):
        audit_navigation(tmp_path, base, "dev")

    landing.write_text(nav + cards, encoding="utf-8")
    api = tmp_path / "api/index.html"
    correct = api.read_text()
    api.write_text(correct.replace(nav, nav.replace("/dev/", "/")))
    with pytest.raises(ValueError, match="Missing direct reference navigation"):
        audit_navigation(tmp_path, base, "dev")

    api.write_text(correct)
    box = tmp_path / "specifications/primitives3d/box/index.html"
    box.write_text(nav + _breadcrumb(root, "Box"), encoding="utf-8")
    with pytest.raises(ValueError, match="Incorrect breadcrumb hierarchy"):
        audit_navigation(tmp_path, base, "dev")


def _breadcrumb(ancestors, title):
    links = "".join(f'<li><a href="{href}">{name}</a></li>' for href, name in ancestors)
    return (
        f'<nav aria-label="Breadcrumb"><ol>{links}'
        f'<li aria-current="page">{title}</li></ol></nav>'
    )


def test_compact_reference_audits_direct_links_and_old_fragments(tmp_path):
    data = {
        "operations": [
            {
                "id": "shape2d.named-geometry.segments",
                "categories": [{"id": "shape2d/named-geometry"}],
            },
            {
                "id": "primitives2d.move",
                "categories": [{"id": "primitives2d"}],
            },
        ],
        "geometry_types": [{"name": "Axis"}],
    }
    destinations = (
        ("shape2d/named-geometry", "shape2d-named-geometry-segments"),
        ("transformations", "primitives2d-move"),
        ("geometry/axis", "geometry-axis"),
    )
    api = tmp_path / "api"
    api.mkdir()
    cheat = tmp_path / "cheatsheet"
    cheat.mkdir()
    index_html = '<h1>API Reference</h1><span id="modeling-api"></span>'
    cheat_html = (
        '<h1>Cheatsheet</h1><span id="modeling-cheatsheet"></span>'
        '<h2 id="examples">Examples</h2>'
    )
    for category, anchor in destinations:
        detail = api / category / "index.html"
        detail.parent.mkdir(parents=True)
        detail.write_text(f'<h1>Reference</h1><h3 id="{anchor}">Detail</h3>')
        index_html += (
            f'<span id="{anchor}"></span><a href="{category}/#{anchor}">Open</a>'
        )
        cheat_html += f'<a href="../api/{category}/#{anchor}">Open</a>'
    (api / "index.html").write_text(index_html)
    (cheat / "index.html").write_text(cheat_html)
    audit_reference(tmp_path, data)
    (cheat / "index.html").write_text(cheat_html.replace("transformations/", ""))
    with pytest.raises(ValueError, match="Missing direct Cheatsheet link"):
        audit_reference(tmp_path, data)
    (cheat / "index.html").write_text(cheat_html)
    (api / "index.html").write_text(index_html.replace('id="geometry-axis"', ""))
    with pytest.raises(ValueError, match="Missing API root compatibility link"):
        audit_reference(tmp_path, data)


def test_example_links_join_exact_case_artifacts_and_keep_all_verifications() -> None:
    data = _data()
    data["source_sha"] = "qualified"
    example = {
        "file": "examples/test_box/model.py",
        "name": "Box",
        "artifacts": {"Native model": "https://example.invalid/box.sc"},
    }
    data["operations"][0]["examples"] = [example, example]
    data["verification"] = {
        "source_sha": "qualified",
        "tests": [
            {
                "verifies": ["VER-BOX", "VER-OTHER"],
                "cases": [
                    {
                        "status": "passed",
                        "artifacts": [{"link": "https://example.invalid/box.sc"}],
                    },
                ],
            },
            {
                "verifies": ["VER-UNRELATED"],
                "cases": [
                    {
                        "status": "passed",
                        "artifacts": [{"link": "https://example.invalid/other.sc"}],
                    },
                ],
            },
        ],
    }
    assert expected_examples(data) == {
        "test-box": ("Box", {"VER-BOX", "VER-OTHER"}),
    }
    for _, cells, links in expected_matrix(data):
        assert cells[-1] == "Box"
        assert links[-1] == "../../examples/test-box/"
    data["verification"]["source_sha"] = "stale"
    assert expected_examples(data) == {"test-box": ("Box", set())}

    # An adopted result still belongs to the original execution, not the squash.
    data["source_sha"] = "accepted"
    data["execution_source_sha"] = "qualified"
    data["verification"]["source_sha"] = "qualified"
    assert expected_examples(data) == {
        "test-box": ("Box", {"VER-BOX", "VER-OTHER"}),
    }
    for _, cells, links in expected_matrix(data):
        assert cells[-1] == "Box"
        assert links[-1] == "../../examples/test-box/"
    for wrong_source in ("accepted", "stale"):
        data["verification"]["source_sha"] = wrong_source
        assert expected_examples(data) == {"test-box": ("Box", set())}


def test_related_records_exclude_unrelated_and_api_only_targets() -> None:
    data = _data()
    data["specifications"]["families"][0]["specifications"][0]["refines"] = ["REQ-001"]
    assert expected_related_records(data, {"VER-BOX"}) == {
        "example-ver-box",
        "example-bks-box",
        "example-spec-box",
        "example-req-001",
    }
    assert expected_related_records(data, set()) == set()


def test_reader_rejects_duplicate_workspace_record_ids() -> None:
    reader = _Reader()
    record = '<details id="example-spec-box" data-workspace-record="SPEC-BOX">'
    reader.feed(record + "</details>")
    with pytest.raises(ValueError, match="duplicate workspace record ID"):
        reader.feed(record + "</details>")
