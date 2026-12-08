"""Exercise the actual Hugo evidence join with isolated synthetic inputs."""

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[3]
SHA = "a" * 40
SOURCE = "tests/test_demo.py"


@pytest.mark.skipif(shutil.which("hugo") is None, reason="Hugo not installed")
@pytest.mark.parametrize("adopted", [False, True])
def test_module_page_exact_and_stale_observations(
    tmp_path: Path, adopted: bool
) -> None:
    """Matching formal and diagnostic cases render; stale or mismapped do not."""
    (tmp_path / "hugo.toml").write_text('baseURL = "https://example.invalid/"\n')
    layouts = tmp_path / "layouts"
    layouts.mkdir()
    (layouts / "page.html").write_text("{{ .Content }}")
    (layouts / "_default").mkdir()
    (layouts / "_default/single.html").write_text("{{ .Content }}")
    for relative in (
        "shortcodes/forge-developer-test-module.html",
        "shortcodes/forge-developer-tests.html",
        "partials/forge/developer-provenance.html",
        "partials/forge/developer-observed.html",
        "partials/forge/developer-case.html",
    ):
        target = layouts / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "site/current/layouts" / relative, target)
    data = {
        "source_sha": SHA,
        "step": "step0102",
        "repository_url": "https://github.com/example/repo",
        "tests": {
            "TEST-DEMO": {
                "source": SOURCE,
                "source_link": "https://example.invalid/test_demo.py",
                "function": "test_formal",
                "line": 12,
                "verifies": ["VER-DEMO"],
                "topics": [],
            }
        },
        "test_modules": {
            "demo": {
                "source": SOURCE,
                "group": "backend",
                "definitions": [
                    _definition("test_formal", "TEST-DEMO", 12),
                    _definition("test_wrong", "TEST-WRONG", 20),
                    _definition("test_diagnostic", None, 25),
                ],
            }
        },
    }
    observed = {
        "source_sha": SHA,
        "source_clean": True,
        "exploratory": False,
        "tests": [
            {
                "id": "TEST-DEMO",
                "source": SOURCE,
                "function": "test_formal",
                "line": 12,
                "cases": [_case("test_formal", "formal")],
            },
            {
                "id": "TEST-WRONG",
                "source": SOURCE,
                "function": "test_wrong",
                "line": 21,
                "cases": [_case("test_wrong", "wrong-line")],
            },
        ],
        "diagnostic_cases": [
            _case("test_diagnostic[a]", "diagnostic-a"),
            _case("test_diagnostic[b]", "diagnostic-b"),
        ],
    }
    execution = "c" * 40 if adopted else SHA
    observed["source_sha"] = execution
    for lane in ("dev", "candidate"):
        developer = {
            **data,
            "accepted_baseline": {
                "step": "step0101",
                "source_sha": "b" * 40,
                "relationship": "historical-only",
                "manifest_link": "https://example.invalid/baseline/manifest.json",
                "verification_link": "https://example.invalid/baseline/verification.json",
                "index_link": "https://example.invalid/baseline/index.json",
            },
        }
        if lane == "dev":
            if adopted:
                developer["accepted_baseline"].update(
                    source_sha=SHA,
                    execution_source_sha=execution,
                    relationship="adopted-source",
                )
            developer["projection_link"] = "https://example.invalid/doc/manifest.json"
            developer["accepted_baseline"]["index_link"] = (
                "https://example.invalid/doc/agent/evidence/index.json"
            )
            developer["accepted_baseline"]["evidence_root_link"] = (
                "https://example.invalid/build/root"
            )
        for kind, value in (
            ("developer", developer),
            (
                "modeling",
                {
                    "source_sha": SHA if lane == "dev" else "b" * 40,
                    **({"execution_source_sha": execution} if adopted else {}),
                    "verification": observed,
                },
            ),
        ):
            target = tmp_path / f"data/forge/{kind}/{lane}.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(value))
        page = tmp_path / f"content/{lane}/test-modules/demo/index.md"
        page.parent.mkdir(parents=True)
        page.write_text(
            "---\ntitle: Demo\n"
            f"developerLane: {lane}\n"
            "moduleID: demo\n---\n\n"
            "{{< forge-developer-test-module >}}\n"
        )
        overview = tmp_path / f"content/{lane}/tests/index.md"
        overview.parent.mkdir(parents=True)
        overview.write_text(
            "---\ntitle: Tests\n"
            f"developerLane: {lane}\n---\n\n"
            "{{< forge-developer-tests >}}\n"
        )
    subprocess.run(["hugo", "--source", str(tmp_path)], check=True)
    public = tmp_path / "public"
    exact = (public / "dev/test-modules/demo/index.html").read_text()
    stale = (public / "candidate/test-modules/demo/index.html").read_text()
    for name in ("formal", "diagnostic-a", "diagnostic-b"):
        assert f"https://example.invalid/trace/{name}.json" in exact
        assert f"https://example.invalid/trace/{name}.json" not in stale
    assert "https://example.invalid/trace/wrong-line.json" not in exact
    assert "No matching observed cases" in stale
    assert "Historical evidence only; not qualification" in stale
    assert "https://example.invalid/baseline/manifest.json" in stale
    assert "https://example.invalid/baseline/index.json" in stale
    assert "https://example.invalid/doc/manifest.json" in exact
    assert "https://example.invalid/doc/agent/evidence/index.json" in exact
    assert "https://example.invalid/build/root" in exact
    assert "not the documentation branch" in exact
    if adopted:
        assert "Adopted qualification; original execution" in exact
        assert execution in exact
        assert "no tests repeated" in exact
    assert "https://example.invalid/build/root" not in stale
    assert "https://example.invalid/doc/manifest.json" not in stale
    exact_overview = (public / "dev/tests/index.html").read_text()
    stale_overview = (public / "candidate/tests/index.html").read_text()
    assert "https://example.invalid/trace/formal.json" in exact_overview
    assert "https://example.invalid/trace/formal.json" not in stale_overview


def _definition(name: str, logical: str | None, line: int) -> dict[str, Any]:
    return {
        "function": name,
        "logical_id": logical,
        "line": line,
        "owner": "backend",
        "scope": "primary",
        "documentation_status": "documented",
    }


def _case(node: str, label: str) -> dict[str, Any]:
    return {
        "nodeid": f"{SOURCE}::{node}",
        "status": "passed",
        "native": True,
        "artifacts": [{"link": f"https://example.invalid/trace/{label}.json"}],
    }
