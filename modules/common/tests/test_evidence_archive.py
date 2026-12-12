"""Keep qualification archive download and extraction limits independent."""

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
