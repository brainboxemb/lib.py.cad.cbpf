"""Resolve a completed software PR run and request read-only follow-up runs."""

import base64
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlencode

CI_PATH = ".github/workflows/ci.yml"
SIGNAL = "Follow-up enabled"
RESOLVED_SIGNAL = "Resolved follow-up enabled"
MODULE_PATH = ".github/workflows/module-tests.yml"
DISPATCH_JOB = "dispatch-next"
# MAIN binds the first installation to one reviewed workflow definition.
BOOTSTRAP_PACKAGE_REF = "issue/1140-ci-workflow-separation"
BOOTSTRAP_PACKAGE_BLOB = "b2a2207de169f84955dacb0dce79cca05424195e"
ALLOWED_WORKFLOWS = frozenset({
    "ci.yml", "pages.yml", "module-tests.yml", "publish-results.yml", "publish-agent.yml",
})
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


def successful_run(run, *, allow_handoff=False):
    """Distinguish a completed run from a producer still sending its notification."""
    return (
        run.get("status") == "completed" and run.get("conclusion") == "success"
    ) or (
        allow_handoff and run.get("status") == "in_progress"
        and run.get("conclusion") is None
    )


def test_jobs(run, jobs, names, *, allow_handoff=False):
    """Check the exact test graph; only the dispatch job may still be running."""
    tests = [job for job in jobs if job.get("name") != DISPATCH_JOB]
    dispatch = [job for job in jobs if job.get("name") == DISPATCH_JOB]
    if len(tests) != len(names) or {job.get("name") for job in tests} != names:
        raise NotEligible("Expected exact successful test job set")
    if len(dispatch) > 1:
        raise NotEligible("Unexpected dispatch job count")
    if run.get("status") != "completed" and (not allow_handoff or not dispatch):
        raise NotEligible("No active dispatch handoff")
    for job in dispatch:
        if job.get("run_id") != run["id"] or job.get("run_attempt") != run["run_attempt"]:
            raise NotEligible("Dispatch job identity differs")
        status, conclusion = job.get("status"), job.get("conclusion")
        if status == "completed" and conclusion in {"success", "skipped"}:
            if run.get("status") != "completed" and conclusion == "skipped":
                raise NotEligible("Skipped dispatch cannot notify")
        elif not (allow_handoff and status in {"queued", "in_progress"} and conclusion is None):
            raise NotEligible("Dispatch job is not successful or active")
    if any(
        job.get("run_id") != run["id"] or job.get("run_attempt") != run["run_attempt"]
        or job.get("status") != "completed" or job.get("conclusion") != "success"
        for job in tests
    ):
        raise NotEligible("Expected exact successful test job set")
    return tests


def software_route(repo, run, *, allow_handoff=False):
    """Read the exact attempt and distinguish the legacy and new contracts."""
    pages = api(
        repo, f"actions/runs/{run['id']}/attempts/{run['run_attempt']}/jobs?per_page=100",
        paginate=True,
    )
    jobs = [job for page in pages for job in page["jobs"]]
    primary = [job for job in jobs if job.get("name") == "qualify-read-only"]
    if len(primary) != 1 or primary[0].get("conclusion") != "success":
        return None
    signals = {
        step.get("name") for step in primary[0].get("steps", [])
        if step.get("conclusion") == "success"
    }
    if RESOLVED_SIGNAL in signals:
        if SIGNAL in signals:
            raise NotEligible("Mixed software workflow contracts")
        test_jobs(run, jobs, {"qualify-read-only"}, allow_handoff=allow_handoff)
        return "resolved"
    if SIGNAL in signals:
        return "legacy"
    return None


def successful_software_job(repo, run, *, allow_handoff=False):
    """Require the exact successful software job and an explicit route."""
    route = software_route(repo, run, allow_handoff=allow_handoff)
    if route is None:
        raise NotEligible("No follow-up signal: old route or no software changes")
    return route


def fork_run_matches(repo, pr, run, *, current_base=True):
    """Match the authenticated fork head, with an optional service PR record."""
    head = pr["head"]
    origin = head.get("repo") or {}
    recorded = run.get("pull_requests", [])
    return (
        run.get("event") == "pull_request"
        and run.get("path") == CI_PATH
        and (run.get("repository") or {}).get("full_name") == repo
        and type(origin.get("id")) is int
        and origin["id"] > 0
        and (run.get("head_repository") or {}).get("id") == origin["id"]
        and (run.get("head_repository") or {}).get("full_name") == origin.get("full_name")
        and run.get("head_branch") == head["ref"]
        and run.get("head_sha") == head["sha"]
        and isinstance(recorded, list)
        and (
            not recorded or any(
                item.get("number") == pr["number"]
                and all(
                    item.get(side, {}).get(key) == pr[side][key]
                    for side in ("base", "head") for key in ("sha", "ref")
                    if current_base or side == "head"
                )
                for item in recorded
            )
        )
    )


def unique_fork_pr(repo, run):
    """Resolve a unique open fork PR even if the run has no PR association."""
    origin = run.get("head_repository") or {}
    name, branch = origin.get("full_name"), run.get("head_branch")
    if (
        not isinstance(name, str) or name == repo
        or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name)
        or type(origin.get("id")) is not int or origin["id"] < 1
        or type((run.get("repository") or {}).get("id")) is not int
        or run["repository"]["id"] < 1
        or not isinstance(branch, str) or not re.fullmatch(r"[A-Za-z0-9._/-]+", branch)
    ):
        raise NotEligible("Invalid fork source identity")
    exact_sha(run.get("head_sha"))
    query = urlencode({
        "state": "open", "head": f"{name.split('/')[0]}:{branch}", "per_page": 100,
    })
    pages = api(repo, f"pulls?{query}", paginate=True)
    candidates = [
        pr for page in pages for pr in page
        if pr.get("state") == "open"
        and (pr.get("head", {}).get("repo") or {}).get("id") == origin["id"]
        and (pr.get("head", {}).get("repo") or {}).get("full_name") == name
        and pr["head"].get("ref") == branch
        and pr["head"].get("sha") == run["head_sha"]
        and pr.get("base", {}).get("ref") in {"main", "dev"}
        and (pr["base"].get("repo") or {}).get("full_name") == repo
        and (pr["base"].get("repo") or {}).get("id") == (run.get("repository") or {}).get("id")
        and type(pr.get("number")) is int and pr["number"] > 0
    ]
    if len(candidates) != 1 or not fork_run_matches(repo, candidates[0], run):
        raise NotEligible("No unique current fork PR at the software source")
    return candidates[0]


def resolve(repo, parent, *, allow_fork=False):
    """Resolve current source from server metadata, never a candidate artifact."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", parent):
        raise NotEligible("Invalid parent run ID and attempt")
    run_id, attempt = map(int, parent.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    foreign = (run.get("head_repository") or {}).get("full_name") != repo
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or run.get("path") != CI_PATH or run.get("event") != "pull_request"
        or run.get("status") != "completed" or run.get("conclusion") != "success"
        or (run.get("repository") or {}).get("full_name") != repo
        or (foreign and not allow_fork)
    ):
        raise NotEligible("Parent is not an eligible successful software PR run")
    if foreign:
        pr = unique_fork_pr(repo, run)
        number = pr["number"]
    else:
        matches = [
            item for item in run.get("pull_requests", [])
            if item.get("base", {}).get("ref") in {"main", "dev"}
            and item.get("head", {}).get("sha") == run.get("head_sha")
        ]
        if len(matches) != 1:
            raise NotEligible("No unique supported PR at the parent source")
        record = matches[0]
        number = int(record["number"])
        pr = api(repo, f"pulls/{number}")
        if (
            pr.get("state") != "open" or pr["base"]["ref"] not in {"main", "dev"}
            or (pr["head"].get("repo") or {}).get("full_name") != repo
            or (pr["base"].get("repo") or {}).get("full_name") != repo
            or not re.fullmatch(r"[A-Za-z0-9._/-]+", pr["head"]["ref"])
            or any(pr[side][key] != record[side][key]
                   for side in ("base", "head") for key in ("sha", "ref"))
        ):
            raise NotEligible("PR moved, closed or is outside the approved repository scope")
    query = urlencode({
        "event": "pull_request", "head_sha": run["head_sha"], "per_page": 100,
    })
    pages = api(repo, f"actions/workflows/ci.yml/runs?{query}", paginate=True)
    runs = [
        item for page in pages for item in page["workflow_runs"]
        if (
            fork_run_matches(repo, pr, item, current_base=False) if foreign else (
                item.get("head_sha") == run["head_sha"]
                and any(p.get("number") == number for p in item.get("pull_requests", []))
            )
        )
    ]
    if not runs or max(runs, key=lambda item: item["run_number"])["id"] != run_id:
        raise NotEligible("A newer software run exists")
    route = successful_software_job(repo, run)
    if route == "legacy" and (
        foreign or pr["base"]["ref"] != "dev" or not pr["head"]["ref"].startswith("issue/")
    ):
        raise NotEligible("Legacy follow-up is restricted to internal DEV issue PRs")
    source = exact_sha(pr.get("merge_commit_sha"))
    base, head = (exact_sha(pr[side]["sha"]) for side in ("base", "head"))
    commit = api(repo, f"git/commits/{source}")
    if [p["sha"] for p in commit["parents"]] != [base, head]:
        raise NotEligible("Test merge parents differ")
    return {
        "source": source, "base_sha": base, "head_sha": head,
        "head_ref": pr["head"]["ref"], "pr": str(number), "base_ref": pr["base"]["ref"],
        "draft": str(bool(pr["draft"])).lower(), "parent": parent, "route": route,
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


def plan_digest(plan):
    """Return a stable digest of the resolved plan, not a workflow result."""
    from forge_dev_tools.evidence_archive import plan_digest as digest

    return digest(plan)


def parent_context(repo, parent, *, allow_handoff=False):
    """Resolve the successful product run against current service identities."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", parent):
        raise NotEligible("Invalid parent run ID and attempt")
    run_id, attempt = map(int, parent.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or run.get("path") != CI_PATH
        or not successful_run(run, allow_handoff=allow_handoff and run.get("event") != "pull_request")
        or (run.get("repository") or {}).get("full_name") != repo
        or (
            (run.get("head_repository") or {}).get("full_name") != repo
            and run.get("event") != "pull_request"
        )
    ):
        raise NotEligible("Parent is not a successful repository software run")
    if run["event"] == "pull_request":
        pr = resolve(repo, parent, allow_fork=True)
        if pr["route"] != "resolved":
            raise NotEligible("Parent does not use the resolved workflow contract")
        source = pr["source"]
        context = {
            "repository": repo, "run_id": run_id, "run_attempt": attempt,
            "event": "pull_request", "source_sha": source,
            "head_sha": pr["head_sha"], "base_sha": pr["base_sha"],
            "ref": pr["head_ref"], "pr": int(pr["pr"]),
            "draft": pr["draft"] == "true",
        }
    elif run["event"] in {"push", "workflow_dispatch"}:
        ref = run.get("head_branch")
        source = exact_sha(run.get("head_sha"))
        if not isinstance(ref, str) or not re.fullmatch(r"[A-Za-z0-9._/-]+", ref):
            raise NotEligible("Invalid software source ref")
        if run["event"] == "push" and ref not in {"main", "dev"}:
            raise NotEligible("Parent is not a permanent lane")
        if ref not in {"main", "dev"} and (
            run["event"] != "workflow_dispatch"
            or (run.get("actor") or {}).get("login") != repo.split("/", 1)[0]
        ):
            raise NotEligible("Non-permanent manual dispatch requires the repository owner")
        current = api(repo, f"git/ref/heads/{ref}")
        if current.get("object", {}).get("sha") != source:
            raise NotEligible("Permanent source moved")
        if successful_software_job(repo, run, allow_handoff=allow_handoff) != "resolved":
            raise NotEligible("Parent does not use the resolved workflow contract")
        commit = api(repo, f"git/commits/{source}")
        parents = commit.get("parents", [])
        if not parents:
            raise NotEligible("Missing permanent source parent")
        context = {
            "repository": repo, "run_id": run_id, "run_attempt": attempt,
            "event": run["event"], "source_sha": source, "head_sha": source,
            "base_sha": exact_sha(parents[0].get("sha")), "ref": ref,
            "pr": None, "draft": False,
        }
    else:
        raise NotEligible("Unsupported parent event")
    commit = api(repo, f"git/commits/{source}")
    context["head_repository"] = run["head_repository"]["full_name"]
    context["tree_sha"] = exact_sha(commit.get("tree", {}).get("sha"))
    return run, context


def validate_parent_plan(plan, context):
    """Validate the request shape and bind it to independently obtained identity."""
    selection = {
        "schema", "steps", "library_tests", "strategy", "module_names", "module_static_names",
        "module_mode", "pages_preview", "request_source",
    }
    if set(plan) != set(context) | selection or plan["schema"] != 1:
        raise NotEligible("Unexpected test-plan schema")
    if any(plan[key] != value for key, value in context.items()):
        raise NotEligible("Test-plan source or run identity differs")
    for key in ("module_names", "module_static_names"):
        owners = plan[key]
        if (
            not isinstance(owners, list)
            or any(not isinstance(name, str) or not re.fullmatch(
                r"[a-z][a-z0-9-]*", name
            ) for name in owners)
            or owners != sorted(set(owners))
        ):
            raise NotEligible("Invalid resolved module owners")
    if (
        (context["draft"] and not set(plan["module_static_names"]) <= set(plan["module_names"]))
        or plan["module_mode"] not in {"source", "installed"}
        or (
            not context["draft"]
            and context["event"] in {"pull_request", "push"}
            and plan["module_mode"] != "installed"
        )
        or type(plan["pages_preview"]) is not bool
        or plan["request_source"] not in {"build.yml", "ci.yml"}
        or plan["strategy"] not in {"fail-fast", "continue-on-error"}
    ):
        raise NotEligible("Invalid resolved module selection")
    steps = plan["steps"]
    if not isinstance(steps, dict) or any(
        not re.fullmatch(r"step[0-9]{4}", name)
        or not isinstance(layers, list) or not layers
        or any(layer not in {"static", "unit", "docs", "integration", "backend"}
               for layer in layers)
        or len(layers) != len(set(layers))
        for name, layers in steps.items()
    ):
        raise NotEligible("Invalid resolved product selection")
    if not isinstance(plan["library_tests"], list) or any(
        not isinstance(path, str) for path in plan["library_tests"]
    ):
        raise NotEligible("Invalid selected test paths")
    return plan


def load_parent_plan(repo, parent, *, allow_handoff=False):
    """Download only the exact attempt's bounded, service-bound plan."""
    # The old standalone listener stays dependency-free until activation.
    from forge_dev_tools.evidence_archive import read_json_artifact, run_artifact

    run, context = parent_context(repo, parent, allow_handoff=allow_handoff)
    name = f"test-plan-a{context['run_attempt']}"
    pages = api(
        repo, f"actions/runs/{run['id']}/artifacts?per_page=100", paginate=True
    )
    artifacts = [artifact for page in pages for artifact in page["artifacts"]]
    artifact = run_artifact(
        artifacts, run, name, max_bytes=64 * 1024,
        allow_fork_plan=context["head_repository"] != repo,
    )
    archive = subprocess.check_output([
        "gh", "api", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip",
    ])
    plan = read_json_artifact(
        artifact, archive, "test-plan.json", max_bytes=64 * 1024
    )
    return validate_parent_plan(plan, context)


def download_report(repo, artifacts, run, name, allowed, limit):
    """Fetch one authenticated artifact and return its bounded report bytes."""
    from forge_dev_tools.evidence_archive import read_artifact_files, run_artifact

    artifact = run_artifact(artifacts, run, name, max_bytes=limit)
    archive = subprocess.check_output([
        "gh", "api", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip",
    ])
    files = read_artifact_files(artifact, archive, allowed, max_bytes=limit)
    return artifact, files


def verify_owner_report(name, data):
    """Require a complete, successful report, not only a green job."""
    if name == "static.log":
        log = data.decode("utf-8")
        if not log.endswith("Static checks passed\n") or any(
            label not in log.splitlines() for label in ("ruff check", "ruff format", "mypy")
        ):
            raise NotEligible("Incomplete package static report")
    elif name.endswith(".xml"):
        document = ET.fromstring(data)
        groups = list(document.iter("testsuite"))
        cases = list(document.iter("testcase"))
        identities = [
            (case.get("classname"), case.get("name")) for case in cases
        ]
        if (
            not groups or not cases
            or sum(len(list(group.iter("testcase"))) for group in groups) != len(cases)
            or any(not owner or not test for owner, test in identities)
            or len(set(identities)) != len(identities)
        ):
            raise NotEligible("Incomplete or duplicate package JUnit inventory")
        for group in groups:
            nodes = list(group.iter("testcase"))
            totals = {"tests": len(nodes)}
            for key, tag in (
                ("errors", "error"), ("failures", "failure"), ("skipped", "skipped")
            ):
                totals[key] = sum(node.find(tag) is not None for node in nodes)
            if any(group.get(key) != str(value) for key, value in totals.items()):
                raise NotEligible("Package JUnit totals differ from observed cases")
        if (
            any(case.find("failure") is not None or case.find("error") is not None
                for case in cases)
            or all(case.find("skipped") is not None for case in cases)
        ):
            raise NotEligible("Failed or entirely skipped package JUnit report")
    elif name.endswith(".log"):
        log = data.decode("utf-8")
        counts = re.findall(r"^Ran ([1-9][0-9]*) tests? in [^\n]+$", log, re.MULTILINE)
        results = re.findall(r"^OK(?: \(([^\n()]*)\))?[ \t]*$", log, re.MULTILINE)
        if len(counts) != 1 or len(results) != 1:
            raise NotEligible("Incomplete or failed package unittest report")
        # unittest can return success when every case is skipped or expected
        # to fail. Neither is evidence of a passing selected test suite.
        exclusions = results[0].split(", ") if results[0] else []
        counts_by_kind = {}
        for exclusion in exclusions:
            match = re.fullmatch(r"(skipped|expected failures)=([1-9][0-9]*)", exclusion)
            if match is None or match[1] in counts_by_kind:
                raise NotEligible("Invalid package unittest result totals")
            counts_by_kind[match[1]] = int(match[2])
        if sum(counts_by_kind.values()) >= int(counts[0]):
            raise NotEligible("No passing package unittest cases")
    else:
        raise NotEligible("Unknown package report type")


def package_target(plan):
    """Use a reviewed receiver definition, never an ordinary PR workflow."""
    if plan["event"] == "pull_request":
        if (
            BOOTSTRAP_PACKAGE_BLOB
            and plan["head_repository"] == plan["repository"]
            and plan["ref"] == BOOTSTRAP_PACKAGE_REF
        ):
            return plan["ref"], plan["head_sha"]
        return "dev", None
    if plan["head_repository"] != plan["repository"]:
        raise NotEligible("Only a PR may use another source repository")
    return plan["ref"], plan["head_sha"]


def verify_module_results(repo, parent_plan, module_run, *, allow_handoff=False):
    """Bind all selected owner results to the successful exact parent attempt."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", module_run):
        raise NotEligible("Invalid package run ID and attempt")
    run_id, attempt = map(int, module_run.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    ref, expected_sha = package_target(parent_plan)
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or run.get("path") != MODULE_PATH
        or run.get("event") != "workflow_dispatch"
        or not successful_run(run, allow_handoff=allow_handoff)
        or (run.get("repository") or {}).get("full_name") != repo
        or (run.get("head_repository") or {}).get("full_name") != repo
        or run.get("head_branch") != ref
        or not re.fullmatch(r"[a-f0-9]{40}", run.get("head_sha") or "")
        or (expected_sha is not None and run.get("head_sha") != expected_sha)
    ):
        raise NotEligible("Package workflow result does not match the parent")
    if BOOTSTRAP_PACKAGE_BLOB and ref == BOOTSTRAP_PACKAGE_REF:
        require_implementation(repo, "module-tests.yml", ref, run["head_sha"])
    suites = parent_plan["module_names"]
    static = parent_plan["module_static_names"]
    owners = sorted(set(suites) | set(static))
    if not owners:
        raise NotEligible("No package work was selected")
    pages = api(
        repo, f"actions/runs/{run_id}/attempts/{attempt}/jobs?per_page=100",
        paginate=True,
    )
    jobs = [job for page in pages for job in page["jobs"]]
    test_jobs(
        run, jobs, {"Select affected modules", *owners}, allow_handoff=allow_handoff,
    )
    pages = api(repo, f"actions/runs/{run_id}/artifacts?per_page=100", paginate=True)
    artifacts = [artifact for page in pages for artifact in page["artifacts"]]
    digest = plan_digest(parent_plan)
    expected = {
        "schema": 1,
        "parent_run": f"{parent_plan['run_id']}:{parent_plan['run_attempt']}",
        "plan_digest": digest, "source_sha": parent_plan["source_sha"],
        "tree_sha": parent_plan["tree_sha"], "module_run_id": run_id,
        "module_run_attempt": attempt, "module_names": suites,
        "module_static_names": static, "module_mode": parent_plan["module_mode"],
    }
    artifact, files = download_report(
        repo, artifacts, run, f"module-plan-a{attempt}",
        {"module-plan.json"}, 64 * 1024,
    )
    if json.loads(files["module-plan.json"]) != expected:
        raise NotEligible("Package matrix plan differs from its parent")
    results = {}
    for owner in owners:
        artifact, files = download_report(
            repo, artifacts, run, f"module-{owner}-a{attempt}",
            {"result.json", "static.log", f"{owner}.xml", f"{owner}.log"}, 32 * 1024 * 1024,
        )
        receipt = {
            "schema": 1, "parent_run": expected["parent_run"],
            "plan_digest": digest, "source_sha": expected["source_sha"],
            "module_run_id": run_id, "module_run_attempt": attempt,
            "owner": owner, "mode": expected["module_mode"], "result": "passed",
            "checks": (["static"] if owner in static else []) + (["tests"] if owner in suites else []),
        }
        reports = set(files) - {"result.json"}
        suite_reports = reports - {"static.log"}
        if (
            len(suite_reports) != int(owner in suites)
            or ("static.log" in reports) != (owner in static)
            or "result.json" not in files
            or json.loads(files["result.json"]) != receipt
        ):
            raise NotEligible("Package owner receipt differs from the plan")
        for name in sorted(reports):
            verify_owner_report(name, files[name])
        results[owner] = {
            "receipt": receipt, "artifact_id": artifact["id"],
            "digest": artifact["digest"],
            "reports": {name: files[name] for name in sorted(reports)},
        }
    return {"plan": expected, "results": results}


def has_packages(plan):
    """The matrix includes both suite and static-only owners."""
    return bool(plan["module_names"] or plan["module_static_names"])


def parent_identity(plan):
    """The producer attempt, not the listener's own run."""
    return f"{plan['run_id']}:{plan['run_attempt']}"


def require_implementation(repo, workflow, ref, expected=None):
    """Refuse dispatch to a registration-only file or a moved source ref."""
    if workflow not in ALLOWED_WORKFLOWS:
        raise NotEligible("Workflow is not allowed for completion dispatch")
    source = exact_sha(api(repo, f"git/ref/heads/{ref}")["object"]["sha"])
    if expected is not None and source != expected:
        raise NotEligible("Dispatch source moved")
    entry = api(repo, f"contents/.github/workflows/{workflow}?ref={source}")
    if (
        entry.get("type") != "file" or entry.get("encoding") != "base64"
        or type(entry.get("size")) is not int or not 0 < entry["size"] <= 256 * 1024
    ):
        raise NotEligible("Invalid dispatch workflow file")
    data = base64.b64decode(entry["content"])
    if len(data) != entry["size"] or data.startswith(b"# STUB"):
        raise NotEligible("Workflow implementation has not been promoted to dispatch ref")
    if (
        workflow == "module-tests.yml" and ref == BOOTSTRAP_PACKAGE_REF
        and entry.get("sha") != BOOTSTRAP_PACKAGE_BLOB
    ):
        raise NotEligible("Bootstrap workflow definition differs from reviewed blob")


def request_once(repo, plan, workflow, ref, title, **inputs):
    """Do not automatically repeat an already requested exact parent attempt."""
    from forge_dev_ci.workflow import request_workflow

    if workflow not in ALLOWED_WORKFLOWS:
        raise NotEligible("Workflow is not allowed for completion dispatch")
    query = {"event": "workflow_dispatch", "branch": ref, "per_page": 100}
    bound_head = ref == plan["ref"] and plan.get("head_repository", repo) == repo
    if bound_head:
        query["head_sha"] = plan["head_sha"]
    pages = api(repo, f"actions/workflows/{workflow}/runs?{urlencode(query)}", paginate=True)
    for page in pages:
        for run in page["workflow_runs"]:
            if (
                run.get("display_title") == title
                and run.get("head_branch") == ref
                and run.get("event") == "workflow_dispatch"
                and (run.get("repository") or {}).get("full_name") == repo
                and (run.get("head_repository") or {}).get("full_name") == repo
                and (not bound_head or run.get("head_sha") == plan["head_sha"])
            ):
                print(f"{workflow} already requested: {run['id']}", flush=True)
                return
    if load_parent_plan(repo, parent_identity(plan), allow_handoff=True) != plan:
        raise NotEligible("Software parent changed before dispatch")
    require_implementation(repo, workflow, ref, plan["head_sha"] if bound_head else None)
    request_workflow(workflow, ref, repository=repo, strict=True, **inputs)


def deliver(repo, plan, module_run=""):
    """Request only the applicable next work after all selected checks pass."""
    parent = parent_identity(plan)
    if plan["event"] == "pull_request":
        if plan["head_repository"] != repo:
            # External fork preview retains the existing read-only PR route.
            return
        if plan["pages_preview"]:
            request_once(
                repo, plan, "pages.yml", plan["ref"],
                f"Pages preview after {parent}", lane="preview", parent_run=parent,
            )
        return
    if plan["ref"] not in {"main", "dev"} or plan["module_mode"] != "installed":
        # Manual focused software feedback has no permanent delivery,
        # including a focused request made on MAIN or DEV.
        return
    if plan["steps"]:
        request_once(
            repo, plan, "publish-results.yml", plan["ref"],
            f"Publish results after {parent}", parent_run=parent, module_run=module_run,
        )
    elif has_packages(plan):
        raise NotEligible("Permanent publication requires product evidence")
    elif plan["ref"] == "dev":
        request_once(
            repo, plan, "publish-agent.yml", "dev",
            f"Publish agent after {parent}", parent_run=parent,
            source_sha=plan["source_sha"], evidence_sha="", software="false",
        )
    else:
        # No product evidence was produced; only the existing stable Pages lane.
        from forge_dev_ci.workflow import request_workflow

        if load_parent_plan(repo, parent, allow_handoff=True) != plan:
            raise NotEligible("Documentation source changed before dispatch")
        request_workflow("pages.yml", "main", repository=repo, strict=True, lane="main")


def dispatch_resolved(repo, plan):
    """Finish the software run before starting the selected package matrix."""
    if has_packages(plan):
        parent = parent_identity(plan)
        request_once(
            repo, plan, "module-tests.yml", package_target(plan)[0],
            f"Packages after {parent}", parent_run=parent,
        )
    else:
        deliver(repo, plan)


def complete_modules(repo, module_run, *, source=None):
    """Recover the verified parent from the completed independent matrix."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", module_run):
        raise NotEligible("Invalid package run ID and attempt")
    run_id, attempt = map(int, module_run.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or run.get("path") != MODULE_PATH or run.get("event") != "workflow_dispatch"
        or not successful_run(run, allow_handoff=source is not None)
        or (run.get("repository") or {}).get("full_name") != repo
        or (run.get("head_repository") or {}).get("full_name") != repo
    ):
        raise NotEligible("Not a successful repository package run")
    pages = api(repo, f"actions/runs/{run_id}/artifacts?per_page=100", paginate=True)
    artifacts = [artifact for page in pages for artifact in page["artifacts"]]
    _, files = download_report(
        repo, artifacts, run, f"module-plan-a{attempt}",
        {"module-plan.json"}, 64 * 1024,
    )
    module_plan = json.loads(files["module-plan.json"])
    parent = module_plan["parent_run"]
    if parent == "":
        print("Manual package result has no dependent delivery", flush=True)
        return
    plan = load_parent_plan(repo, parent, allow_handoff=True)
    if source is not None and exact_sha(source) != plan["source_sha"]:
        raise NotEligible("Notification source differs from package plan")
    verify_module_results(repo, plan, module_run, allow_handoff=source is not None)
    deliver(repo, plan, module_run)


def complete(repo, parent, *, source=None):
    """Handle a completed event using trusted service metadata, not candidate code."""
    if not re.fullmatch(r"[1-9][0-9]*:[1-9][0-9]*", parent):
        raise NotEligible("Invalid completion run ID and attempt")
    run_id, attempt = map(int, parent.split(":"))
    run = api(repo, f"actions/runs/{run_id}")
    if (
        run.get("id") != run_id or run.get("run_attempt") != attempt
        or not successful_run(run, allow_handoff=source is not None)
        or (run.get("repository") or {}).get("full_name") != repo
        or ((run.get("head_repository") or {}).get("full_name") != repo
            and not (run.get("path") == CI_PATH and run.get("event") == "pull_request"))
    ):
        raise NotEligible("Not a successful current repository run")
    if run.get("path") == MODULE_PATH:
        complete_modules(repo, parent, source=source)
    elif run.get("path") == CI_PATH:
        if source is not None and run.get("event") == "pull_request":
            raise NotEligible("PR software may only use the trusted completion event")
        route = software_route(repo, run, allow_handoff=source is not None)
        if route is None:
            # Historical combined publication, manual package runs and
            # Markdown-only legacy PRs have no work for this listener.
            print("No independent follow-up signal", flush=True)
            return
        if route == "legacy":
            if run["event"] != "pull_request":
                return
            try:
                context = resolve(repo, parent)
                dispatch(repo, context)
            except NotEligible as error:
                print(f"No legacy follow-up: {error}", flush=True)
            return
        plan = load_parent_plan(repo, parent, allow_handoff=source is not None)
        if source is not None and exact_sha(source) != plan["source_sha"]:
            raise NotEligible("Notification source differs from software plan")
        dispatch_resolved(repo, plan)
    else:
        raise NotEligible("Unsupported completion workflow")


def write_plan_context(repo, parent):
    """Retain verified plan data before checking out the exact tested source."""
    plan = load_parent_plan(repo, parent, allow_handoff=True)
    ref, expected = package_target(plan)
    dispatched = exact_sha(os.environ.get("GITHUB_SHA"))
    # During activation the trusted MAIN caller may use the exact PR head.
    # MAIN verifies the reviewed workflow blob and the exact tested source.
    if (
        plan["event"] == "pull_request"
        and plan["head_repository"] == repo
        and os.environ.get("GITHUB_REF_NAME") == plan["ref"]
        and dispatched == plan["head_sha"]
    ):
        ref, expected = plan["ref"], plan["head_sha"]
    if os.environ.get("GITHUB_REF_NAME") != ref:
        raise NotEligible("Package workflow dispatched on the wrong branch")
    if expected is not None and dispatched != expected:
        raise NotEligible("Package workflow source branch moved")
    output = Path(os.environ["RUNNER_TEMP"]) / "parent-test-plan.json"
    output.write_text(json.dumps(plan), encoding="utf-8")
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
        stream.write(f"source={plan['source_sha']}\n")
        stream.write(f"plan_digest={plan_digest(plan)}\n")
        followup = (
            (plan["event"] == "pull_request" and plan["head_repository"] == repo
             and plan["pages_preview"])
            or (plan["event"] != "pull_request" and plan["ref"] in {"main", "dev"}
                and plan["module_mode"] == "installed")
        )
        stream.write(f"followup={str(followup).lower()}\n")


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    parent = os.environ["PARENT_RUN"]
    command = sys.argv[1]
    if command == "complete":
        source = os.environ.get("SOURCE_SHA") or None
        if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch" and source is None:
            raise NotEligible("Explicit notification requires the exact source")
        complete(repo, parent, source=source)
        return
    if command == "plan-context":
        write_plan_context(repo, parent)
        return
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
