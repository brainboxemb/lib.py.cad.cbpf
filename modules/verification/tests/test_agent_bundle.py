"""Check standalone navigation and one-pass inventory use."""

import json
from pathlib import Path

import pytest

from forge_dev_tools import agent_bundle

ROOT = Path(__file__).resolve().parents[3]


def test_real_bundle_from_current_source(tmp_path, monkeypatch):
    """Use actual canonical records without importing Forge or running CAD."""
    identity = agent_bundle.checkout_identity(ROOT)
    # The unit suite also runs in dirty developer checkouts. Publication
    # itself rejects them, tested separately below.
    identity = {
        **identity,
        "dirty": False,
        "repository_url": "https://github.com/brainboxemb/lib.py.cad.forge.DEV",
    }
    monkeypatch.setattr(agent_bundle, "checkout_identity", lambda _: identity)
    original = agent_bundle.load_context_inventory
    calls = []

    def load(root):
        calls.append(root)
        return original(root)

    monkeypatch.setattr(agent_bundle, "load_context_inventory", load)
    out = tmp_path / "agent"
    manifest = agent_bundle.build_bundle(ROOT, out)
    assert calls == [ROOT]
    assert manifest == json.loads((out / "manifest.json").read_text())
    assert manifest["topics"] > 0
    assert manifest["declared_tests"] > 0
    assert manifest["kind"] == "source-only"
    assert manifest["source_sha"] == identity["source_sha"]
    human = json.loads((out / "developer-data.json").read_text())
    assert human["source_sha"] == manifest["source_sha"]
    assert len(human["topics"]) == manifest["topics"]
    assert len(human["tests"]) == manifest["declared_tests"]
    assert human["topics"]["primitives3d.box"]["tests"]
    assert "primitives3d.box" in human["tests"]["TEST-BOX-NATIVE-GEOMETRY"]["topics"]
    assert human["kind"] == "source-only"

    index = json.loads((out / "index.json").read_text())
    assert index["categories"]["primitives3d"] == "api/primitives3d/index.json"
    assert index["source_sha"] == manifest["source_sha"]
    assert "Generated record paths are relative to agent/" in index["instructions"][0]
    assert "raw evidence" in index["instructions"][0]
    qualification = index["qualification"]
    assert qualification["branch"] == "build/dev"
    assert "manifest" not in qualification
    assert "verification" not in qualification
    assert "published_baseline" not in qualification
    assert "no observed results" in qualification["rule"]
    assert set(index["guides"]) == {
        "fundamentals",
        "architecture",
        "workflow",
        "software",
        "documentation",
        "testing",
        "traceability",
    }
    assert human["guidance_source_sha"] == manifest["source_sha"]
    assert not any("Stable Promotion" in row["title"] for row in human["architecture"])
    for key, record in index["guides"].items():
        guide = (out / record).read_text()
        assert human["guides"][key]["markdown"] == guide
        assert manifest["source_sha"] in guide
    workflow = (out / index["workflow"]).read_text()
    assert "python -m pytest -q tests/unit/frontend/test_box.py" in workflow
    assert "tests/unit/ir/test_box_dimensions.py" in workflow
    assert "python -m forge_dev_tools --active-step" in workflow
    category = json.loads((out / index["categories"]["primitives3d"]).read_text())
    path = category["topics"]["primitives3d.box"]["record"]
    box = json.loads((out / path).read_text())
    assert box["source_sha"] == manifest["source_sha"]
    assert "SPEC-BOX-GEOMETRY" in {row["id"] for row in box["specifications"]}
    assert "SPEC-BOX-DIMENSIONS" in {row["id"] for row in box["specifications"]}
    assert "evidence" not in box
    native = next(
        row for row in box["tests"] if row["id"] == "TEST-BOX-NATIVE-GEOMETRY"
    )
    assert native["purpose"]
    module = json.loads((out / native["record"]).read_text())
    case = next(
        row for row in module["definitions"] if row["logical_id"] == native["id"]
    )
    assert "60 x 40 x 10" in case["scenario"]["given"]
    assert any("volume_mm3" in row["expression"] for row in case["assertions"])
    assert "primitives3d.box" in case["topics"]
    assert case["owner"] == "backend"
    assert module["source"] == native["source"]
    test_index = json.loads((out / index["test_index"]).read_text())
    lookup = json.loads((out / test_index["logical_prefixes"]["box"]).read_text())
    assert lookup["logical_ids"][native["id"]]["record"] == native["record"]
    assert module["verification"]["VER-BOX-NATIVE-GEOMETRY"]["criteria"]
    assert manifest["test_definitions"] > manifest["declared_tests"]
    assert (
        sum(
            len(json.loads((out / path).read_text())["modules"])
            for path in test_index["groups"].values()
        )
        == manifest["test_modules"]
    )
    assert not list((out / "api").rglob("*.md"))
    large = json.loads((out / "api/features/feature.json").read_text())
    assert large["view"] == "overview"
    details_path = out / large["details_record"]
    details = json.loads(details_path.read_text())
    assert details["view"] == "full"
    for key in ("tests", "verifications", "specifications", "backends"):
        assert {r["id"] for r in large[key]} == {r["id"] for r in details[key]}
    assert (
        out / "api/features/feature.json"
    ).stat().st_size < details_path.stat().st_size
    assert not (out / "verification").exists()
    with pytest.raises(ValueError, match="output must be empty"):
        agent_bundle.build_bundle(ROOT, out)


def test_dirty_checkout_is_rejected_before_loading(tmp_path, monkeypatch):
    monkeypatch.setattr(agent_bundle, "checkout_identity", lambda _: {"dirty": True})
    with pytest.raises(ValueError, match="clean GitHub"):
        agent_bundle.build_bundle(ROOT, tmp_path / "agent")
    assert not (tmp_path / "agent").exists()


def test_dangling_navigation_rejected():
    with pytest.raises(ValueError, match="Missing generated link"):
        agent_bundle._check_navigation({"index.md": "[Box](api/box.md)"})


def test_authored_guide_links_are_pinned_and_missing_links_fail():
    source = "https://github.com/example/repo/blob/" + "a" * 40
    kinds = {"folder": "tree", "guide.md": "blob"}
    text = agent_bundle._pin_guide_links(
        "guide.md", source, "[folder](folder/) [guide](guide.md#title)", kinds.get
    )
    assert "/tree/" + "a" * 40 + "/folder" in text
    assert "/blob/" + "a" * 40 + "/guide.md#title" in text
    with pytest.raises(ValueError, match="Missing authored guide link"):
        agent_bundle._pin_guide_links(
            "guide.md", source, "[bad](missing.md)", kinds.get
        )
    with pytest.raises(ValueError, match="Missing authored guide link"):
        agent_bundle._pin_guide_links("guide.md", source, "[bad](../x)", kinds.get)
