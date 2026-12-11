"""Check controlled source selection without rendering a page."""

import pytest

from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.inputs.documents import (
    read_authoring_document,
    read_project_document,
)


def test_project_plan_uses_identity_without_reading_working_notes(
    tmp_path, monkeypatch
):
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "revision", lambda ref: "dev-source")
    monkeypatch.setattr(reader, "files", lambda revision: ["docs/notes/plan.md"])

    def read(revision, path):
        pytest.fail("The public plan projection must not read working notes")

    monkeypatch.setattr(reader, "read", read)
    plan = read_project_document(reader, "plan", "main-source", False)
    assert plan is not None
    assert plan.revision == "dev-source"
    assert plan.path == "docs/notes/plan.md"
    assert plan.text == ""
    independent = read_project_document(reader, "plan", "main-source", True)
    assert independent is not None
    assert independent.revision == "main-source"
    assert read_project_document(reader, "architecture", "main-source", True) is None


def test_authoring_document_reads_exact_legacy_source(tmp_path, monkeypatch):
    reader = GitSource(tmp_path)
    path = "step0123/model-authoring.md"
    monkeypatch.setattr(reader, "files", lambda revision: [path])

    def read(revision, filename):
        assert revision == "historical-source"
        assert filename == path
        return "Controlled guide"

    monkeypatch.setattr(reader, "read", read)
    document = read_authoring_document(reader, "step0123", "historical-source")
    assert document is not None
    assert document.path == path
    assert document.text == "Controlled guide"
    assert read_authoring_document(reader, "step0123", None) is None
