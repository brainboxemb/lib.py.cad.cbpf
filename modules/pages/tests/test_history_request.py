"""Exercise the trusted history request dispatcher with a fake gh binary."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

WORKFLOW = Path(__file__).resolve().parents[3] / ".github/workflows/merge-policy.yml"


def _jobs() -> dict:
    return yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)["jobs"]


def _job() -> dict:
    return _jobs()["dispatch"]


def test_history_request_retains_owner_only_non_pr_gate():
    job = _job()
    parser = _jobs()["parse-dispatch"]
    assert " ".join(parser["if"].split()) == (
        "!github.event.issue.pull_request && "
        "github.actor == github.repository_owner && "
        "github.event.comment.user.login == github.repository_owner && "
        "(startsWith(github.event.comment.body, '/build ') || "
        "startsWith(github.event.comment.body, '/maintenance ') || "
        "startsWith(github.event.comment.body, '/history '))"
    )
    assert job["permissions"] == {"actions": "write"}
    assert " ".join(job["if"].split()) == (
        "needs.parse-dispatch.result == 'success' && "
        + " ".join(parser["if"].split())
    )
    assert parser["permissions"] == {"contents": "read"}
    assert parser["steps"][0]["with"]["ref"] == "${{ github.sha }}"
    assert parser["steps"][0]["with"]["persist-credentials"] == "false"
    assert all("uses" not in step for step in job["steps"])
    assert job["steps"][0]["env"] == {
        "GH_TOKEN": "${{ github.token }}",
        "WORKFLOW": "${{ needs.parse-dispatch.outputs.workflow }}",
        "REF": "${{ needs.parse-dispatch.outputs.ref }}",
        "INPUTS": "${{ needs.parse-dispatch.outputs.inputs }}",
    }
    workflow = yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)
    assert workflow["on"] == {"issue_comment": {"types": ["created"]}}
    assert workflow["concurrency"]["cancel-in-progress"] == "false"
    group = workflow["concurrency"]["group"]
    assert (
        "github.event.issue.pull_request && github.actor == github.repository_owner"
        in group
    )
    assert "format('forge-merge-caller-{0}', github.repository)" in group
    assert "format('forge-command-{0}', github.event.comment.id)" in group
    assert job["needs"] == "parse-dispatch"
    assert workflow["jobs"]["qualification"]["needs"] == "merge"
    assert not (WORKFLOW.parent / "build-request.yml").exists()


@pytest.fixture
def dispatch(tmp_path):
    """Run the actual dispatcher without network or GitHub credentials."""
    gh = tmp_path / "gh"
    gh.write_text(
        "#!/usr/bin/env python3\n"
        "import json, os, sys\n"
        "with open(os.environ['DISPATCH_LOG'], 'a') as log:\n"
        "    args = sys.argv[1:]\n"
        "    assert args.pop() == '--json'\n"
        "    for key, value in json.load(sys.stdin).items():\n"
        "        args.extend(['-f', f'{key}={value}'])\n"
        "    log.write(json.dumps(args) + '\\n')\n"
    )
    gh.chmod(0o755)
    log = tmp_path / "dispatch.jsonl"
    summary = tmp_path / "summary.txt"

    def run(request):
        event = tmp_path / "event.json"
        event.write_text(
            json.dumps(
                {
                    "action": "created",
                    "comment": {"user": {"login": "example"}, "body": request},
                    "issue": {},
                }
            )
        )
        outputs = tmp_path / "outputs.txt"
        env = {
            **os.environ,
            "GITHUB_EVENT_PATH": str(event),
            "GITHUB_EVENT_NAME": "issue_comment",
            "GITHUB_ACTOR": "example",
            "GITHUB_OUTPUT": str(outputs),
            "PYTHONPATH": str(WORKFLOW.parents[2] / "modules/merge-policy/src"),
            "GITHUB_REPOSITORY": "example/repository",
            "GITHUB_STEP_SUMMARY": str(summary),
            "DISPATCH_LOG": str(log),
            "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
        }
        env.pop("GH_TOKEN", None)
        env.pop("HISTORY_ACTIVE", None)
        result = subprocess.run(
            [sys.executable, "-m", "forge_dev_merge_policy.workflow", "parse-dispatch"],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode:
            assert not outputs.exists()
            assert not log.exists()
            return result, []
        values = dict(line.split("=", 1) for line in outputs.read_text().splitlines())
        env.update({key.upper(): values[key] for key in ("workflow", "ref", "inputs")})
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
            "/build dev all-steps",
            "maintenance.yml",
            ["-f", "operation=qualify", "-f", "step=all"],
        ),
        (
            "/build main all-steps",
            "maintenance.yml",
            ["-f", "operation=qualify", "-f", "step=all"],
        ),
        (
            "/maintenance publish all",
            "maintenance.yml",
            ["-f", "operation=publish", "-f", "step=all"],
        ),
        (
            "/maintenance verify step0115",
            "maintenance.yml",
            ["-f", "operation=verify", "-f", "step=step0115"],
        ),
        (
            "/maintenance contracts all",
            "maintenance.yml",
            ["-f", "operation=contracts"],
        ),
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


def test_history_commands_do_not_require_repository_configuration():
    for name in (
        "merge-policy.yml",
        "pages.yml",
        "history.yml",
        "ci.yml",
    ):
        content = (WORKFLOW.parent / name).read_text()
        assert "CBPF_INDEPENDENT_HISTORY" not in content


def test_maintenance_diagnostics_are_isolated_from_archive_publication():
    workflow = yaml.load(
        (WORKFLOW.parent / "maintenance.yml").read_text(), Loader=yaml.BaseLoader
    )
    assert workflow["permissions"] == {"contents": "read"}
    assert workflow["on"]["pull_request"]["paths"] == [
        ".github/workflows/maintenance.yml"
    ]
    assert workflow["on"]["workflow_dispatch"]["inputs"]["operation"]["options"] == [
        "verify",
        "qualify",
        "publish",
        "contracts",
        "developer-source",
        "developer-native",
    ]
    jobs = workflow["jobs"]
    for name in ("select", "qualify", "publish"):
        assert "github.event_name == 'workflow_dispatch'" in jobs[name]["if"]
    assert jobs["qualify"]["needs"] == "select"
    assert jobs["publish"]["needs"] == "select"
    assert jobs["publish"]["permissions"] == {"actions": "write"}
    for name, operation in (
        ("contracts", "contracts"),
        ("source-route", "developer-source"),
        ("native-case", "developer-native"),
    ):
        job = jobs[name]
        assert job["permissions"] == {"contents": "read"}
        assert job["if"] == (
            "github.event_name == 'pull_request' || "
            "(github.event_name == 'workflow_dispatch' && "
            f"inputs.operation == '{operation}')"
        )
        assert job["steps"][0]["with"]["persist-credentials"] == "false"
        assert "needs" not in job
    assert jobs["contracts"]["steps"][0]["with"]["ref"] == (
        "1d27a6109fb659420ae7bffe3d06c7004fe9c839"
    )
    for retired in (
        "historical-api-maintenance.yml",
        "developer-workflow-pilot.yml",
        "native-reproduction-pilot.yml",
    ):
        assert not (WORKFLOW.parent / retired).exists()
