"""Exercise lane orchestration without live writes or runner dependencies."""

import json
from pathlib import Path
from unittest.mock import Mock, call

import pytest

from forge_dev_tools.pages import (
    doc_compose,
    doc_projection,
    git_source,
    lane_workflow,
    prepare_checkout,
    publish,
    site_build,
)

from forge_dev_tools.pages.publication import documents

REPOSITORY = "owner/repo"
SOURCE = "a" * 40
DOCUMENT = "b" * 40
REFS = {"dev": SOURCE, "doc/dev": DOCUMENT, "build/dev": ""}


@pytest.mark.parametrize("current_only", [True, False])
def test_generate_prepares_exact_lane_before_projection(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, current_only: bool
) -> None:
    operations = Mock()
    monkeypatch.setattr(prepare_checkout, "prepare_checkout", operations.prepare)
    monkeypatch.setattr(doc_projection, "project_lane", operations.project)
    reader = Mock()
    monkeypatch.setattr(git_source, "GitSource", Mock(return_value=reader))

    lane_workflow.generate_documents(
        tmp_path, REPOSITORY, "dev", current_only=current_only
    )

    assert operations.mock_calls == [
        call.prepare(tmp_path.resolve(), lane="dev", current_only=current_only),
        call.project(
            reader,
            REPOSITORY,
            "dev",
            tmp_path / "build/projection",
            independent=True,
            current_only=current_only,
        ),
    ]


def test_publish_documents_returns_exact_shas(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    accept = Mock(return_value=(SOURCE, DOCUMENT))
    monkeypatch.setattr(documents, "accept_projection", accept)
    output = tmp_path / "outputs"
    projection = tmp_path / "lane-documents"
    lane_workflow.publish_documents(
        tmp_path, REPOSITORY, "dev", projection, output, current_only=True
    )
    accept.assert_called_once_with(
        tmp_path, REPOSITORY, "dev", projection, current_only=True
    )
    assert output.read_text() == f"source_sha={SOURCE}\ndoc_sha={DOCUMENT}\n"

    accept.return_value = (SOURCE, "not-a-sha")
    output.unlink()
    with pytest.raises(ValueError, match="identity"):
        lane_workflow.publish_documents(
            tmp_path, REPOSITORY, "dev", projection, output, current_only=True
        )
    assert not output.exists()


@pytest.mark.parametrize(
    ("lane", "doc_sha", "current_only", "scope"),
    [("dev", DOCUMENT, True, "current"), ("test", None, False, "full")],
)
def test_render_preserves_inputs_and_outputs(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    lane: str,
    doc_sha: str | None,
    current_only: bool,
    scope: str,
) -> None:
    operations = Mock()
    operations.compose.return_value = REFS
    monkeypatch.setattr(doc_compose, "compose_lane", operations.compose)
    monkeypatch.setattr(site_build, "render_lane", operations.render)
    output = tmp_path / "outputs"
    projection = tmp_path / "build/projection"
    lane_workflow.render_documents(
        tmp_path,
        REPOSITORY,
        lane,
        output,
        doc_sha=doc_sha,
        current_only=current_only,
    )
    assert operations.mock_calls == [
        call.compose(
            tmp_path,
            REPOSITORY,
            lane,
            projection,
            doc_sha=doc_sha,
            current_only=current_only,
        ),
        call.render(
            tmp_path / "site",
            projection,
            tmp_path / "build/lane",
            lane,
            current_only=current_only,
        ),
    ]
    assert output.read_text().splitlines() == [
        f"scope={scope}",
        f"expected-refs={json.dumps(REFS, sort_keys=True)}",
    ]


@pytest.mark.parametrize(
    ("lane", "scope", "current_only", "has_history", "refs"),
    [
        ("test", "current", True, False, "{}"),
        ("dev", "current", False, False, "{}"),
        ("dev", "current", True, True, "{}"),
        ("dev", "full", True, True, "{}"),
        ("dev", "full", False, False, "{}"),
        ("dev", "invalid", False, False, "{}"),
        ("dev", "current", True, False, ""),
    ],
)
def test_publish_rejects_bad_scope_before_atomic_write(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    lane: str,
    scope: str,
    current_only: bool,
    has_history: bool,
    refs: str,
) -> None:
    writer = Mock()
    monkeypatch.setattr(publish, "publish_lane", writer)
    if has_history:
        (tmp_path / "history").mkdir()
    with pytest.raises(ValueError):
        lane_workflow.publish_site(
            tmp_path, tmp_path, lane, refs, scope, current_only=current_only
        )
    writer.assert_not_called()


@pytest.mark.parametrize(
    ("lane", "scope", "current_only"),
    [("dev", "current", True), ("dev", "full", False), ("test", "full", False)],
)
def test_publish_passes_valid_scope_to_existing_atomic_publisher(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    lane: str,
    scope: str,
    current_only: bool,
) -> None:
    writer = Mock()
    monkeypatch.setattr(publish, "publish_lane", writer)
    if lane == "dev" and scope == "full":
        for route in ("history", "steps"):
            (tmp_path / route).mkdir()
            (tmp_path / route / "index.html").touch()
    lane_workflow.publish_site(
        tmp_path, tmp_path, lane, json.dumps(REFS), scope, current_only=current_only
    )
    writer.assert_called_once_with(
        tmp_path, tmp_path, lane, REFS, current_only=current_only
    )
