"""Prove the shared lane identity rules without rendering or Git writes."""

import pytest

from forge_dev_tools.pages.inputs.lane_identity import (
    DOCUMENT_REFS,
    SOURCE_REFS,
    validate_lane_refs,
    validate_publication_refs,
)

SHA = "a" * 40


def test_source_and_document_ref_order() -> None:
    assert SOURCE_REFS == ("main", "dev", "build/main", "build/dev", "build/test")
    assert DOCUMENT_REFS == (
        "main",
        "dev",
        "build/main",
        "build/dev",
        "build/test",
        "doc/main",
        "doc/dev",
        "doc/test",
    )


@pytest.mark.parametrize("lane", ["main", "dev"])
def test_permanent_lane_requires_source_and_document(lane: str) -> None:
    expected = {lane: SHA, f"build/{lane}": "", f"doc/{lane}": SHA}
    validate_lane_refs(lane, expected)
    validate_lane_refs(lane, {**expected, f"build/{lane}": SHA})
    with pytest.raises(ValueError, match="Invalid lane input identity"):
        validate_lane_refs(lane, {**expected, lane: ""})
    with pytest.raises(ValueError, match="Invalid lane input identity"):
        validate_lane_refs(lane, {**expected, f"doc/{lane}": "bad"})
    with pytest.raises(ValueError, match="Invalid lane input refs"):
        validate_lane_refs(lane, {**expected, "build/test": SHA})


@pytest.mark.parametrize("base", [None, "main", "dev"])
def test_test_lane_requires_exact_evidence_and_optional_base(base: str | None) -> None:
    expected = {"build/test": SHA, "doc/test": SHA}
    if base is not None:
        expected[base] = SHA
    validate_lane_refs("test", expected)
    with pytest.raises(ValueError, match="Invalid lane input identity"):
        validate_lane_refs("test", {**expected, "build/test": ""})
    with pytest.raises(ValueError, match="Invalid lane input refs"):
        validate_lane_refs("test", {**expected, "build/dev": SHA})


def test_test_lane_rejects_both_bases_and_unknown_lane() -> None:
    with pytest.raises(ValueError, match="Invalid lane input refs"):
        validate_lane_refs(
            "test", {"build/test": SHA, "doc/test": SHA, "main": SHA, "dev": SHA}
        )
    with pytest.raises(ValueError, match="Unknown publication lane"):
        validate_lane_refs("other", {})


def test_combined_renderer_accepts_existing_source_and_document_sets() -> None:
    source = {
        "main": SHA,
        "dev": SHA,
        "build/main": "",
        "build/dev": "",
        "build/test": "",
    }
    validate_publication_refs(source)
    docs = {
        **source,
        "build/test": SHA,
        "doc/main": SHA,
        "doc/dev": SHA,
        "doc/test": SHA,
    }
    validate_publication_refs(docs)
    with pytest.raises(ValueError, match="Invalid Pages input refs"):
        validate_publication_refs({**source, "doc/main": SHA})
    with pytest.raises(ValueError, match="Invalid Pages input identity: build/test"):
        validate_publication_refs({**docs, "build/test": ""})
    with pytest.raises(ValueError, match="Invalid Pages input identity: doc/dev"):
        validate_publication_refs({**docs, "doc/dev": ""})
