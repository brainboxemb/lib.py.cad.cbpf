"""Check chapter evidence coverage without executing Hugo or CAD."""

import json
from pathlib import Path

import pytest

from forge_dev_tools.pages.chapter_audit import (
    audit_chapters,
    expected_records,
    primary_examples,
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
    chapter.write_text("families: [primitives3d/box]\n")
    public = tmp_path / "public"
    page = public / "dev/specifications/solid-modeling/index.html"
    page.parent.mkdir(parents=True)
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
    data.unlink()
    with pytest.raises(ValueError, match="Unexpected chapter"):
        audit_chapters(tmp_path / "data", public, chapter)
