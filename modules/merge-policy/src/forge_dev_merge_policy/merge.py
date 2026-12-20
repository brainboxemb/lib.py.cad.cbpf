"""Repository-owned, fail-closed Forge merge command.

Run only from the trusted default-branch issue-comment workflow. No external
CAD CI dependency and no execution of code from the proposed PR.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode


LANES = {"main", "dev", "exp"}
RESOLUTION_REF_PATTERN = r"resolve/[A-Za-z0-9._/-]+"
TEMPORARY_PREFIXES = (
    "issue/", "fix/", "feature/", "accept/", "promote/",
    "docs/", "chore/", "design/", "step/",
)


class Refused(RuntimeError):
    """The merge cannot be attempted."""


class ApiError(RuntimeError):
    """The GitHub API operation did not succeed."""


def merge_method(base, head):
    """Only temporary branches squash; only direct permanent lanes merge."""
    if base not in LANES:
        raise Refused("Target must be main, dev or exp.")
    if base != head and "main" in (base, head) and head in LANES:
        return "merge"
    if head.startswith(TEMPORARY_PREFIXES):
        return "squash"
    raise Refused("Unsupported source/target branch roles.")


def validate_pr_branch():
    """Reject unsupported PR roles before read-only qualification begins."""
    if os.environ["GITHUB_EVENT_NAME"] != "pull_request":
        return
    pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())["pull_request"]
    base, head = pr["base"]["ref"], pr["head"]["ref"]
    # A reviewed conflict resolution is not an ordinary merge candidate.
    if base in LANES and re.fullmatch(RESOLUTION_REF_PATTERN, head):
        require_same_repo(os.environ["GITHUB_REPOSITORY"], pr)
        return
    if merge_method(base, head) == "merge":
        require_same_repo(os.environ["GITHUB_REPOSITORY"], pr)


def primary_run(runs, pr):
    """Choose the latest primary workflow run for this exact PR head."""
    head, base = pr["head"], pr["base"]
    matches = [
        run for run in runs
        if run.get("event") == "pull_request"
        and run.get("head_sha") == head["sha"]
        and any(
            item.get("number") == pr["number"]
            for item in run.get("pull_requests", [])
        )
    ]
    if not matches:
        raise Refused("Missing Step qualification for this exact PR head.")
    latest = max(matches, key=lambda run: run["run_number"])
    if not any(
        item.get("number") == pr["number"]
        and item.get("head", {}).get("sha") == head["sha"]
        and item.get("head", {}).get("ref") == head["ref"]
        and item.get("base", {}).get("sha") == base["sha"]
        and item.get("base", {}).get("ref") == base["ref"]
        for item in latest["pull_requests"]
    ):
        raise Refused("Step qualification was not for the current PR base/head.")
    return latest


def previous_primary_run(runs, pr, current_id, repo):
    """Select the only eligible prior run; never skip a newer failed run.

    Read-only reuse preparation. The caller must still verify the actual
    successful primary job, artifact, tested tree and execution environment.
    """
    if len({run["id"] for run in runs}) != len(runs):
        raise Refused("Duplicate workflow run metadata.")
    current = primary_run(runs, pr)
    if current["id"] != current_id:
        raise Refused("A newer primary run exists; do not reuse evidence.")
    if (current.get("head_repository") or {}).get("full_name") != repo:
        raise Refused("Reuse requires a same-repository head.")
    workflow = current.get("workflow_id")
    if type(workflow) is not int or workflow < 1:
        raise Refused("Missing primary workflow identity.")
    prior = primary_run([run for run in runs if run["id"] != current_id], pr)
    if (
        prior["run_number"] >= current["run_number"]
        or prior.get("workflow_id") != workflow
        or (prior.get("head_repository") or {}).get("full_name") != repo
        or prior.get("status") != "completed"
        or prior.get("conclusion") != "success"
        or type(prior.get("run_attempt")) is not int
        or prior["run_attempt"] < 1
    ):
        raise Refused("Previous primary run is not eligible for evidence reuse.")
    return prior


def qualification_artifact(artifacts, run):
    """Require one exact, first-attempt service artifact before downloading."""
    if run.get("run_attempt") != 1:
        raise Refused("Rerun artifact provenance is not established.")
    matches = [item for item in artifacts if item.get("name") == "step-evidence"]
    if len(matches) != 1:
        raise Refused("Expected exactly one step-evidence artifact.")
    artifact = matches[0]
    origin = artifact.get("workflow_run") or {}
    repository = (run.get("repository") or {}).get("id")
    head_repository = (run.get("head_repository") or {}).get("id")
    size = artifact.get("size_in_bytes")
    identifier = artifact.get("id")
    digest = artifact.get("digest")
    if (
        artifact.get("expired") is not False
        or type(identifier) is not int or identifier < 1
        or type(size) is not int or not 0 < size <= 100 * 1024 * 1024
        or not isinstance(digest, str)
        or not re.fullmatch(r"sha256:[a-f0-9]{64}", digest)
        or type(repository) is not int or repository < 1
        or repository != head_repository
        or origin.get("id") != run["id"]
        or origin.get("repository_id") != repository
        or origin.get("head_repository_id") != head_repository
        or origin.get("head_branch") != run.get("head_branch")
        or not run.get("head_branch")
        or origin.get("head_sha") != exact_sha(run.get("head_sha"))
    ):
        raise Refused("Artifact service provenance differs.")
    return artifact


def verify_artifact_digest(artifact, archive):
    """Verify bytes before parsing evidence; never infer digest from ZIP contents."""
    if (
        len(archive) != artifact["size_in_bytes"]
        or "sha256:" + hashlib.sha256(archive).hexdigest() != artifact["digest"]
    ):
        raise Refused("Artifact byte count or digest differs.")


def require_primary_job(jobs, run):
    """Require the actual latest software qualification job, not advisory jobs."""
    matching = [job for job in jobs if job.get("name") == "qualify-read-only"]
    if len(matching) != 1:
        raise Refused("Expected exactly one current qualify-read-only job.")
    job = matching[0]
    if (
        job.get("run_id") != run["id"]
        or job.get("run_attempt") != run["run_attempt"]
        or job.get("status") != "completed"
        or job.get("conclusion") != "success"
    ):
        raise Refused(
            "Required qualify-read-only is not successful for the latest attempt: "
            f"{job.get('status')}/{job.get('conclusion')}."
        )


def adoption_binding(repo, pr, runs, jobs, artifacts, tested_commit, ready_at):
    """Describe a fresh Ready execution before an ordinary DEV squash.

    Inputs must come from the trusted owner policy's service reads: the
    live PR, latest CI workflow runs/jobs/artifacts, synthetic Git commit
    and last readiness transition. This is eligibility metadata, not
    authorization to reuse bytes or publish an accepted revision.
    """
    require_same_repo(repo, pr)
    if (
        pr.get("state") != "open" or pr.get("draft") is not False
        or pr["base"]["ref"] != "dev"
        or not pr["head"]["ref"].startswith("issue/")
    ):
        raise Refused("Not an ordinary same-repository Ready DEV integration.")
    run = primary_run(runs, pr)
    require_primary_job(jobs, run)
    if (
        run.get("status") != "completed" or run.get("conclusion") != "success"
        or run.get("path") != ".github/workflows/ci.yml"
        or (run.get("repository") or {}).get("full_name") != repo
        or (run.get("head_repository") or {}).get("full_name") != repo
        or run.get("head_branch") != pr["head"]["ref"]
        or any(item.get("name") == "qualification-reuse" for item in artifacts)
    ):
        raise Refused("Fresh complete Ready execution not established.")
    # GitHub run metadata does not include the pull_request action. Require
    # a run strictly after the last ready transition, never a draft check
    # in the registration interval or an ambiguous equal-second timestamp.
    try:
        ready = datetime.fromisoformat(ready_at.replace("Z", "+00:00"))
        created = datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))
        if ready.utcoffset() is None or created.utcoffset() is None or created <= ready:
            raise ValueError("Not after readiness")
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise Refused("Run is not proven after the latest Ready transition.") from error
    source = exact_sha(pr["merge_commit_sha"])
    base = exact_sha(pr["base"]["sha"])
    head = exact_sha(pr["head"]["sha"])
    tree = exact_sha(tested_commit["tree"]["sha"])
    if (
        tested_commit.get("sha") != source
        or [parent["sha"] for parent in tested_commit["parents"]] != [base, head]
    ):
        raise Refused("Tested source or ordered parents differ.")
    artifact = qualification_artifact(artifacts, run)
    job = next(item for item in jobs if item["name"] == "qualify-read-only")
    if any(type(value) is not int or value < 1 for value in (
        pr.get("number"), run.get("id"), run.get("workflow_id"), job.get("id"),
    )):
        raise Refused("Incomplete Ready service identity.")
    return {
        "schema": 1, "repository": repo, "pr": pr["number"],
        "head_ref": pr["head"]["ref"], "base_ref": "dev",
        "head_sha": head, "base_sha": base, "source_sha": source, "tree": tree,
        "ready_at": ready_at, "run_id": run["id"], "run_attempt": run["run_attempt"],
        "workflow_id": run["workflow_id"], "job_id": job["id"],
        "artifact_id": artifact["id"], "digest": artifact["digest"],
        "size_in_bytes": artifact["size_in_bytes"],
    }


def capture_adoption_binding(repo, pr, run, jobs, commit):
    """Optional read-only provenance capture; never blocks an ordinary merge."""
    try:
        pages = request(repo, f"issues/{pr['number']}/timeline?per_page=100",
                        paginate=True)
        transitions = [
            item for page in pages for item in page
            if item.get("event") in {
                "ready_for_review", "converted_to_draft", "convert_to_draft",
            }
        ]
        if not transitions:
            raise Refused("No Ready transition in the PR timeline.")
        latest = transitions[-1]
        if latest["event"] != "ready_for_review":
            raise Refused("Latest PR readiness transition is not Ready.")
        artifacts = collection(
            repo, f"actions/runs/{run['id']}/artifacts?per_page=100", "artifacts",
        )
        return adoption_binding(
            repo, pr, [run], jobs, artifacts, commit, latest["created_at"],
        )
    except (Refused, ApiError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, OSError) as error:
        print(f"Permanent reuse binding unavailable: {type(error).__name__}: {error}")
        return {}


def record_adoption_binding(repo, binding, accepted):
    """Retain a trusted policy binding only after actual merge verification."""
    if not binding:
        return
    try:
        policy_sha = exact_sha(os.environ["GITHUB_SHA"])
        if (
            os.environ["GITHUB_EVENT_NAME"] != "issue_comment"
            or os.environ["GITHUB_REPOSITORY"] != repo
            or os.environ["GITHUB_REF_NAME"] != "main"
            or os.environ["GITHUB_WORKFLOW_REF"]
            != f"{repo}/.github/workflows/merge-policy.yml@refs/heads/main"
            or os.environ["GITHUB_WORKFLOW_SHA"] != policy_sha
            or os.environ["GITHUB_RUN_ATTEMPT"] != "1"
            or binding["repository"] != repo
        ):
            raise Refused("Not a first-attempt trusted MAIN policy run.")
        policy_run = int(os.environ["GITHUB_RUN_ID"])
        if policy_run < 1:
            raise Refused("Invalid trusted policy run identity.")
        record = {
            **binding, "accepted_sha": exact_sha(accepted),
            "policy_run_id": policy_run, "policy_run_attempt": 1,
            "policy_sha": policy_sha,
        }
        path = Path(os.environ["RUNNER_TEMP"]) / "forge-adoption.json"
        with path.open("x", encoding="utf-8") as stream:
            json.dump(record, stream, sort_keys=True)
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
            stream.write(f"adoption_receipt={path}\n")
        print(f"Captured permanent qualification binding for {accepted}.")
    except (Refused, KeyError, TypeError, ValueError, OSError) as error:
        print(f"Permanent reuse receipt unavailable: {type(error).__name__}: {error}")


def read_adoption_binding(repo, artifact, run, jobs, archive):
    """Authenticate and decode a small artifact from the trusted owner policy.

    The caller obtains all service objects and bytes through authenticated
    API reads. The policy workflow may still be dispatching permanent CI;
    the actual merge job itself must already have succeeded.
    """
    owner = repo.split("/")[0]
    repository = run.get("repository") or {}
    origin = artifact.get("workflow_run") or {}
    matching = [job for job in jobs if job.get("name") == "merge"]
    if (
        run.get("event") != "issue_comment"
        or run.get("path") != ".github/workflows/merge-policy.yml"
        or run.get("head_branch") != "main"
        or run.get("run_attempt") != 1
        or (run.get("actor") or {}).get("login") != owner
        or repository.get("full_name") != repo
        or (run.get("head_repository") or {}).get("full_name") != repo
        or type(repository.get("id")) is not int
        or repository["id"] != (run.get("head_repository") or {}).get("id")
        or len(matching) != 1
        or matching[0].get("run_id") != run.get("id")
        or matching[0].get("run_attempt") != 1
        or matching[0].get("status") != "completed"
        or matching[0].get("conclusion") != "success"
        or artifact.get("name") != "permanent-qualification-binding"
        or artifact.get("expired") is not False
        or origin.get("id") != run.get("id")
        or origin.get("repository_id") != repository["id"]
        or origin.get("head_repository_id") != repository["id"]
        or origin.get("head_branch") != "main"
        or origin.get("head_sha") != exact_sha(run.get("head_sha"))
        or not 0 < len(archive) <= 64 * 1024
    ):
        raise Refused("Artifact is not from the successful trusted MAIN merge job.")
    verify_artifact_digest(artifact, archive)
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        members = bundle.infolist()
        if (
            len(members) != 1 or members[0].filename != "forge-adoption.json"
            or members[0].is_dir() or not 0 < members[0].file_size <= 64 * 1024
        ):
            raise Refused("Unexpected trusted binding artifact inventory.")
        record = json.loads(bundle.read(members[0]))
    if (
        not isinstance(record, dict)
        or type(record.get("schema")) is not int or record["schema"] != 1
        or record.get("repository") != repo
        or record.get("policy_run_id") != run["id"]
        or record.get("policy_run_attempt") != 1
        or record.get("policy_sha") != run["head_sha"]
    ):
        raise Refused("Binding metadata differs from its trusted policy run.")
    if "ready_packages" in record:
        packages = record["ready_packages"]
        if (
            not isinstance(packages, dict)
            or set(packages) != {"run_id", "run_attempt", "plan_digest"}
            or any(type(packages[key]) is not int or packages[key] < 1
                   for key in ("run_id", "run_attempt"))
            or packages["run_id"] == record["run_id"]
            or not isinstance(packages["plan_digest"], str)
            or not re.fullmatch(r"sha256:[a-f0-9]{64}", packages["plan_digest"])
        ):
            raise Refused("Invalid Ready package binding.")
    return record


def verify_adopted_execution(repo, binding, pr, run, jobs, artifacts, tested, accepted):
    """Recheck the original execution and actual merged commit after cleanup.

    The authenticated trusted binding supplies the live PR/run association
    captured before merge. GitHub may remove that association from the run
    after the temporary head is deleted; never infer it from an unrelated PR.
    """
    if (
        binding.get("repository") != repo
        or pr.get("merged") is not True or pr.get("state") != "closed"
        or pr.get("number") != binding["pr"]
        or pr.get("merge_commit_sha") != binding["accepted_sha"]
        or pr["head"]["sha"] != binding["head_sha"]
        or pr["head"]["ref"] != binding["head_ref"]
        or pr["base"]["ref"] != binding["base_ref"] or binding["base_ref"] != "dev"
        or not binding["head_ref"].startswith("issue/")
        or run.get("id") != binding["run_id"]
        or run.get("workflow_id") != binding["workflow_id"]
        or run.get("event") != "pull_request"
        or run.get("path") != ".github/workflows/ci.yml"
        or run.get("status") != "completed" or run.get("conclusion") != "success"
        or run.get("run_attempt") != binding["run_attempt"] or run["run_attempt"] != 1
        or run.get("head_sha") != binding["head_sha"]
        or run.get("head_branch") != binding["head_ref"]
        or (run.get("repository") or {}).get("full_name") != repo
        or (run.get("head_repository") or {}).get("full_name") != repo
        or tested.get("sha") != binding["source_sha"]
        or accepted.get("sha") != binding["accepted_sha"]
        or tested["tree"]["sha"] != binding["tree"]
        or accepted["tree"]["sha"] != binding["tree"]
        or [parent["sha"] for parent in tested["parents"]]
        != [binding["base_sha"], binding["head_sha"]]
        or [parent["sha"] for parent in accepted["parents"]] != [binding["base_sha"]]
        or any(item.get("name") == "qualification-reuse" for item in artifacts)
    ):
        raise Refused("Original Ready execution or accepted commit differs.")
    require_primary_job(jobs, run)
    job = next(item for item in jobs if item["name"] == "qualify-read-only")
    artifact = qualification_artifact(artifacts, run)
    if (
        job.get("id") != binding["job_id"]
        or artifact["id"] != binding["artifact_id"]
        or artifact["digest"] != binding["digest"]
        or artifact["size_in_bytes"] != binding["size_in_bytes"]
    ):
        raise Refused("Original Ready job or artifact identity differs.")
    return artifact


def prepare_permanent_reuse():
    """Fetch a trusted optional candidate; no tests, ref changes or publication."""
    identifier = os.environ.get("FORGE_ADOPTION_ARTIFACT_ID")
    if not identifier:
        return
    try:
        if (
            os.environ["GITHUB_ACTIONS"] != "true"
            or os.environ["GITHUB_EVENT_NAME"] != "workflow_dispatch"
            or os.environ["GITHUB_REF_NAME"] != "dev"
            or os.environ["GITHUB_RUN_ATTEMPT"] != "1"
            or not re.fullmatch(r"[1-9][0-9]*", identifier)
        ):
            raise Refused("Not a first-attempt ordinary DEV qualification dispatch.")
        repo = os.environ["GITHUB_REPOSITORY"]
        source = exact_sha(os.environ["GITHUB_SHA"])
        require_ref(repo, "dev", source)
        receipt = request(repo, f"actions/artifacts/{identifier}")
        if (
            receipt.get("id") != int(identifier)
            or type(receipt.get("size_in_bytes")) is not int
            or not 0 < receipt["size_in_bytes"] <= 64 * 1024
        ):
            raise Refused("Invalid binding artifact identity or size.")
        policy_id = receipt["workflow_run"]["id"]
        if type(policy_id) is not int or policy_id < 1:
            raise Refused("Invalid binding policy run identity.")
        policy_run = request(repo, f"actions/runs/{policy_id}")
        policy_jobs = collection(
            repo, f"actions/runs/{policy_id}/jobs?filter=latest&per_page=100", "jobs",
        )
        policy_artifacts = collection(
            repo, f"actions/runs/{policy_id}/artifacts?per_page=100", "artifacts",
        )
        if [
            item["id"] for item in policy_artifacts
            if item.get("name") == "permanent-qualification-binding"
        ] != [receipt["id"]]:
            raise Refused("Missing or ambiguous trusted policy binding.")
        binding_zip = subprocess.check_output([
            "gh", "api", f"repos/{repo}/actions/artifacts/{identifier}/zip",
        ])
        binding = read_adoption_binding(repo, receipt, policy_run, policy_jobs, binding_zip)
        if binding.get("accepted_sha") != source:
            raise Refused("Binding belongs to another accepted revision.")
        original_id = binding["run_id"]
        pr_number = binding["pr"]
        current_id = int(os.environ["GITHUB_RUN_ID"])
        if any(type(value) is not int or value < 1 for value in (original_id, pr_number)) or (
            len({current_id, original_id, policy_id}) != 3 or current_id < 1
        ):
            raise Refused("Invalid original or current run identity.")
        pr = request(repo, f"pulls/{pr_number}")
        run = request(repo, f"actions/runs/{original_id}")
        jobs = collection(
            repo, f"actions/runs/{original_id}/jobs?filter=latest&per_page=100", "jobs",
        )
        artifacts = collection(
            repo, f"actions/runs/{original_id}/artifacts?per_page=100", "artifacts",
        )
        tested = request(repo, f"git/commits/{exact_sha(binding['source_sha'])}")
        accepted = request(repo, f"git/commits/{source}")
        artifact = verify_adopted_execution(
            repo, binding, pr, run, jobs, artifacts, tested, accepted,
        )
        archive = subprocess.check_output([
            "gh", "api", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip",
        ])
        verify_artifact_digest(artifact, archive)
        require_ref(repo, "dev", source)
        directory = Path(tempfile.mkdtemp(prefix="forge-adoption-", dir=os.environ["RUNNER_TEMP"]))
        (directory / "artifact.zip").write_bytes(archive)
        (directory / "binding.zip").write_bytes(binding_zip)
        provenance = {
            "binding": binding, "tested_commit": tested, "accepted_commit": accepted,
            "current_run_id": current_id, "binding_artifact_id": receipt["id"],
            "binding_digest": receipt["digest"], "binding_size_in_bytes": receipt["size_in_bytes"],
        }
        (directory / "provenance.json").write_text(json.dumps(provenance))
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
            stream.write(f"candidate={directory}\n")
        print(f"Trusted permanent reuse candidate: original run {original_id}.")
    except (Refused, ApiError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, OSError, subprocess.SubprocessError, zipfile.BadZipFile) as error:
        print(f"Permanent reuse unavailable: {type(error).__name__}: {error}")


def merge(repo, number, command):
    """Validate, merge, and report verified ordinary or reviewed resolution."""
    if command == "/merge":
        pr = read_pr(repo, number, True)
        base, head = pr["base"], pr["head"]
        method = merge_method(base["ref"], head["ref"])
        if method == "merge":
            require_same_repo(repo, pr)
        adoption = {} if (
            method == "squash" and base["ref"] == "dev"
            and head["ref"].startswith("issue/")
            and (head.get("repo") or {}).get("full_name") == repo
        ) else None
        tested_tree = qualify(repo, pr, adoption=adoption)
        fresh(repo, pr, True)
        try:
            result = request(
                repo, f"pulls/{number}/merge", method="PUT",
                data={"sha": head["sha"], "merge_method": method},
            )
            if result.get("merged") is not True:
                raise ApiError(f"GitHub did not confirm merge: {result}")
            sha = exact_sha(result["sha"])
        except (ApiError, KeyError, ValueError) as exc:
            raise ApiError(
                f"Merge outcome uncertain; inspect PR #{number} before retry: {exc}"
            ) from exc
        parents = (
            [base["sha"], head["sha"]] if method == "merge" else [base["sha"]]
        )
        verify_commit(repo, sha, tested_tree, parents)
        require_ref(repo, base["ref"], sha)
        report(repo, number, f"Merged by Forge policy using **{method}** at `{sha}`.")
        if adoption:
            record_adoption_binding(repo, adoption, sha)
        finish_branch(repo, pr, sha, method)
        return
    if command.splitlines()[0:1] == ["/merge-resolved"]:
        merge_resolved(repo, number, command)
        return
    raise Refused("Expected /merge or reviewed /merge-resolved.")


def repository_text(repo, path, sha):
    """Read only bounded configuration data at an exact reviewed revision."""
    row = request(repo, f"contents/{path}?ref={exact_sha(sha)}")
    if (
        row.get("type") != "file" or row.get("encoding") != "base64"
        or not 0 < row.get("size", 0) <= 64 * 1024
    ):
        raise Refused(f"Invalid configuration file: {path}")
    data = base64.b64decode("".join(row["content"].split()), validate=True)
    if len(data) != row["size"]:
        raise Refused(f"Incomplete configuration file: {path}")
    return data.decode("utf-8")


def ci_config(repo, sha):
    """Read the repository's CI policy as data, never import candidate code."""
    import yaml

    value = yaml.safe_load(repository_text(repo, "ci.yml", sha))
    if not isinstance(value, dict) or value.get("schema") != 1:
        raise Refused("Invalid CI policy.")
    return value


def pr_paths(repo, pr):
    """Read both sides of renames; use conservative selection at the API limit."""
    pages = request(repo, f"pulls/{pr['number']}/files?per_page=100", paginate=True)
    files = [row for page in pages for row in page]
    if len(files) >= 3000 or len(files) != pr.get("changed_files"):
        return None
    return tuple(
        row[key] for row in files for key in ("filename", "previous_filename")
        if row.get(key)
    )


def expected_module_scope(repo, source, paths, base_config, candidate_config):
    """Resolve required scope from metadata only, preserving the accepted minimum."""
    from forge_dev_tools.module_selection import (
        load_modules, resolve_module_request, resolve_policy_modules, resolve_static_owners,
    )

    folders = request(repo, f"contents/modules?ref={exact_sha(source)}")
    if not isinstance(folders, list) or not 0 < len(folders) < 1000:
        raise Refused("Incomplete package owner inventory.")
    with tempfile.TemporaryDirectory(prefix="forge-module-policy-") as directory:
        root = Path(directory)
        for folder in folders:
            if folder.get("type") != "dir":
                continue
            name = folder.get("name")
            if not isinstance(name, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", name):
                raise Refused("Invalid package owner directory.")
            target = root / "modules" / name
            target.mkdir(parents=True)
            for filename in ("ci.yml", "pyproject.toml"):
                (target / filename).write_text(
                    repository_text(repo, f"modules/{name}/{filename}", source),
                    encoding="utf-8",
                )
        modules = load_modules(root)
        selected = set(resolve_policy_modules(modules, candidate_config, "ready", paths))
        static = set(resolve_static_owners(modules, candidate_config, "ready", tuple(selected)))
        if "modules" in base_config:
            selected.update(resolve_policy_modules(modules, base_config, "ready", paths))
            static.update(resolve_static_owners(modules, base_config, "ready", tuple(selected)))
        else:
            # First activation must not weaken the existing Ready gate.
            selected.update(("common", "verification", "documentation", "build", "merge-policy"))
            selected.update(resolve_module_request(modules, "auto", paths))
            static.update(("common", "verification", "documentation", "build", "archive", "pages"))
        if not (selected | static) <= modules.keys():
            raise Refused("An accepted required package owner is missing.")
        return tuple(sorted(selected)), tuple(sorted(static))


def require_module_acceptance(repo, pr, run, commit):
    """Require the exact installed package results for an activated Ready plan."""
    base_config = ci_config(repo, pr["base"]["sha"])
    source = exact_sha(pr["merge_commit_sha"])
    candidate_config = ci_config(repo, source)
    if "modules" not in candidate_config:
        if "modules" in base_config:
            raise Refused("The candidate removed the accepted package policy.")
        return
    paths = pr_paths(repo, pr)
    if paths is not None and all(path.endswith(".md") for path in paths):
        return
    from forge_dev_ci.pr_followup import load_parent_plan, package_target, verify_module_results
    from forge_dev_tools.evidence_archive import plan_digest

    active = candidate_config.get("active_step")
    configured_steps = candidate_config.get("steps")
    if not isinstance(configured_steps, dict) or active not in configured_steps:
        raise Refused("Expected configured active product step.")
    required_steps = {active: configured_steps[active]}
    parent = f"{run['id']}:{run['run_attempt']}"
    expected, static = expected_module_scope(repo, source, paths, base_config, candidate_config)
    try:
        plan = load_parent_plan(repo, parent)
        if (
            plan["source_sha"] != source or plan["tree_sha"] != exact_sha(commit["tree"]["sha"])
            or plan["draft"] is not False or plan["module_mode"] != "installed"
            or plan["request_source"] != "ci.yml"
            or plan["steps"] != required_steps or plan["library_tests"]
            or tuple(plan["module_names"]) != expected
            or tuple(plan["module_static_names"]) != static
        ):
            raise Refused("Ready package plan differs from the mandatory scope.")
        if not expected and not static:
            return
        ref, expected_sha = package_target(plan)
        parameters = {"event": "workflow_dispatch", "branch": ref, "per_page": 100}
        if expected_sha is not None:
            parameters["head_sha"] = expected_sha
        query = urlencode(parameters)
        runs = collection(
            repo, f"actions/workflows/module-tests.yml/runs?{query}", "workflow_runs",
        )
        matching = [
            item for item in runs
            if item.get("display_title") == f"Packages after {parent}"
            and item.get("head_branch") == ref
            and (expected_sha is None or item.get("head_sha") == expected_sha)
        ]
        if not matching:
            raise Refused("Required package tests have not completed for this Ready run.")
        latest = max(matching, key=lambda item: item["run_number"])
        verify_module_results(repo, plan, f"{latest['id']}:{latest['run_attempt']}")
        return {
            "run_id": latest["id"],
            "run_attempt": latest["run_attempt"],
            "plan_digest": plan_digest(plan),
        }
    except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
        raise Refused(f"Required package evidence is incomplete or invalid: {error}") from error


def qualify(repo, pr, *, adoption=None):
    """Use only the repository's ci.yml PR workflow and primary job."""
    run, jobs = primary_evidence(repo, pr)
    require_primary_job(jobs, run)
    # Bind the current synthetic merge tree to the reviewed base and head.
    commit = request(repo, f"git/commits/{exact_sha(pr['merge_commit_sha'])}")
    if [parent["sha"] for parent in commit["parents"]] != [
        pr["base"]["sha"], pr["head"]["sha"],
    ]:
        raise Refused("Current PR test merge commit has different parents.")
    tree = exact_sha(commit["tree"]["sha"])
    ready_packages = require_module_acceptance(repo, pr, run, commit)
    if adoption is not None:
        binding = capture_adoption_binding(repo, pr, run, jobs, commit)
        if binding and ready_packages is not None:
            binding["ready_packages"] = ready_packages
        adoption.update(binding)
    return tree


def primary_evidence(repo, pr):
    """Read only the primary workflow's exact PR run and current jobs."""
    query = urlencode({
        "event": "pull_request", "head_sha": pr["head"]["sha"], "per_page": 100,
    })
    runs = collection(repo, f"actions/workflows/ci.yml/runs?{query}", "workflow_runs")
    if (
        (pr["head"].get("repo") or {}).get("full_name") != repo
        and "modules" in ci_config(repo, exact_sha(pr["merge_commit_sha"]))
    ):
        from forge_dev_ci.pr_followup import fork_run_matches, load_parent_plan

        matching = [
            run for run in runs if fork_run_matches(repo, pr, run, current_base=False)
        ]
        if not matching:
            raise Refused("Missing software verification for the exact fork head.")
        run = max(matching, key=lambda item: item["run_number"])
        try:
            plan = load_parent_plan(repo, f"{run['id']}:{run['run_attempt']}")
            if (
                plan["pr"] != pr["number"] or plan["draft"]
                or plan["source_sha"] != pr["merge_commit_sha"]
                or plan["head_sha"] != pr["head"]["sha"]
                or plan["base_sha"] != pr["base"]["sha"]
            ):
                raise ValueError("Fork plan differs from the current Ready PR")
        except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
            raise Refused(f"Invalid fork software plan: {error}") from error
    else:
        run = primary_run(runs, pr)
    jobs = collection(
        repo, f"actions/runs/{run['id']}/jobs?filter=latest&per_page=100", "jobs",
    )
    return run, jobs



def prepare_reuse():
    """Fetch exact previous PR evidence without executing it or modifying refs."""
    try:
        if (
            os.environ["GITHUB_EVENT_NAME"] != "pull_request"
            or os.environ["GITHUB_RUN_ATTEMPT"] != "1"
        ):
            raise Refused("Reuse is restricted to first-attempt PR readiness.")
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        pr = event["pull_request"]
        repo = os.environ["GITHUB_REPOSITORY"]
        if event["action"] != "ready_for_review" or pr["draft"]:
            raise Refused("Not a ready transition.")
        require_same_repo(repo, pr)
        source = exact_sha(os.environ["GITHUB_SHA"])
        live = request(repo, f"pulls/{pr['number']}")
        if (
            live["state"] != "open" or live["draft"]
            or live["merge_commit_sha"] != source
            or pr["merge_commit_sha"] != source
            or any(live[side][key] != pr[side][key]
                   for side in ("base", "head") for key in ("sha", "ref"))
        ):
            raise Refused("Live PR or tested revision changed.")
        commit = request(repo, f"git/commits/{source}")
        if [p["sha"] for p in commit["parents"]] != [
            pr["base"]["sha"], pr["head"]["sha"],
        ]:
            raise Refused("Tested merge parents differ.")
        query = urlencode({
            "event": "pull_request", "head_sha": pr["head"]["sha"], "per_page": 100,
        })
        runs = collection(repo, f"actions/workflows/ci.yml/runs?{query}", "workflow_runs")
        current_id = int(os.environ["GITHUB_RUN_ID"])
        prior = previous_primary_run(runs, pr, current_id, repo)
        jobs = collection(
            repo, f"actions/runs/{prior['id']}/jobs?filter=latest&per_page=100", "jobs",
        )
        require_primary_job(jobs, prior)
        artifacts = collection(
            repo, f"actions/runs/{prior['id']}/artifacts?per_page=100", "artifacts",
        )
        if any(item.get("name") == "qualification-reuse" for item in artifacts):
            raise Refused("Reused evidence cannot be a new reuse source.")
        artifact = qualification_artifact(artifacts, prior)
        archive = subprocess.check_output([
            "gh", "api", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip",
        ])
        verify_artifact_digest(artifact, archive)
        provenance = {
            "schema": 1,
            "source_sha": source, "tree": exact_sha(commit["tree"]["sha"]),
            "head_sha": exact_sha(pr["head"]["sha"]),
            "base_sha": exact_sha(pr["base"]["sha"]),
            "pr": pr["number"], "repository": repo,
            "workflow_id": prior["workflow_id"],
            "run_id": prior["id"], "run_attempt": prior["run_attempt"],
            "artifact_id": artifact["id"], "digest": artifact["digest"],
            "size_in_bytes": artifact["size_in_bytes"], "current_run_id": current_id,
        }
        directory = Path(tempfile.mkdtemp(prefix="forge-reuse-", dir=os.environ["RUNNER_TEMP"]))
        (directory / "artifact.zip").write_bytes(archive)
        (directory / "provenance.json").write_text(json.dumps(provenance))
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as stream:
            stream.write(f"candidate={directory}\n")
        print(f"Prior qualification candidate: run {prior['id']}, artifact {artifact['id']}.")
    except (Refused, ApiError, KeyError, TypeError, ValueError, OSError,
            subprocess.SubprocessError) as error:
        print(f"Qualification reuse unavailable: {type(error).__name__}: {error}")


def verify_changed_policy() -> None:
    """Verify live metadata only when the exact PR diff changes governance."""
    result = subprocess.run(
        [
            "git", "diff", "--quiet", "HEAD^1", "HEAD", "--",
            ".github/merge-policy", "modules/merge-policy",
            ".github/workflows/merge-policy.yml", ".github/workflows/ci.yml",
            ".github/workflows/module-tests.yml", ".github/workflows/pr-follow-up.yml",
            "modules/common/src/forge_dev_tools/module_selection.py",
            "modules/common/src/forge_dev_tools/build_request.py",
            "modules/ci/src/forge_dev_ci/pr_followup.py", "ci.yml",
        ],
        check=False,
    )
    if result.returncode == 1:
        verify_live_context()
    elif result.returncode != 0:
        result.check_returncode()


def verify_live_context():
    """Read-only integration check of GitHub metadata in a policy-changing PR."""
    if os.environ["GITHUB_EVENT_NAME"] != "pull_request":
        raise Refused("Live metadata test requires a pull_request event.")
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    pr = event["pull_request"]
    repo = os.environ["GITHUB_REPOSITORY"]
    run, jobs = primary_evidence(repo, pr)
    if run["id"] != int(os.environ["GITHUB_RUN_ID"]):
        raise Refused("Latest primary run is not this PR's current run.")
    current = [job for job in jobs if job.get("name") == "qualify-read-only"]
    if (
        len(current) != 1
        or current[0].get("run_id") != run["id"]
        or current[0].get("run_attempt") != run["run_attempt"]
    ):
        raise Refused("GitHub did not expose current primary job identity.")
    commit = request(repo, f"git/commits/{exact_sha(os.environ['GITHUB_SHA'])}")
    if [p["sha"] for p in commit["parents"]] != [
        pr["base"]["sha"], pr["head"]["sha"],
    ]:
        raise Refused("The PR checkout does not match the reported base/head.")
    print(
        f"Live primary workflow metadata verified: run {run['id']}, "
        f"attempt {run['run_attempt']}, PR #{pr['number']}."
    )


def merge_resolved(repo, number, command):
    """Retain the explicit reviewed permanent-ref conflict recovery contract."""
    base_sha, head_sha, review_number, ref, reviewed_sha, tree = parse_resolution(command)
    if review_number == number:
        raise Refused("Resolution review must be a separate PR.")
    original = read_pr(repo, number, False)
    base, head = original["base"], original["head"]
    require_same_repo(repo, original)
    if merge_method(base["ref"], head["ref"]) != "merge":
        raise Refused("Conflict recovery is limited to direct permanent lane merges.")
    if (base["sha"], head["sha"]) != (base_sha, head_sha):
        raise Refused("Original PR parents differ from the reviewed command.")
    review = read_pr(repo, review_number, True)
    require_same_repo(repo, review)
    if (
        review["base"]["ref"] != base["ref"]
        or review["base"]["sha"] != base_sha
        or review["head"]["ref"] != ref
        or review["head"]["sha"] != reviewed_sha
    ):
        raise Refused("Resolution PR does not match the reviewed refs and SHAs.")
    if qualify(repo, review) != tree:
        raise Refused("Qualified resolution merge tree differs from reviewed tree.")
    if request(repo, f"git/commits/{reviewed_sha}")["tree"]["sha"] != tree:
        raise Refused("Resolution commit tree differs from reviewed tree.")
    fresh(repo, original, False)
    fresh(repo, review, True)
    created = request(repo, "git/commits", method="POST", data={
        "message": f"Reviewed permanent merge PR #{number}",
        "tree": tree, "parents": [base_sha, head_sha],
    })
    sha = exact_sha(created["sha"])
    verify_commit(repo, sha, tree, [base_sha, head_sha])
    fresh(repo, original, False)
    fresh(repo, review, True)
    try:
        request(repo, f"git/refs/heads/{base['ref']}", method="PATCH",
                data={"sha": sha, "force": False})
    except ApiError as exc:
        raise ApiError(f"Resolution outcome uncertain; inspect base ref: {exc}") from exc
    require_ref(repo, base["ref"], sha)
    report(repo, number, f"Reviewed resolved merge at `{sha}`; tree `{tree}`.")
    finish_branch(repo, original, sha, "merge")
    for pr_number in (number, review_number):
        if request(repo, f"pulls/{pr_number}")["state"] == "open":
            request(repo, f"pulls/{pr_number}", method="PATCH", data={"state": "closed"})
    cleanup(repo, ref, reviewed_sha)


def parse_resolution(command):
    """Read the established five-line command, requiring exact reviewed IDs."""
    lines = [line.split() for line in command.splitlines() if line.strip()]
    if (
        len(lines) != 5 or lines[0] != ["/merge-resolved"]
        or len(lines[1]) != 2 or lines[1][0] != "base"
        or len(lines[2]) != 2 or lines[2][0] != "head"
        or len(lines[3]) != 2 or lines[3][0] != "resolution-pr"
        or len(lines[4]) != 4 or lines[4][0] != "resolution"
        or not lines[3][1].isdigit() or int(lines[3][1]) < 1
        or not re.fullmatch(RESOLUTION_REF_PATTERN, lines[4][1])
    ):
        raise Refused("Invalid reviewed resolution command.")
    return (
        exact_sha(lines[1][1]), exact_sha(lines[2][1]), int(lines[3][1]),
        lines[4][1], exact_sha(lines[4][2]), exact_sha(lines[4][3]),
    )


def read_pr(repo, number, mergeable):
    """Wait only for GitHub's mergeability calculation; reject drafts and closed PRs."""
    for attempt in range(5):
        pr = request(repo, f"pulls/{number}")
        if pr["state"] != "open" or pr["draft"] or pr["number"] != number:
            raise Refused("PR must be open and ready for review.")
        if pr.get("mergeable") is mergeable:
            return pr
        if pr.get("mergeable") is not None:
            raise Refused("PR mergeability does not match the requested command.")
        if attempt != 4:
            time.sleep(2)
    raise Refused("GitHub has not established mergeability.")


def fresh(repo, pr, mergeable):
    """Check all mutable PR identities immediately before mutation."""
    current = read_pr(repo, pr["number"], mergeable)
    for side in ("base", "head"):
        for key in ("ref", "sha"):
            if current[side][key] != pr[side][key]:
                raise Refused(f"PR {side} {key} changed; requalify.")
    if mergeable and current["merge_commit_sha"] != pr["merge_commit_sha"]:
        raise Refused("PR test merge commit changed; requalify.")
    require_ref(repo, pr["base"]["ref"], pr["base"]["sha"])
    if (pr["head"].get("repo") or {}).get("full_name") == repo:
        require_ref(repo, pr["head"]["ref"], pr["head"]["sha"])


def require_same_repo(repo, pr):
    """Permanent-lane operations cannot originate in a fork."""
    if (pr["head"].get("repo") or {}).get("full_name") != repo:
        raise Refused("Permanent-lane operation requires a same-repository head.")


def exact_sha(value):
    """Reject missing or non-exact Git object identifiers."""
    if not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{40}", value):
        raise ValueError("Expected exact Git SHA.")
    return value


def require_ref(repo, ref, expected):
    """Refuse an unexpected branch movement."""
    actual = request(repo, f"git/ref/heads/{ref}")["object"]["sha"]
    if actual != expected:
        raise Refused(f"Branch {ref} moved: expected {expected}, found {actual}.")


def verify_commit(repo, sha, tree, parents):
    """Check the actual Git tree and ancestry, never just a merge response."""
    commit = request(repo, f"git/commits/{exact_sha(sha)}")
    if commit["tree"]["sha"] != tree or [
        item["sha"] for item in commit["parents"]
    ] != parents:
        raise Refused(f"Commit {sha} differs from reviewed tree/parents; inspect refs.")


def finish_branch(repo, pr, sha, method):
    """Apply the existing promotion/temporary cleanup intent without force."""
    head, base = pr["head"], pr["base"]
    if (head.get("repo") or {}).get("full_name") != repo:
        return
    if method == "merge" and base["ref"] == "main":
        require_ref(repo, head["ref"], head["sha"])
        request(repo, f"git/refs/heads/{head['ref']}", method="PATCH",
                data={"sha": sha, "force": False})
    elif method == "squash":
        cleanup(repo, head["ref"], head["sha"])


def cleanup(repo, ref, expected):
    """Retain branches with new work or another open PR."""
    owner = repo.split("/")[0]
    query = urlencode({"state": "open", "head": f"{owner}:{ref}", "per_page": 100})
    if any(page for page in request(repo, f"pulls?{query}", paginate=True)):
        print(f"Branch {ref} retained: another open PR.")
        return
    # A missing ref (e.g. GitHub auto-deletion) is harmless; do not make a
    # destructive decision from an API error or an unknown current revision.
    try:
        require_ref(repo, ref, expected)
    except (ApiError, Refused) as exc:
        print(f"Branch {ref} retained or absent: {exc}")
        return
    request(repo, f"git/refs/heads/{ref}", method="DELETE")


def report(repo, number, message):
    """Record the result on the PR."""
    print(message)
    request(repo, f"issues/{number}/comments", method="POST", data={"body": message})


def collection(repo, path, key):
    """Read all pages of a GitHub result object; reject incomplete evidence."""
    pages = request(repo, path, paginate=True)
    records = [record for page in pages for record in page[key]]
    if not pages or len(records) != pages[0]["total_count"]:
        raise Refused(f"Incomplete GitHub evidence: {path}")
    return records


def request(repo, path, *, method="GET", data=None, paginate=False):
    """Call GitHub with JSON input; never interpolate shell commands."""
    argv = ["gh", "api", "-X", method, f"repos/{repo}/{path}"]
    if paginate:
        argv += ["--paginate", "--slurp"]
    if data is not None:
        argv += ["--input", "-"]
    result = subprocess.run(
        argv, input=json.dumps(data) if data is not None else None,
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise ApiError(result.stderr.strip() or f"GitHub API failed: {path}")
    return json.loads(result.stdout) if result.stdout.strip() else {}


def main():
    """Execute the owner command from the trusted GitHub event payload."""
    repo = os.environ["GITHUB_REPOSITORY"]
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    if (
        os.environ["GITHUB_EVENT_NAME"] != "issue_comment"
        or event["action"] != "created"
        or os.environ["GITHUB_ACTOR"] != repo.split("/")[0]
        or event["comment"]["user"]["login"] != os.environ["GITHUB_ACTOR"]
        or not event["issue"].get("pull_request")
    ):
        raise Refused("Only the repository owner may issue a PR merge command.")
    number = event["issue"]["number"]
    try:
        merge(repo, number, event["comment"]["body"])
    except (Refused, ApiError, KeyError, ValueError) as exc:
        message = f"Merge policy stopped: {exc}. Inspect PR/ref state before retrying."
        try:
            report(repo, number, message)
        except ApiError as report_error:
            print(report_error, file=sys.stderr)
        return 1
    return 0


def cli(args: list[str]) -> int:
    """Expose the existing read-only checks and trusted owner entry point."""
    if not args:
        return main()
    commands = {
        "validate-pr-branch": validate_pr_branch,
        "verify-changed-policy": verify_changed_policy,
        "prepare-reuse": prepare_reuse,
        "prepare-permanent-reuse": prepare_permanent_reuse,
    }
    if len(args) != 1 or args[0] not in commands:
        raise ValueError("Unknown merge-policy CI command.")
    commands[args[0]]()
    return 0


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv[1:]))
