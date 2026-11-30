import json
from pathlib import Path

from forge_dev_tools.pages.generator import SiteGenerator
from forge_dev_tools.pages.git_source import GitSource
from forge_dev_tools.pages.test_reports import TestReport as JUnitReport
from forge_dev_tools.pages.test_reports import coverage_percent


def test_junit_totals() -> None:
    report = JUnitReport.parse(
        '<testsuites><testsuite tests="4" failures="1" errors="1" skipped="1" time="1.5">'
        '<testcase classname="a" name="success" time="0.1"/>'
        '<testcase name="fail"><failure>actual failure</failure></testcase>'
        '<testcase name="error"><error>setup error</error></testcase>'
        '<testcase name="skip"><skipped message="not configured"/></testcase>'
        "</testsuite></testsuites>"
    )
    assert report.passed == 1
    assert report.failures == report.errors == report.skipped == 1
    assert report.seconds == 1.5
    assert [case.status for case in report.cases] == [
        "passed",
        "failed",
        "error",
        "skipped",
    ]
    assert report.cases[1].detail == "actual failure"


def test_coverage() -> None:
    assert coverage_percent('<coverage line-rate="0.925"/>') == "92.5%"
    assert coverage_percent("<coverage/>") == "Unavailable"


def test_step_model_results_image_first(tmp_path: Path, monkeypatch) -> None:
    step = "step0005"
    source = "a" * 40
    build = "b" * 40
    prefix = f"{step}/examples/"
    models = {
        f"{prefix}model.py": "from forge import Box\nmodel = Box(1, 2, 3)",
        f"{prefix}join/model.py": "model = a + b",
        f"{prefix}unsupported_sphere/model.py": "from forge import Sphere",
        f"{step}/README.md": "# Step",
    }
    manifest = {
        "source_sha": source,
        "result": "passed",
        "gates": {"backend": "passed"},
    }
    artifacts = {
        f"{step}/manifest.json": json.dumps(manifest),
        f"{prefix}single_box/ir.json": "{}",
        f"{prefix}single_box/preview.png": "",
        f"{prefix}join/preview.png": "",
        f"{prefix}join/model.sc": "",
        f"{prefix}join/verification.json": json.dumps(
            {"result": "passed", "observed": {"volume_mm3": 3700, "body_count": 1}}
        ),
        f"{prefix}join/session.md": "native session",
        f"{prefix}stub_join/execution.json": "{}",
        f"{prefix}unsupported_sphere/diagnostic.json": "{}",
    }
    reader = GitSource(tmp_path)
    monkeypatch.setattr(reader, "revision", lambda ref: ref)
    monkeypatch.setattr(reader, "files", lambda ref: list(models))
    monkeypatch.setattr(
        reader,
        "read",
        lambda ref, path: (models if ref == source else artifacts)[path],
    )
    generator = SiteGenerator(reader, "owner/repo")
    generator._step(step, source, build, set(models), set(artifacts), tmp_path)
    page = (tmp_path / "steps" / step / "_index.md").read_text(encoding="utf-8")
    assert page.index("## Model results") < page.index("## Qualification checks")
    assert page.index("### Single box") < page.index("### Join")
    assert page.index("### Join") < page.index("### Unsupported sphere")
    assert page.count("### Join") == 1
    assert "### Stub join" not in page
    assert "### [examples/" not in page
    preview = (
        f"https://raw.githubusercontent.com/owner/repo/{build}/{prefix}join/preview.png"
    )
    assert f"[![Join — native preview]({preview})]({preview})" in page
    assert page.index(preview) < page.index("Geometry verification: **passed**")
    assert "Volume: 3700 mm³. Bodies: 1." in page
    assert (
        f"[Model source](https://github.com/owner/repo/blob/{source}/{prefix}join/model.py)"
        in page
    )
    assert (
        f"[Simulated execution](https://github.com/owner/repo/blob/{build}/{prefix}stub_join/execution.json)"
        in page
    )
    assert page.count(" — native preview]") == 2
    assert "[Diagnostic]" in page
    assert "## Raw evidence" in page


def test_candidate_model_results_use_candidate_evidence(tmp_path: Path) -> None:
    generator = SiteGenerator(GitSource(tmp_path), "owner/repo")
    build = "b" * 40
    evidence = {"step0005/examples/join/preview.png"}
    text = "\n".join(generator._model_results("step0005", None, set(), build, evidence))
    assert f"/{build}/step0005/examples/join/preview.png" in text
    assert "[Model source]" not in text
