"""Stage authenticated software and package evidence for permanent publication."""

import json
import subprocess
import tempfile
from pathlib import Path

from forge_dev_ci import pr_followup
from forge_dev_tools.evidence_archive import (
    MAX_BYTES,
    extract_evidence,
    run_artifact,
    step_evidence_name,
    verify_artifact_bytes,
)


def prepare_publication(repo: str, parent: str, module_run: str, output: Path) -> dict:
    """Retain the complete verified evidence set, without changing any Git ref."""
    plan = pr_followup.load_parent_plan(repo, parent)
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
        pr_followup.verify_module_results(repo, plan, module_run)
        if module_run
        else None
    )
    run, context = pr_followup.parent_context(repo, parent)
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
        if pr_followup.load_parent_plan(repo, parent) != plan:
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
