"""Trusted renderer consumes data only, independent of the active CAD package."""

import json
import subprocess
from pathlib import Path

from forge_dev_tools.pages.content.api_pages import write_modeling_pages
from forge_dev_tools.pages.content.generator import SiteGenerator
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
    data = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    assert not write_modeling_pages(tmp_path, data)
    assert not (tmp_path / "modeling-guide").exists()
    page = (tmp_path / "specifications/features/shell/index.md").read_text(
        encoding="utf-8"
    )
    assert page.index("## Expected behavior") < page.index("API definition")
    assert page.index("API definition") < page.index("Backend specification")
    assert "shell(thickness, *, open=Faces.TOP)" in page
    assert "Faces.INNER_BOTTOM" in page
    assert "BKS-SC-SHELL" in page
    assert "TEST-SHELL" in page
    assert f"/blob/{SOURCE}/tests/test_shell.py#L12" in page
    assert f"/blob/{BUILD}/{STEP}/tests/backend.xml" in page
    assert "Evidence: **Unmapped**." in page
    assert "2 verification obligations" in page
    assert 'forge-record "ver-shell" "Measure the resulting body"' in page
    assert '"Forge native" "ok" "1 passed"' in page
    assert 'forge-record "ver-unmapped" "Unmapped"' in page
    assert '"Forge native" "unknown" "Unmapped"' in page
    assert "\n# Shell\n" not in page
    assert "### Measure the resulting body" not in page
    assert "API definition — signatures, parameters and examples" in page
    assert page.index("## Shell") < page.index("## Expected behavior")
    assert "[`BKS-SC-SHELL`](#bks-sc-shell)" in page
    assert "#### solidcraft · Shell {#bks-sc-shell}" in page
    matrix = (tmp_path / "specifications/verification-matrix/index.md").read_text(
        encoding="utf-8"
    )
    assert f"Qualified source: `{SOURCE}`" in matrix
    assert "Candidate — passed; not an accepted release" in matrix
    assert "#ver-shell" in matrix
    assert "| 1 | passed: 1 |" in matrix
    assert "| Unmapped | — |" in matrix
    api = (tmp_path / "api/_index.md").read_text(encoding="utf-8")
    assert "SPEC-SHELL" not in api
    assert "TEST-SHELL" not in api


def test_compact_history_links_to_exact_definitions_and_examples(
    tmp_path: Path, monkeypatch
) -> None:
    artifacts = _artifacts()
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "read", lambda ref, path: artifacts[path])
    generator = SiteGenerator(reader, "owner/repo")
    data = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    full = tmp_path / "full"
    compact = tmp_path / "compact"
    write_modeling_pages(full, data)
    write_modeling_pages(compact, data, compact_history_index=True)
    spec = "specifications/features/shell/index.md"
    original = (full / spec).read_text()
    reduced = (compact / spec).read_text()
    assert "API definition — signatures, parameters and examples" in reduced
    assert "#### shell {#features-shell}" in reduced
    assert "[Read operation details](../../../api/features/#features-shell)" in reduced
    assert "BKS-SC-SHELL" in reduced and "TEST-SHELL" in reduced
    assert f"/blob/{SOURCE}/tests/test_shell.py#L12" in reduced
    assert len(reduced) < len(original)
    detail = (compact / "api/features/_index.md").read_text()
    assert "shell(thickness, *, open=Faces.TOP)" in detail
    assert "{#features-shell}" in detail
    geometry = (compact / "api/geometry/faces/index.md").read_text()
    assert "Faces.INNER_BOTTOM" in geometry
    assert "#### Faces {#geometry-faces}" in reduced
    assert "../../../api/geometry/faces/#geometry-faces" in reduced
    cheatsheet = (compact / "cheatsheet/index.md").read_text()
    assert "## Examples" in cheatsheet
    assert "../api/features/#features-shell" in cheatsheet
    assert "```python" not in cheatsheet
    assert "body.shell(2)" in detail
    assert "```python" in (full / "cheatsheet/index.md").read_text()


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
    data = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    assert "verification" not in data
    write_modeling_pages(tmp_path, data)
    page = (tmp_path / "specifications/features/shell/index.md").read_text()
    assert "Stale or incompatible test evidence" in page
    assert "Evidence: **Mapping unavailable**." in page
    assert "TEST-SHELL" not in page
    matrix = (tmp_path / "specifications/verification-matrix/index.md").read_text()
    assert "Stale or incompatible test evidence" in matrix
    assert "passed: 1" not in matrix
    del artifacts[f"{STEP}/docs/specifications.json"]
    data = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert data is not None
    assert "specifications" not in data
    old = tmp_path / "old"
    write_modeling_pages(old, data)
    assert (old / "api/_index.md").is_file()
    assert not (old / "specifications").exists()


def test_matrix_identifies_retained_stale_source(tmp_path: Path, monkeypatch) -> None:
    artifacts = _artifacts()
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "read", lambda ref, path: artifacts[path])
    monkeypatch.setattr(reader, "revision", lambda ref: ref)
    generator = SiteGenerator(reader, "owner/repo")
    monkeypatch.setattr(generator._inputs, "matches_step", lambda *args: False)
    data = generator._modeling.read(BUILD, STEP, set(artifacts), head="d" * 40)
    assert data is not None
    write_modeling_pages(tmp_path, data)
    matrix = (tmp_path / "specifications/verification-matrix/index.md").read_text()
    assert f"Qualified source: `{SOURCE}`" in matrix
    assert "Qualification: **passed (stale)**" in matrix
    assert "| 1 | passed: 1 |" in matrix


def test_specification_input_changes_mark_evidence_stale(tmp_path: Path) -> None:
    subprocess.run(["git", "init", "-b", "main", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "config", "user.name", "Test"], check=True
    )
    subprocess.run(
        ["git", "-C", str(tmp_path), "config", "user.email", "test@example.invalid"],
        check=True,
    )
    reader = GitSource(tmp_path)
    generator = SiteGenerator(reader, "owner/repo")

    def commit(message: str) -> str:
        subprocess.run(["git", "add", "."], cwd=tmp_path, check=True)
        subprocess.run(["git", "commit", "-m", message], cwd=tmp_path, check=True)
        revision = reader.revision("HEAD")
        assert revision is not None
        return revision

    (tmp_path / "step.txt").write_text(STEP + "\n", encoding="utf-8")
    inputs = [
        tmp_path / "docs/specifications/family.yml",
        tmp_path / "docs/verification/family.yml",
    ]
    for path in inputs:
        path.parent.mkdir(parents=True)
        path.write_text("initial: true\n", encoding="utf-8")
    qualified = commit("qualified")
    (tmp_path / "plan.md").write_text("ordinary planning notes", encoding="utf-8")
    planning = commit("planning")
    assert generator._inputs.matches_step(STEP, qualified, planning, False)
    for path in inputs:
        path.write_text("initial: false\n", encoding="utf-8")
        changed = commit("changed contract")
        assert not generator._inputs.matches_step(STEP, qualified, changed, False)
        path.write_text("initial: true\n", encoding="utf-8")
        restored = commit("restored contract")
        assert generator._inputs.matches_step(STEP, qualified, restored, False)


def test_current_catalog_reuses_exact_root_model_reports(
    tmp_path: Path, monkeypatch
) -> None:
    artifacts = _artifacts()
    path = f"{STEP}/docs/modeling.json"
    modeling = json.loads(artifacts[path])
    modeling["operations"][0]["examples"][0]["file"] = "examples/model.py"
    modeling["operations"][0]["examples"][0].setdefault("expected", {})["drawings"] = [
        {"name": "SamplePlate"},
        {"name": "MissingDrawing"},
    ]
    artifacts[path] = json.dumps(modeling)
    prefix = f"{STEP}/examples/single_box/"
    artifacts[f"{STEP}/docs/api.json"] = json.dumps(
        {
            "schema": 1,
            "step": STEP,
            "symbols": [
                {
                    "example": "examples/model.py",
                    "ir_evidence": "../examples/single_box/ir.json",
                }
            ],
        }
    )
    geometry = {"result": "passed", "observed": {"volume_mm3": 6}}
    artifacts[prefix + "verification.json"] = json.dumps(geometry)
    artifacts[prefix + "session.json"] = "{}"
    artifacts[prefix + "preview.png"] = ""
    artifacts[prefix + "model.sc"] = ""
    artifacts[prefix + "SamplePlate.png"] = ""
    artifacts[prefix + "SamplePlate.pdf"] = ""
    artifacts[prefix + "Unrelated.png"] = ""
    artifacts["docs/dhf/requirements/README.md"] = (
        "| REQ-001 | Public CAD API | S1 | Run without backend. |\n"
    )
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "read", lambda ref, path: artifacts[path])
    monkeypatch.setattr(reader, "revision", lambda ref: ref)
    monkeypatch.setattr(
        reader,
        "files",
        lambda ref: ["examples/model.py", "docs/dhf/requirements/README.md"],
    )
    generator = SiteGenerator(reader, "owner/repo")
    data = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True, catalog=True
    )
    assert data is not None
    example = data["operations"][0]["examples"][0]
    assert example["geometry_verification"] == geometry
    assert example["artifacts"]["Native session trace"].endswith(
        prefix + "session.json"
    )
    assert example["preview"].endswith(prefix + "preview.png")
    assert len(example["drawing_exports"]) == 1
    drawing = example["drawing_exports"][0]
    assert drawing["name"] == "SamplePlate"
    assert drawing["png"].endswith(prefix + "SamplePlate.png")
    assert drawing["pdf"].endswith(prefix + "SamplePlate.pdf")
    assert "json" not in drawing
    assert example["source_link"].endswith(f"{SOURCE}/examples/model.py")
    assert data["requirements_source"].endswith("docs/dhf/requirements/README.md")
    assert data["requirements"]["REQ-001"] == {
        "title": "Public CAD API",
        "first_proof": "S1",
        "criterion": "Run without backend.",
    }
    write_modeling_pages(
        tmp_path,
        data,
        native_specifications=True,
        compact_reference=True,
        example_lane="dev",
    )
    api = (tmp_path / "api/features/_index.md").read_text()
    link = '{{< forge-example-link "dev" "examples/model.py" >}}'
    examples = api.index('{{< forge-details "Complete examples" >}}')
    end = api.index("{{< /forge-details >}}", examples)
    support = api.index('{{< forge-details "Support and verification" >}}')
    assert end < api.index(link) < support
    historical = generator._modeling.read(
        BUILD, STEP, set(artifacts), head=None, candidate=True
    )
    assert historical is not None
    old = historical["operations"][0]["examples"][0]
    assert "geometry_verification" not in old
    assert "Native session trace" not in old.get("artifacts", {})
    assert "preview" not in old
    assert "drawing_exports" not in old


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
                "title": "Measure the resulting body",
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
