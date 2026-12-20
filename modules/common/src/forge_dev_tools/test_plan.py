"""Retain the exact source identity and selected checks for a software run."""

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


def event_context() -> tuple[str, dict[str, Any]]:
    """Read the GitHub event used by the product or no-work plan."""
    name = os.environ.get("GITHUB_EVENT_NAME", "local")
    event = {}
    if name == "pull_request":
        event = json.loads(
            Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8")
        )
    return name, event


def write_plan(
    root: Path, source: str, branch: str, selection: dict[str, Any]
) -> dict[str, Any]:
    """Bind one resolved request to the actual Git checkout and run attempt."""
    event_name, event = event_context()
    pr = event.get("pull_request")
    tree = subprocess.check_output(
        ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
    ).strip()
    if pr is not None:
        head = pr["head"]["sha"]
        base = pr["base"]["sha"]
    else:
        head = source
        parents = subprocess.check_output(
            ["git", "rev-list", "--parents", "-n1", "HEAD"], cwd=root, text=True
        ).split()
        base = parents[1] if len(parents) > 1 else None
    run_id = os.environ.get("GITHUB_RUN_ID")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT")
    identity = {
        "schema": 1,
        "repository": os.environ.get("GITHUB_REPOSITORY"),
        "run_id": int(run_id) if run_id is not None else None,
        "run_attempt": int(attempt) if attempt is not None else None,
        "event": event_name,
        "source_sha": source,
        "tree_sha": tree,
        "head_repository": (
            pr["head"]["repo"]["full_name"]
            if pr is not None
            else os.environ.get("GITHUB_REPOSITORY")
        ),
        "head_sha": head,
        "base_sha": base,
        "ref": branch,
        "pr": event.get("number"),
        "draft": bool(pr and pr.get("draft")),
    }
    if set(identity) & set(selection):
        raise ValueError("Selected checks cannot replace source identity")
    plan = {**identity, **selection}
    output = root / "build"
    output.mkdir(exist_ok=True)
    (output / "test-plan.json").write_text(
        json.dumps(plan, indent=2) + "\n", encoding="utf-8"
    )
    return plan


def no_work_plan(root: Path) -> dict[str, Any]:
    """Record a classified documentation-only run without test evidence."""
    event_name, event = event_context()
    pr = event.get("pull_request")
    branch = os.environ.get("GITHUB_HEAD_REF") or os.environ["GITHUB_REF_NAME"]
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    if event_name not in {"pull_request", "push", "workflow_dispatch"}:
        raise ValueError("No-work plan requires a GitHub software event")
    if event_name == "pull_request" and pr is None:
        raise ValueError("Missing PR metadata")
    if event_name != "pull_request" and branch not in {"main", "dev"}:
        raise ValueError("No-work integration requires a permanent lane")
    return write_plan(
        root,
        source,
        branch,
        {
            "steps": {},
            "library_tests": [],
            "strategy": "fail-fast",
            "module_names": [],
            "module_static_names": [],
            "module_mode": "source" if pr and pr.get("draft") else "installed",
            "pages_preview": False,
            "request_source": "ci.yml",
        },
    )


def write_handoff(root: Path) -> None:
    """Expose the exact completed test plan to the separate dispatch job."""
    plan = json.loads((root / "build/test-plan.json").read_text(encoding="utf-8"))
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    if (
        source != plan["source_sha"]
        or plan["run_id"] != int(os.environ["GITHUB_RUN_ID"])
        or plan["run_attempt"] != int(os.environ["GITHUB_RUN_ATTEMPT"])
    ):
        raise ValueError("Handoff plan differs from the tested revision or attempt")
    followup = plan["event"] != "pull_request" and (
        bool(plan["module_names"] or plan["module_static_names"])
        or (plan["ref"] in {"main", "dev"} and plan["module_mode"] == "installed")
    )
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        output.write(f"source={source}\n")
        output.write(f"followup={str(followup).lower()}\n")


def main() -> None:
    """Write the no-work plan or expose the completed plan's handoff."""
    if sys.argv[1:] == ["handoff"]:
        write_handoff(Path.cwd())
    elif not sys.argv[1:]:
        no_work_plan(Path.cwd())
    else:
        raise ValueError("Unknown test plan operation")


if __name__ == "__main__":
    main()
