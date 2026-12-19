"""Resolve a completed software PR run and request read-only follow-up runs."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlencode

CI_PATH = ".github/workflows/ci.yml"
SIGNAL = "Follow-up enabled"
PAGE_PATHS = (
    "site/", "modules/pages/", "modules/common/", "modules/verification/",
    "modules/documentation/", "modules/archive/", ".github/actions/render-pages/",
)


class NotEligible(ValueError):
    """The parent run is not an eligible current software result."""


def api(repo, path, *, paginate=False):
    command = ["gh", "api", f"repos/{repo}/{path}"]
    if paginate:
        command += ["--paginate", "--slurp"]
    value = json.loads(subprocess.check_output(command, text=True))
    return value


def exact_sha(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{40}", value):
        raise NotEligible("Missing exact source SHA")
    return value


def resolve(repo, parent):
    """Resolve current source from server metadata, never a candidate artifact."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", parent):
        raise NotEligible("Invalid parent run ID and attempt")
    run_id, attempt = map(int, parent.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or run.get("path") != CI_PATH or run.get("event") != "pull_request"
        or run.get("status") != "completed" or run.get("conclusion") != "success"
        or (run.get("head_repository") or {}).get("full_name") != repo
    ):
        raise NotEligible("Parent is not a successful same-repository software run")
    matches = [
        item for item in run.get("pull_requests", [])
        if item.get("base", {}).get("ref") == "dev"
        and item.get("head", {}).get("sha") == run.get("head_sha")
    ]
    if len(matches) != 1:
        raise NotEligible("No unique DEV PR at the parent source")
    record = matches[0]
    number = int(record["number"])
    pr = api(repo, f"pulls/{number}")
    if (
        pr.get("state") != "open" or pr["base"]["ref"] != "dev"
        or (pr["head"].get("repo") or {}).get("full_name") != repo
        or (pr["base"].get("repo") or {}).get("full_name") != repo
        or not re.fullmatch(r"issue/[A-Za-z0-9._/-]+", pr["head"]["ref"])
        or any(pr[side][key] != record[side][key]
               for side in ("base", "head") for key in ("sha", "ref"))
    ):
        raise NotEligible("PR moved, closed or is outside the approved DEV scope")
    query = urlencode({
        "event": "pull_request", "head_sha": run["head_sha"], "per_page": 100,
    })
    pages = api(repo, f"actions/workflows/ci.yml/runs?{query}", paginate=True)
    runs = [
        item for page in pages for item in page["workflow_runs"]
        if item.get("head_sha") == run["head_sha"]
        and any(p.get("number") == number for p in item.get("pull_requests", []))
    ]
    if not runs or max(runs, key=lambda item: item["run_number"])["id"] != run_id:
        raise NotEligible("A newer software run exists")
    job_pages = api(
        repo, f"actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100",
        paginate=True,
    )
    jobs = [
        job for page in job_pages for job in page["jobs"]
        if job.get("name") == "qualify-read-only"
    ]
    if len(jobs) != 1 or jobs[0].get("conclusion") != "success":
        raise NotEligible("Primary software job did not pass")
    if not any(
        step.get("name") == SIGNAL and step.get("conclusion") == "success"
        for step in jobs[0].get("steps", [])
    ):
        raise NotEligible("No follow-up signal: old route or no software changes")
    source = exact_sha(pr.get("merge_commit_sha"))
    base, head = (exact_sha(pr[side]["sha"]) for side in ("base", "head"))
    commit = api(repo, f"git/commits/{source}")
    if [p["sha"] for p in commit["parents"]] != [base, head]:
        raise NotEligible("Test merge parents differ")
    return {
        "source": source, "base_sha": base, "head_sha": head,
        "head_ref": pr["head"]["ref"], "pr": str(number),
        "draft": str(bool(pr["draft"])).lower(), "parent": parent,
    }


def pages_changed(repo, context):
    pages = api(repo, f"pulls/{context['pr']}/files?per_page=100", paginate=True)
    files = [item for page in pages for item in page]
    # The PR files endpoint is limited to 3000; be conservative at its limit.
    if len(files) >= 3000:
        return True
    paths = [
        item[key] for item in files for key in ("filename", "previous_filename")
        if item.get(key)
    ]
    return any(
        path.startswith(PAGE_PATHS) or path == ".github/workflows/pages.yml"
        for path in paths
    )


def dispatch(repo, context):
    """Submit requests without waiting for any follow-up result."""
    inputs = context["parent"]
    ref = context["head_ref"]
    targets = [("ci.yml", "module=all")]
    if pages_changed(repo, context):
        targets.append(("pages.yml", "lane=preview"))
    # Recheck the parent after reading the changed files.
    if resolve(repo, inputs) != context:
        raise NotEligible("PR changed before dispatch")
    for workflow, option in targets:
        subprocess.run(
            [
                "gh", "workflow", "run", workflow, "--repo", repo, "--ref", ref,
                "-f", option, "-f", f"parent_run={inputs}",
            ],
            check=True,
        )
        print(f"Requested {workflow} for parent {inputs}", flush=True)


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    parent = os.environ["PARENT_RUN"]
    command = sys.argv[1]
    if command not in {"dispatch", "context"}:
        raise ValueError("Unknown follow-up operation")
    try:
        context = resolve(repo, parent)
        if command == "dispatch":
            dispatch(repo, context)
            return
    except NotEligible as error:
        if command != "dispatch":
            raise
        print(f"No follow-up: {error}", flush=True)
        return
    # Dispatch branch must still match the approved PR head. Jobs check out the
    # tested merge SHA from these outputs, never a moving branch name.
    if os.environ.get("GITHUB_REF_NAME") != context["head_ref"]:
        raise NotEligible("Follow-up dispatched on the wrong branch")
    if os.environ.get("GITHUB_SHA") != context["head_sha"]:
        raise NotEligible("Follow-up branch moved before checkout")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        for key, value in context.items():
            output.write(f"{key}={value}\n")


if __name__ == "__main__":
    main()
