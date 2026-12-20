"""Stage authenticated software and package evidence for permanent publication."""

import argparse
import base64
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from forge_dev_ci import pr_followup
from forge_dev_ci.workflow import request_extended, request_workflow
from forge_dev_tools.evidence_archive import (
    MAX_BYTES,
    extract_evidence,
    run_artifact,
    step_evidence_name,
    verify_artifact_bytes,
)


def prepare_publication(repo: str, parent: str, module_run: str, output: Path) -> dict:
    """Retain the complete verified evidence set, without changing any Git ref."""
    plan = pr_followup.load_parent_plan(repo, parent, allow_handoff=True)
    if (
        plan["ref"] not in {"main", "dev"}
        or plan["event"] not in {"push", "workflow_dispatch"}
        or plan["pr"] is not None
        or plan["draft"]
        or not plan["steps"]
        or plan["request_source"] != "ci.yml"
        or plan["module_mode"] != "installed"
        or plan["library_tests"]
    ):
        raise pr_followup.NotEligible("Publication requires a permanent qualification plan")
    if pr_followup.has_packages(plan) != bool(module_run):
        raise pr_followup.NotEligible("Package result selection differs from the plan")
    if output.exists() or output.is_symlink():
        raise ValueError("Publication staging destination must be absent")
    verified = (
        pr_followup.verify_module_results(repo, plan, module_run, allow_handoff=True)
        if module_run
        else None
    )
    run, context = pr_followup.parent_context(repo, parent, allow_handoff=True)
    if any(plan.get(key) != value for key, value in context.items()):
        raise pr_followup.NotEligible("Publication parent changed")
    pages = pr_followup.api(
        repo, f"actions/runs/{run['id']}/artifacts?per_page=100", paginate=True
    )
    artifact = run_artifact(
        [item for page in pages for item in page["artifacts"]],
        run,
        step_evidence_name(plan["run_attempt"]),
        max_bytes=MAX_BYTES,
    )
    archive = subprocess.check_output(
        ["gh", "api", f"repos/{repo}/actions/artifacts/{artifact['id']}/zip"]
    )
    verify_artifact_bytes(artifact, archive)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        staging = Path(temp) / "evidence"
        extract_evidence(archive, staging, plan["source_sha"], publication=True)
        _retain_packages(staging, plan, verified, artifact)
        if pr_followup.load_parent_plan(repo, parent, allow_handoff=True) != plan:
            raise pr_followup.NotEligible("Publication parent changed during staging")
        if output.exists() or output.is_symlink():
            raise ValueError("Publication staging destination appeared")
        staging.rename(output)
    return plan


def _write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")


def _retain_packages(staging: Path, plan: dict, verified, product: dict) -> None:
    directory = staging / "module-evidence"
    directory.mkdir()
    _write_json(directory / "test-plan.json", plan)
    if verified is None:
        return
    _write_json(directory / "module-plan.json", verified["plan"])
    artifacts = {
        "product": {"artifact_id": product["id"], "digest": product["digest"]},
        "modules": {},
    }
    for owner, result in verified["results"].items():
        target = directory / "owners" / owner
        target.mkdir(parents=True)
        _write_json(target / "result.json", result["receipt"])
        for name, data in result["reports"].items():
            (target / name).write_bytes(data)
        artifacts["modules"][owner] = {
            "artifact_id": result["artifact_id"], "digest": result["digest"],
        }
    _write_json(directory / "artifacts.json", artifacts)


def permanent_plan(repo: str, parent: str, source: str) -> dict:
    """Require the current accepted DEV source, never a PR or focused run."""
    plan = pr_followup.load_parent_plan(repo, parent, allow_handoff=True)
    if (
        plan["ref"] != "dev"
        or plan["event"] not in {"push", "workflow_dispatch"}
        or plan["pr"] is not None
        or plan["draft"]
        or plan["source_sha"] != pr_followup.exact_sha(source)
        or plan["request_source"] != "ci.yml"
        or plan["module_mode"] != "installed"
        or plan["library_tests"]
    ):
        raise pr_followup.NotEligible("Expected current permanent DEV plan")
    return plan


def read_published_plan(repo: str, evidence: str, path: str) -> dict:
    """Read only a bounded JSON record from an immutable build commit."""
    row = pr_followup.api(repo, f"contents/{path}?ref={evidence}")
    if (
        row.get("type") != "file"
        or row.get("encoding") != "base64"
        or type(row.get("size")) is not int
        or not 0 < row["size"] <= 64 * 1024
    ):
        raise ValueError("Invalid published plan file")
    data = base64.b64decode(row["content"])
    if len(data) != row["size"]:
        raise ValueError("Published plan size differs")
    result = json.loads(data)
    if not isinstance(result, dict):
        raise ValueError("Invalid published plan record")
    return result


def require_ancestor(repo: str, sha: str, ref: str) -> None:
    """Require the immutable commit to belong to an accepted repository ref."""
    sha = pr_followup.exact_sha(sha)
    tip = pr_followup.exact_sha(pr_followup.api(repo, f"git/ref/{ref}")["object"]["sha"])
    if sha != tip and pr_followup.api(
        repo, f"compare/{sha}...{tip}"
    ).get("status") != "ahead":
        raise pr_followup.NotEligible(f"Commit is not retained on {ref.removeprefix('heads/')}")


def validate_recovery(repo: str, parent: str, source: str, evidence: str) -> None:
    """Reject candidate source/evidence before a manual recovery checkout."""
    if parent:
        raise pr_followup.NotEligible("Explicit archive recovery has no automatic parent")
    require_ancestor(repo, source, "heads/dev")
    require_ancestor(repo, evidence, "heads/build/dev")


def require_published(repo: str, plan: dict, evidence: str) -> str:
    """Bind the build commit and its unique package plan to the producer."""
    evidence = pr_followup.exact_sha(evidence)
    require_ancestor(repo, evidence, "heads/build/dev")
    if len(plan["steps"]) != 1:
        raise pr_followup.NotEligible("Expected one accepted active step")
    step = next(iter(plan["steps"]))
    if not plan["steps"][step]:
        raise pr_followup.NotEligible("No product checks in publication")
    commit = pr_followup.api(repo, f"git/commits/{evidence}")
    tree_sha = pr_followup.exact_sha(commit["tree"]["sha"])
    root = pr_followup.api(repo, f"git/trees/{tree_sha}")
    folders = [
        row["sha"] for row in root["tree"]
        if row["path"] == "module-evidence" and row["type"] == "tree"
    ]
    if root.get("truncated") or len(folders) != 1:
        raise pr_followup.NotEligible("Missing package publication tree")
    tree = pr_followup.api(repo, f"git/trees/{folders[0]}")
    if tree.get("truncated"):
        raise pr_followup.NotEligible("Incomplete package publication tree")
    candidates = {
        row["path"]: row["sha"] for row in tree["tree"]
        if row["type"] == "tree" and row["path"] in {"current", step}
    }
    matches = []
    for folder, sha in candidates.items():
        inventory = pr_followup.api(repo, f"git/trees/{sha}")
        if inventory.get("truncated"):
            raise pr_followup.NotEligible("Incomplete published owner inventory")
        if any(
            row["path"] == "test-plan.json" and row["type"] == "blob"
            for row in inventory["tree"]
        ) and read_published_plan(
            repo, evidence, f"module-evidence/{folder}/test-plan.json"
        ) == plan:
            matches.append(folder)
    if len(matches) != 1:
        raise pr_followup.NotEligible("Published evidence does not bind this parent")
    return matches[0]


def validate_delivery(
    repo: str, parent: str, source: str, evidence: str, *, archive: bool, software: bool
) -> None:
    """Validate automatic archive or agent delivery before accepted checkout."""
    plan = permanent_plan(repo, parent, source)
    if not software:
        if archive or evidence or plan["steps"] or pr_followup.has_packages(plan):
            raise pr_followup.NotEligible("Invalid documentation-only delivery")
        return
    folder = require_published(repo, plan, evidence)
    if archive:
        if folder == "current":
            raise pr_followup.NotEligible("Ordinary integration cannot create a snapshot")
    elif folder != "current":
        tag = pr_followup.api(repo, f"git/ref/tags/snapshot/{folder}")["object"]
        if tag["type"] != "commit":
            raise pr_followup.NotEligible("Expected accepted archive commit")
        snapshot = pr_followup.api(repo, f"git/commits/{tag['sha']}")
        if (
            len(snapshot["parents"]) != 2
            or snapshot["parents"][1]["sha"] != source
            or snapshot["tree"]["sha"] != plan["tree_sha"]
            or snapshot["message"].strip()
            != f"Archive {folder}\n\nAccepted source {source}\nEvidence {evidence}"
        ):
            raise pr_followup.NotEligible("Required archive does not match publication")
        require_ancestor(repo, tag["sha"], "heads/archive/steps")


def install_staging(repo: str, parent: str, staging: Path, checkout: Path) -> None:
    """Move staged bytes only into the verified accepted source checkout."""
    plan = json.loads((staging / "module-evidence/test-plan.json").read_text())
    if pr_followup.load_parent_plan(repo, parent, allow_handoff=True) != plan:
        raise pr_followup.NotEligible("Publication source changed before checkout")
    for expression, expected in (("HEAD", plan["source_sha"]), ("HEAD^{tree}", plan["tree_sha"])):
        actual = subprocess.check_output(
            ["git", "rev-parse", expression], cwd=checkout, text=True
        ).strip()
        if actual != expected:
            raise ValueError("Publication checkout differs from producer")
    target = checkout / "build"
    if target.exists() or target.is_symlink():
        raise ValueError("Publication build directory must be absent")
    shutil.move(str(staging), str(target))


def request_delivery(repo: str, plan: dict, evidence: str, accept: bool, checkout: Path) -> None:
    """Request delivery after publication; never wait for downstream runners."""
    lane, parent = plan["ref"], pr_followup.parent_identity(plan)
    if pr_followup.load_parent_plan(repo, parent, allow_handoff=True) != plan:
        raise pr_followup.NotEligible("Published source moved before delivery")
    if not evidence:
        print("No new evidence commit; no new delivery requested", flush=True)
        return
    pr_followup.exact_sha(evidence)
    if lane == "dev":
        folder = require_published(repo, plan, evidence)
        if accept != (folder != "current"):
            raise pr_followup.NotEligible("Publication acceptance intent differs")
        if accept:
            request_workflow(
                "archive.yml", "dev", repository=repo, strict=True,
                mode="automatic", parent_run=parent,
                source_sha=plan["source_sha"], evidence_sha=evidence,
            )
        else:
            request_agent(repo, parent, plan["source_sha"], evidence)
    elif lane == "main":
        request_workflow("pages.yml", "main", repository=repo, strict=True, lane="main")
        if accept:
            request_workflow(
                "history.yml", "main", repository=repo, strict=True,
                mode="append", lane="main", step=next(iter(plan["steps"])),
            )
    else:
        raise ValueError("Invalid permanent delivery lane")
    request_extended(
        checkout, lane=lane, source=plan["source_sha"], evidence=evidence,
    )


def request_agent(repo: str, parent: str, source: str, evidence: str) -> None:
    """Request agent delivery only after the applicable archive barrier."""
    request_workflow(
        "publish-agent.yml", "dev", repository=repo, strict=True,
        parent_run=parent, source_sha=source, evidence_sha=evidence, software="true",
    )


def main() -> None:
    """Execute one trusted receiver operation."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("prepare", "install", "dispatch", "archive", "recovery", "agent", "after-archive", "after-agent"))
    operation = parser.parse_args().operation
    repo = os.environ["GITHUB_REPOSITORY"]
    parent = os.environ["PARENT_RUN"]
    if operation == "prepare":
        plan = prepare_publication(
            repo, parent, os.environ["MODULE_RUN"], Path(os.environ["STAGING"])
        )
        if (os.environ["GITHUB_REF_NAME"] != plan["ref"]
                or os.environ["GITHUB_SHA"] != plan["source_sha"]):
            raise pr_followup.NotEligible("Receiver differs from the accepted producer ref")
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as out:
            out.write(f"source={plan['source_sha']}\n")
    elif operation == "install":
        install_staging(repo, parent, Path(os.environ["STAGING"]), Path("accepted-source"))
    elif operation == "dispatch":
        checkout = Path("accepted-source")
        plan = json.loads((checkout / "build/module-evidence/test-plan.json").read_text())
        accept = os.environ["ACCEPT_STEP"]
        if accept not in {"true", "false"}:
            raise ValueError("Invalid publication acceptance intent")
        request_delivery(repo, plan, os.environ["EVIDENCE"], accept == "true", checkout)
    elif operation == "recovery":
        validate_recovery(repo, parent, os.environ["SOURCE"], os.environ["EVIDENCE"])
    else:
        source, evidence = os.environ["SOURCE"], os.environ["EVIDENCE"]
        software = os.environ.get("SOFTWARE", "true")
        if software not in {"true", "false"}:
            raise ValueError("Invalid software delivery flag")
        validate_delivery(
            repo, parent, source, evidence,
            archive=operation == "archive", software=software == "true",
        )
        if os.environ["GITHUB_REF_NAME"] != "dev" or os.environ["GITHUB_SHA"] != source:
            raise pr_followup.NotEligible("Receiver differs from the accepted DEV source")
        if operation == "after-archive":
            request_agent(repo, parent, source, evidence)
        elif operation == "after-agent":
            request_workflow("pages.yml", "main", repository=repo, strict=True, lane="dev")


if __name__ == "__main__":
    main()
