"""Exercise the trusted history request dispatcher with a fake gh binary."""

import json
import os
import subprocess
from pathlib import Path

import pytest
import yaml

WORKFLOW = Path(__file__).resolve().parents[3] / ".github/workflows/build-request.yml"


def _job() -> dict:
    return yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)["jobs"]["dispatch"]


def test_history_request_retains_owner_only_non_pr_gate():
    job = _job()
    assert " ".join(job["if"].split()) == (
        "!github.event.issue.pull_request && "
        "github.event.comment.user.login == github.repository_owner && "
        "(startsWith(github.event.comment.body, '/build ') || "
        "startsWith(github.event.comment.body, '/maintenance ') || "
        "startsWith(github.event.comment.body, '/history '))"
    )
    assert job["permissions"] == {"actions": "write"}
    assert len(job["steps"]) == 1
    assert "uses" not in job["steps"][0]
    assert job["steps"][0]["env"]["REQUEST"] == "${{ github.event.comment.body }}"
    assert job["steps"][0]["env"]["HISTORY_ACTIVE"] == (
        "${{ vars.CBPF_INDEPENDENT_HISTORY }}"
    )


@pytest.fixture
def dispatch(tmp_path):
    """Run the actual dispatcher without network or GitHub credentials."""
    gh = tmp_path / "gh"
    gh.write_text(
        "#!/usr/bin/env python3\n"
        "import json, os, sys\n"
        "with open(os.environ['DISPATCH_LOG'], 'a') as log:\n"
        "    log.write(json.dumps(sys.argv[1:]) + '\\n')\n"
    )
    gh.chmod(0o755)
    log = tmp_path / "dispatch.jsonl"
    summary = tmp_path / "summary.txt"

    def run(request, active="true"):
        env = {
            **os.environ,
            "REQUEST": request,
            "HISTORY_ACTIVE": active,
            "GITHUB_REPOSITORY": "example/repository",
            "GITHUB_STEP_SUMMARY": str(summary),
            "DISPATCH_LOG": str(log),
            "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
        }
        env.pop("GH_TOKEN", None)
        result = subprocess.run(
            ["bash", "-c", _job()["steps"][0]["run"]],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        calls = (
            [json.loads(line) for line in log.read_text().splitlines()]
            if log.exists()
            else []
        )
        return result, calls

    return run


@pytest.mark.parametrize("lane", ["main", "dev"])
@pytest.mark.parametrize("mode", ["bootstrap", "append", "current"])
def test_history_commands_dispatch_exact_trusted_workflow(dispatch, lane, mode):
    request = f"/history {mode} {lane}"
    workflow = "pages.yml" if mode == "current" else "history.yml"
    expected = [
        "workflow",
        "run",
        workflow,
        "--repo",
        "example/repository",
        "--ref",
        "main",
    ]
    if mode != "current":
        expected.extend(["-f", f"mode={mode}"])
    expected.extend(["-f", f"lane={lane}"])
    if mode == "append":
        request += " step0115"
        expected.extend(["-f", "step=step0115"])
    result, calls = dispatch(request)
    assert result.returncode == 0, result.stderr
    assert calls == [expected]


@pytest.mark.parametrize(
    "request_text",
    [
        "/history bootstrap test",
        "/history bootstrap main step0115",
        "/history append dev",
        "/history append dev step115",
        "/history append dev step01150",
        "/history append dev step0115 extra",
        "/history append dev step0115\n/build main qualification",
        "/history append dev step0115; gh workflow run evil.yml",
        "/history bootstrap $(touch injected)",
        "/history current --ref=dev",
        "/history activate",
        "/history  bootstrap main",
        "/history bootstrap main ",
    ],
)
def test_invalid_history_commands_dispatch_nothing(dispatch, request_text):
    result, calls = dispatch(request_text)
    assert result.returncode == 2
    assert calls == []


@pytest.mark.parametrize(
    ("request_text", "workflow", "arguments"),
    [
        ("/build main qualification", "ci.yml", ["-f", "mode=qualification"]),
        (
            "/maintenance verify step0115",
            "maintenance.yml",
            ["-f", "operation=verify", "-f", "step=step0115"],
        ),
        ("/maintenance contracts all", "historical-api-maintenance.yml", []),
    ],
)
def test_existing_request_routes_are_preserved(
    dispatch, request_text, workflow, arguments
):
    result, calls = dispatch(request_text)
    assert result.returncode == 0, result.stderr
    assert calls == [
        [
            "workflow",
            "run",
            workflow,
            "--repo",
            "example/repository",
            "--ref",
            "main",
            *arguments,
        ]
    ]


@pytest.mark.parametrize(
    "request_text", ["/history append dev step0115", "/history current main"]
)
def test_history_commands_fail_closed_until_activation(dispatch, request_text):
    result, calls = dispatch(request_text, active="false")
    assert result.returncode == 2
    assert calls == []


def test_bootstrap_does_not_require_activation(dispatch):
    result, calls = dispatch("/history bootstrap dev", active="false")
    assert result.returncode == 0, result.stderr
    assert len(calls) == 1
    assert calls[0][-4:] == ["-f", "mode=bootstrap", "-f", "lane=dev"]
