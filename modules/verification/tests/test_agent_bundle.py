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

    index = (out / "index.md").read_text()
    assert "api/primitives3d/index.md" in index
    assert "workflows/index.md" in index
    assert "verification/index.md" in index
    category = (out / "api/primitives3d/index.md").read_text()
    assert "[primitives3d.box](box.md)" in category
    box = (out / "api/primitives3d/box.md").read_text()
    assert "SPEC-BOX-GEOMETRY" in box
    assert "TEST-BOX-NATIVE-GEOMETRY" in box
    assert "src/forge/frontend/primitives3d/box.py" in box
    assert "/tree/" + identity["source_sha"] in box
    detail = (out / "api/primitives3d/box.details.md").read_text()
    assert "[Contract details](box.details.md)" in box
    assert "Dimensions must be finite and strictly positive." in detail
    assert len(box.encode()) < len(detail.encode())
    assert "Source-only query; no observed results" in box
    assert "--view" not in box
    pages = list((out / "verification").glob("*.md"))
    reverse = next(
        page.read_text()
        for page in pages
        if "TEST-BOX-NATIVE-GEOMETRY" in page.read_text()
    )
    assert "../api/primitives3d/box.md" in reverse
    agent_bundle._check_navigation(
        {
            page.relative_to(out).as_posix(): page.read_text()
            for page in out.rglob("*.md")
        }
    )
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
