"""Keep qualification archive download and extraction limits independent."""

import hashlib
import io
import json
import zipfile
from pathlib import Path

import pytest

from forge_dev_tools import evidence_archive


def test_unpacking_has_an_independent_size_limit(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    assert evidence_archive.MAX_BYTES == 100 * 1024 * 1024
    assert evidence_archive.MAX_UNPACKED_BYTES == 256 * 1024 * 1024
    source = "a" * 40
    summary = {"source_sha": source, "mode": "qualification"}
    entries = {
        "summary.json": json.dumps(summary).encode(),
        "step0001/manifest.json": json.dumps({"source_sha": source}).encode(),
        "step0001/tests/unit.xml": b"<testsuite/>" * 1000,
    }
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as bundle:
        for name, data in entries.items():
            bundle.writestr(name, data)
    archive = buffer.getvalue()
    unpacked = sum(map(len, entries.values()))
    assert len(archive) < unpacked
    monkeypatch.setattr(evidence_archive, "MAX_BYTES", len(archive))
    monkeypatch.setattr(evidence_archive, "MAX_UNPACKED_BYTES", unpacked)
    output = tmp_path / "accepted"
    evidence_archive.extract_evidence(archive, output, source)
    for name, data in entries.items():
        assert (output / name).read_bytes() == data

    monkeypatch.setattr(evidence_archive, "MAX_UNPACKED_BYTES", unpacked - 1)
    rejected = tmp_path / "rejected"
    with pytest.raises(ValueError, match="PR evidence exceeds unpacked size limit"):
        evidence_archive.extract_evidence(archive, rejected, source)
    assert not rejected.exists()


def test_bounded_json_report_rejects_extra_files_and_wrong_digest():
    def archive_for(entries):
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w") as bundle:
            for name, value in entries.items():
                bundle.writestr(name, value)
        archive = output.getvalue()
        artifact = {
            "size_in_bytes": len(archive),
            "digest": "sha256:" + hashlib.sha256(archive).hexdigest(),
        }
        return artifact, archive

    artifact, archive = archive_for({"test-plan.json": '{"schema": 1}'})
    assert evidence_archive.read_json_artifact(
        artifact, archive, "test-plan.json", max_bytes=1024
    ) == {"schema": 1}
    with pytest.raises(ValueError, match="digest differs"):
        evidence_archive.read_json_artifact(
            {**artifact, "digest": "sha256:" + "0" * 64},
            archive,
            "test-plan.json",
            max_bytes=1024,
        )
    artifact, archive = archive_for(
        {"test-plan.json": "{}", "../unexpected": "content"}
    )
    with pytest.raises(ValueError, match="Unexpected report artifact"):
        evidence_archive.read_json_artifact(
            artifact, archive, "test-plan.json", max_bytes=1024
        )


def test_publication_extraction_keeps_adopted_execution_bytes(tmp_path):
    source, execution = "a" * 40, "b" * 40
    entries = {
        "summary.json": json.dumps({"source_sha": execution, "mode": "qualification"}),
        "step0001/manifest.json": json.dumps({"source_sha": execution}),
        "step0001/adoption.json": json.dumps(
            {
                "binding": {"source_sha": execution, "accepted_sha": source},
                "validation": {
                    "execution_source_sha": execution,
                    "accepted_source_sha": source,
                },
            }
        ),
    }
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as bundle:
        for name, value in entries.items():
            bundle.writestr(name, value)
    archive = buffer.getvalue()
    output = tmp_path / "accepted"
    with pytest.raises(evidence_archive.StaleEvidence):
        evidence_archive.extract_evidence(archive, output, source)
    with pytest.raises(evidence_archive.StaleEvidence):
        evidence_archive.extract_evidence(archive, output, "c" * 40, publication=True)
    assert not output.exists()
    evidence_archive.extract_evidence(archive, output, source, publication=True)
    for name, value in entries.items():
        assert (output / name).read_text() == value
    with pytest.raises(ValueError, match="destination must be empty"):
        evidence_archive.extract_evidence(archive, output, source, publication=True)


def test_fork_artifact_exception_is_only_for_exact_pr_plan():
    run = {
        "id": 123,
        "event": "pull_request",
        "repository": {"id": 7},
        "head_repository": {"id": 8},
        "head_branch": "issue/7",
        "head_sha": "a" * 40,
    }
    artifact = {
        "id": 99,
        "name": "test-plan-a1",
        "expired": False,
        "size_in_bytes": 100,
        "digest": "sha256:" + "f" * 64,
        "workflow_run": {
            "id": 123,
            "repository_id": 7,
            "head_repository_id": 8,
            "head_branch": "issue/7",
            "head_sha": "a" * 40,
        },
    }
    with pytest.raises(ValueError, match="provenance"):
        evidence_archive.run_artifact([artifact], run, "test-plan-a1", max_bytes=1024)
    assert (
        evidence_archive.run_artifact(
            [artifact], run, "test-plan-a1", max_bytes=1024, allow_fork_plan=True
        )
        == artifact
    )
    for change in (
        {"event": "push"},
        {"head_repository": {"id": 9}},
    ):
        with pytest.raises(ValueError, match="provenance"):
            evidence_archive.run_artifact(
                [artifact],
                {**run, **change},
                "test-plan-a1",
                max_bytes=1024,
                allow_fork_plan=True,
            )
    with pytest.raises(ValueError, match="provenance"):
        evidence_archive.run_artifact(
            [{**artifact, "name": "step-evidence"}],
            run,
            "step-evidence",
            max_bytes=1024,
            allow_fork_plan=True,
        )
