"""Trusted renderer consumes data only, independent of the active CAD package."""

import json
from pathlib import Path

from forge_dev_tools.pages.generator import SiteGenerator, _modeling_pages
from forge_dev_tools.pages.git_source import GitSource

STEP = "step0087"
SOURCE = "a" * 40
BUILD = "b" * 40


def test_exact_candidate_evidence_renders_combined_page_and_matrix(
    tmp_path: Path, monkeypatch
) -> None:
    artifacts = _artifacts()
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "read", lambda ref, path: artifacts[path])
    generator = SiteGenerator(reader, "owner/repo")
    data = generator._modeling_data(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    _modeling_pages(tmp_path, data)
    page = (tmp_path / "specifications/features/shell/index.md").read_text(
        encoding="utf-8"
    )
    assert page.index("Functional specification") < page.index("API definition")
    assert page.index("API definition") < page.index("Backend specification")
    assert "shell(thickness, *, open=Faces.TOP)" in page
    assert "Faces.INNER_BOTTOM" in page
    assert "BKS-SC-SHELL" in page
    assert "TEST-SHELL" in page
    assert f"/blob/{SOURCE}/tests/test_shell.py#L12" in page
    assert f"/blob/{BUILD}/{STEP}/tests/backend.xml" in page
    assert "Evidence: **Unmapped**." in page
    matrix = (tmp_path / "specifications/verification-matrix/index.md").read_text(
        encoding="utf-8"
    )
    assert "#ver-shell" in matrix
    assert "| 1 | passed: 1 |" in matrix
    assert "| Unmapped | — |" in matrix
    api = (tmp_path / "api/_index.md").read_text(encoding="utf-8")
    assert "SPEC-SHELL" not in api
    assert "TEST-SHELL" not in api


def test_missing_old_evidence_and_stale_results_do_not_appear_as_passed(
    tmp_path: Path, monkeypatch
) -> None:
    artifacts = _artifacts()
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "read", lambda ref, path: artifacts[path])
    generator = SiteGenerator(reader, "owner/repo")
    report_path = f"{STEP}/tests/verification.json"
    report = json.loads(artifacts[report_path])
    report["source_sha"] = "c" * 40
    artifacts[report_path] = json.dumps(report)
    data = generator._modeling_data(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    assert "verification" not in data
    _modeling_pages(tmp_path, data)
    page = (tmp_path / "specifications/features/shell/index.md").read_text()
    assert "Stale or incompatible test evidence" in page
    assert "Evidence: **Mapping unavailable**." in page
    assert "TEST-SHELL" not in page
    del artifacts[f"{STEP}/docs/specifications.json"]
    data = generator._modeling_data(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    assert "specifications" not in data
    old = tmp_path / "old"
    _modeling_pages(old, data)
    assert (old / "api/_index.md").is_file()
    assert not (old / "specifications").exists()


def _artifacts() -> dict[str, str]:
    header = {"schema": 1, "step": STEP}
    modeling = {
        **header,
        "operations": [
            {
                "id": "features.shell",
                "name": "shell",
                "categories": [{"id": "features", "title": "Features"}],
                "description": "Inward wall.",
                "syntax": "shell(thickness, *, open=Faces.TOP)",
                "parameters": [
                    {"name": "open", "type": "Faces", "description": "Opening."}
                ],
                "returns": "Shape",
                "return_description": "Shelled body.",
                "examples": [{"name": "Shell", "code": "body.shell(2)"}],
                "support": {"Frontend": "available"},
                "evidence": {},
            }
        ],
        "geometry_types": [
            {
                "concept": "geometry.faces",
                "name": "Faces",
                "value_type": "enum",
                "description": "Exact face selector.",
                "members": [],
                "values": [{"name": "INNER_BOTTOM", "value": "inner_bottom"}],
                "usage": [],
            }
        ],
    }
    specs = {
        **header,
        "families": [
            {
                "key": "features/shell",
                "title": "Shell",
                "api": ["features.shell", "geometry.faces"],
                "specifications": [
                    {"id": "SPEC-SHELL", "statement": "One closed material body."}
                ],
            }
        ],
        "backends": [
            {
                "id": "BKS-SC-SHELL",
                "backend": "solidcraft",
                "realizes": ["SPEC-SHELL"],
                "statement": "Execute native shell.",
            }
        ],
        "verifications": [
            {
                "id": "VER-SHELL",
                "verifies": ["BKS-SC-SHELL"],
                "owner": "integration.forge",
                "method": "Measure body.",
                "criteria": ["One closed body."],
            },
            {
                "id": "VER-UNMAPPED",
                "verifies": ["SPEC-SHELL"],
                "owner": "integration.forge",
                "method": "Check separate behavior.",
                "criteria": ["Explicit proof."],
            },
        ],
    }
    report = {
        **header,
        "source_sha": SOURCE,
        "source_clean": True,
        "exploratory": False,
        "tests": [
            {
                "id": "TEST-SHELL",
                "source": "tests/test_shell.py",
                "line": 12,
                "verifies": ["VER-SHELL"],
                "cases": [
                    {
                        "nodeid": "tests/test_shell.py::test_shell",
                        "status": "passed",
                        "report": "tests/backend.xml",
                    }
                ],
            }
        ],
    }
    return {
        f"{STEP}/manifest.json": json.dumps({"source_sha": SOURCE, "result": "passed"}),
        f"{STEP}/docs/modeling.json": json.dumps(modeling),
        f"{STEP}/docs/specifications.json": json.dumps(specs),
        f"{STEP}/tests/verification.json": json.dumps(report),
        f"{STEP}/tests/backend.xml": "<testsuite/>",
    }
