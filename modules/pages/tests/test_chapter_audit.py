"""Check chapter evidence coverage without executing Hugo or CAD."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.chapter_audit import (
    audit_chapters,
    expected_records,
    primary_examples,
    read_chapters,
)

SPECS = {
    "families": [
        {
            "key": "primitives3d/box",
            "api": ["primitives3d.box"],
            "specifications": [{"id": "SPEC-BOX"}],
        }
    ],
    "backends": [{"id": "BKS-SC-BOX", "realizes": ["SPEC-BOX"]}],
    "verifications": [
        {"id": "VER-BOX", "verifies": ["BKS-SC-BOX"]},
        {"id": "VER-API", "verifies": ["primitives3d.box"]},
        {"id": "VER-OTHER", "verifies": ["SPEC-OTHER"]},
    ],
}


def test_expected_records_use_canonical_relations() -> None:
    assert expected_records(SPECS, ["primitives3d/box"]) == {
        "SPEC-BOX",
        "BKS-SC-BOX",
        "VER-BOX",
        "VER-API",
    }
    assert expected_records(SPECS, ["features/loft"]) is None


def test_shared_relations_require_one_chapter_anchor_per_record() -> None:
    specs = {
        **SPECS,
        "families": [
            *SPECS["families"],
            {
                "key": "features/loft",
                "api": ["features.loft"],
                "specifications": [{"id": "SPEC-LOFT"}],
            },
        ],
        "backends": [
            {"id": "BKS-SC-BOX", "realizes": ["SPEC-BOX", "SPEC-LOFT"]},
        ],
        "verifications": [
            *SPECS["verifications"],
            {"id": "VER-LOFT", "verifies": ["SPEC-LOFT", "SPEC-BOX"]},
        ],
    }
    keys = ["primitives3d/box", "features/loft"]
    assert expected_records(specs, keys) == {
        "SPEC-BOX",
        "SPEC-LOFT",
        "BKS-SC-BOX",
        "VER-BOX",
        "VER-API",
        "VER-LOFT",
    }
    with pytest.raises(ValueError, match="Duplicate controlled source record"):
        expected_records(
            {
                **specs,
                "verifications": [*specs["verifications"], specs["verifications"][0]],
            },
            keys,
        )


def test_primary_example_preserves_family_api_order_and_guide() -> None:
    family = {**SPECS["families"][0], "api": ["second", "first"]}
    operations = [
        {"id": "first", "examples": [{"code": "first()\n"}]},
        {"id": "second", "examples": [{"code": "second()\n"}]},
    ]
    payload = {"specifications": {"families": [family]}, "operations": operations}
    assert primary_examples(payload, ["primitives3d/box"]) == {
        "primitives3d-box": "second()"
    }
    family["guide"] = {"example_api": "first"}
    assert primary_examples(payload, ["primitives3d/box"]) == {
        "primitives3d-box": "first()"
    }


def test_audit_rejects_missing_duplicate_and_unqualified_pages(tmp_path: Path) -> None:
    data = tmp_path / "data/forge/modeling/dev.json"
    data.parent.mkdir(parents=True)
    data.write_text(
        json.dumps(
            {
                "specifications": SPECS,
                "step": "step0097",
                "source_sha": "a" * 40,
                "qualification": "passed",
            }
        )
    )
    chapter = tmp_path / "chapter.yml"
    chapter.write_text(
        "chapters:\n- id: solid-modeling\n  title: Solid Modeling\n"
        "  intro: Test\n  families: [primitives3d/box]\n"
    )
    public = tmp_path / "public"
    page = public / "dev/specifications/solid-modeling/index.html"
    page.parent.mkdir(parents=True)
    root = page.parent.parent
    (root / "index.html").write_text(
        '<a href="solid-modeling/">Chapter</a>'
        '<a href="primitives3d/box/">Family</a>'
        '<a href="verification-matrix/">Matrix</a>'
    )
    family = root / "primitives3d/box/index.html"
    family.parent.mkdir(parents=True)
    category = family.parent.parent / "index.html"
    category.write_text('<a href="box/">Box</a>')
    family.write_text(
        '<div id="spec-box"></div><div id="bks-sc-box"></div>'
        '<div id="ver-box"></div><div id="ver-api"></div>'
    )
    text = "step0097 passed Source revision: " + "a" * 40
    text += "".join(
        f'<div id="{identifier}"></div>'
        for identifier in ("spec-box", "bks-sc-box", "ver-box", "ver-api")
    )
    page.write_text(text)
    audit_chapters(tmp_path / "data", public, chapter)
    page.write_text(text.replace('id="ver-api"', 'id="ver-box"'))
    with pytest.raises(ValueError, match="Chapter records differ"):
        audit_chapters(tmp_path / "data", public, chapter)
    page.write_text(text.replace("Source revision:", "Qualified source:"))
    with pytest.raises(ValueError, match="Incorrect chapter provenance"):
        audit_chapters(tmp_path / "data", public, chapter)
    page.write_text(
        text.replace('<div id="bks-sc-box"></div>', '<h4 id="bks-sc-box"></h4>')
    )
    with pytest.raises(ValueError, match="Controlled record IDs"):
        audit_chapters(tmp_path / "data", public, chapter)
    page.write_text(text)
    family.write_text("missing anchors")
    with pytest.raises(ValueError, match="Compatibility family anchors differ"):
        audit_chapters(tmp_path / "data", public, chapter)
    family.unlink()
    with pytest.raises(ValueError, match="Missing compatibility family"):
        audit_chapters(tmp_path / "data", public, chapter)
    data.unlink()
    with pytest.raises(ValueError, match="Unexpected chapter"):
        audit_chapters(tmp_path / "data", public, chapter)


def test_chapter_metadata_rejects_duplicate_family_and_reserved_route(
    tmp_path: Path,
) -> None:
    config = tmp_path / "chapters.yml"
    first = {
        "id": "solid-modeling",
        "title": "Solid Modeling",
        "intro": "Intro",
        "families": ["primitives3d/box"],
    }
    second = {**first, "id": "second"}
    config.write_text(json.dumps({"chapters": [first, second]}))
    with pytest.raises(ValueError, match="duplicate chapter family"):
        read_chapters(config)
    config.write_text(
        json.dumps({"chapters": [{**first, "id": "verification-matrix"}]})
    )
    with pytest.raises(ValueError, match="Invalid or duplicate specification chapter"):
        read_chapters(config)


def test_incomplete_chapter_retains_family_and_excludes_legacy_search(
    tmp_path: Path,
) -> None:
    data = tmp_path / "data/forge/modeling/dev.json"
    data.parent.mkdir(parents=True)
    data.write_text(json.dumps({"specifications": SPECS}))
    config = tmp_path / "chapters.yml"
    config.write_text(
        "chapters:\n- id: solid-modeling\n  title: Solid Modeling\n"
        "  intro: Test\n  families: [primitives3d/box, features/loft]\n"
    )
    public = tmp_path / "public"
    root = public / "dev/specifications"
    family = root / "primitives3d/box/index.html"
    family.parent.mkdir(parents=True)
    category = family.parent.parent / "index.html"
    category.write_text('<a href="box/">Box</a>')
    family.write_text(
        '<div id="spec-box"></div><div id="bks-sc-box"></div>'
        '<div id="ver-box"></div><div id="ver-api"></div>'
    )
    index = root / "index.html"
    index.write_text(
        '<a href="primitives3d/box/">Family</a>'
        '<a href="verification-matrix/">Matrix</a>'
    )
    search = public / "en.search-data.test.json"
    routes = {
        "/forge/dev/specifications/": {},
        "/forge/dev/specifications/verification-matrix/": {},
    }
    search.write_text(json.dumps(routes))
    audit_chapters(tmp_path / "data", public, config, base_path="/forge/")
    category.write_text("<p>Missing child</p>")
    with pytest.raises(ValueError, match="Missing category links"):
        audit_chapters(tmp_path / "data", public, config, base_path="/forge/")
    category.unlink()
    with pytest.raises(ValueError, match="Missing compatibility category"):
        audit_chapters(tmp_path / "data", public, config, base_path="/forge/")
    category.write_text('<a href="box/">Box</a>')
    search.write_text(
        json.dumps({**routes, "/forge/dev/specifications/primitives3d/box/": {}})
    )
    with pytest.raises(ValueError, match="Specification search routes differ"):
        audit_chapters(tmp_path / "data", public, config, base_path="/forge/")
    search.write_text(json.dumps(routes))
    index.write_text('<a href="verification-matrix/">Matrix</a>')
    with pytest.raises(ValueError, match="Missing specification index links"):
        audit_chapters(tmp_path / "data", public, config, base_path="/forge/")
