"""Run isolated step checks and retain actual evidence."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
import zipfile
from dataclasses import asdict, replace
from pathlib import Path
from typing import Any

from forge_dev_tools.checks import CheckResult, CheckRunner
from forge_dev_tools.evidence import (
    adopted_qualification,
    qualification_document_digest,
)
from forge_dev_tools.evidence_archive import MAX_BYTES, extract_evidence
from forge_dev_tools.layout import (
    documentation_root,
    revision_step,
    step_path,
)
from forge_dev_tools.migration_audit import (
    validate_adoption_receipt,
    validate_primary_receipt,
)
from forge_dev_tools.model_collections import ModelPlan, plan_models
from forge_dev_tools.modeling_api import load_contract, specification_api_ids
from forge_dev_tools.native_parallel import primary_worker_count
from forge_dev_tools.qualification_environment import capture, runner_identity
from forge_dev_tools.qualification_plan import (
    build_checks,
    describe_checks,
    python_executable,
    tool_sources,
)
from forge_dev_tools.qualification_report import (
    installed_dependencies,
    native_batch_summary,
    slowest_tests,
    write_job_summary,
)
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.runtime import prepare
from forge_dev_tools.selection import (
    LAYERS,
    STRATEGIES,
    RunSelection,
    resolve_library_tests,
    select,
)
from forge_dev_tools.specifications import load_specifications
from forge_dev_tools.verification_links import collect_results, declarations


def main() -> None:
    """Run qualification, focused work or all-step maintenance."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branch", help="Defaults to the current Git branch")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--focus", action="store_true")
    mode.add_argument("--auto-focus", action="store_true")
    mode.add_argument("--all-steps", action="store_true")
    mode.add_argument("--active-step", action="store_true")
    mode.add_argument("--extended", action="store_true")
    parser.add_argument("--targeted-feedback", action="store_true")
    parser.add_argument("--run-strategy", choices=STRATEGIES)
    parser.add_argument("--step", action="append", help="Select a step (repeatable)")
    parser.add_argument("--layer", action="append", choices=LAYERS)
    args = parser.parse_args()
    root = Path.cwd()
    branch = (
        args.branch
        or subprocess.check_output(
            ["git", "branch", "--show-current"], text=True
        ).strip()
    )
    if not branch:
        parser.error("--branch is required for a detached Git checkout")
    try:
        selection = select(
            root,
            branch,
            args.focus,
            all_steps=args.all_steps,
            active_step=args.active_step,
            strategy=args.run_strategy,
            selected_steps=args.step,
            selected_layers=args.layer,
            targeted_feedback=args.targeted_feedback,
            auto_focus=args.auto_focus,
        )
    except ValueError as error:
        parser.error(str(error))
    if args.extended:
        if not args.step or len(args.step) != 1 or args.layer != ["backend"]:
            parser.error("--extended requires one --step and --layer backend")
        if load_scope(step_path(root, args.step[0])) is None:
            parser.error("Extended qualification requires a declared inventory")
        selection = RunSelection(
            selection.steps,
            selection.strategy,
            selection.strategy_source,
            "extended",
            "selected",
        )
    print(
        f"Verification mode: {selection.mode}; scope: {selection.scope}; "
        f"failure strategy: {selection.strategy}",
        flush=True,
    )
    for step, layers in selection.steps.items():
        print(f"Requested checks: {step}: {', '.join(layers)}", flush=True)
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if selection.module_policy:
        write_test_plan(root, selection, source, branch)
        print(
            f"Package suites: {', '.join(selection.module_names) or 'none'}; "
            f"static: {', '.join(selection.module_static_names) or 'none'} "
            f"({selection.module_mode}); Pages preview: {selection.pages_preview}",
            flush=True,
        )
        if not selection.steps:
            print("No product checks requested; package execution is separate.")
            return
    if not run(root, selection, source, branch):
        raise SystemExit(1)


def write_test_plan(
    root: Path, selection: RunSelection, source: str, branch: str
) -> None:
    """Retain the resolved request before any selected checks execute."""
    event_name = os.environ.get("GITHUB_EVENT_NAME", "local")
    event = {}
    if event_name == "pull_request":
        event = json.loads(
            Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8")
        )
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
    plan = {
        "schema": 1,
        "repository": os.environ.get("GITHUB_REPOSITORY"),
        "run_id": int(run_id) if run_id is not None else None,
        "run_attempt": int(attempt) if attempt is not None else None,
        "event": event_name,
        "source_sha": source,
        "tree_sha": tree,
        "head_sha": head,
        "base_sha": base,
        "ref": branch,
        "pr": event.get("number"),
        "draft": bool(pr and pr.get("draft")),
        "steps": selection.steps,
        "library_tests": list(selection.library_tests),
        "strategy": selection.strategy,
        "module_names": list(selection.module_names),
        "module_static_names": list(selection.module_static_names),
        "module_mode": selection.module_mode,
        "pages_preview": selection.pages_preview,
        "request_source": selection.request_source,
    }
    output = root / "build"
    output.mkdir(exist_ok=True)
    _write_json(output / "test-plan.json", plan)


def run(root: Path, selection: RunSelection, source: str, branch: str) -> bool:
    """Run selected snapshots and report success only for complete green evidence."""
    started = time.monotonic()
    build = root / "build"
    build.mkdir(exist_ok=True)
    (build / "qualification-reuse.json").unlink(missing_ok=True)
    if _reuse_primary(root, selection, source, branch) or _reuse_permanent(
        root, selection, source, branch
    ):
        return True
    manifests = []
    stopped = False
    with tempfile.TemporaryDirectory(prefix="forge-runtime-") as directory:
        cache = Path(directory)
        for name, layers in selection.steps.items():
            manifest = run_step(
                root, name, layers, selection, source, branch, stopped, cache
            )
            manifests.append(manifest)
            if manifest["result"] != "passed" and selection.strategy == "fail-fast":
                stopped = True
    success = bool(manifests) and all(m["result"] == "passed" for m in manifests)
    summary = {
        "source_sha": source,
        "mode": selection.mode,
        "scope": selection.scope,
        "run_strategy": selection.strategy,
        "strategy_source": selection.strategy_source,
        "result": "passed" if success else "failed",
        "steps": manifests,
        "duration_seconds": time.monotonic() - started,
    }
    name = (
        "regression-summary.json" if selection.mode == "all-steps" else "summary.json"
    )
    _write_json(build / name, summary)
    write_job_summary(summary)
    return success


def run_step(
    root: Path,
    name: str,
    layers: list[str],
    selection: RunSelection,
    source: str,
    branch: str,
    stopped: bool,
    runtime_cache: Path,
) -> dict[str, Any]:
    """Qualify one step without importing another step's installed package."""
    started = time.monotonic()
    step = step_path(root, name)
    output = root / "build" / name
    if output.exists():
        shutil.rmtree(output)
    (output / "tests").mkdir(parents=True)
    verification = None
    docs = documentation_root(step)
    if (docs / "specifications").is_dir() or (docs / "verification").is_dir():
        api_ids = specification_api_ids(step, load_contract(step))
        verification = load_specifications(step, api_ids)
    logical_tests = (
        declarations(step, {item["id"] for item in verification["verifications"]})
        if verification is not None
        else []
    )
    source_clean = _source_clean(root, source) if verification is not None else False
    if selection.library_tests:
        if step != root or selection.mode != "focused" or "backend" not in layers:
            raise ValueError("Library test paths are exploratory backend feedback only")
        models = ModelPlan(
            requested=selection.library_tests,
            effective=resolve_library_tests(step, selection.library_tests),
            reason="Explicit library test paths",
            feedback_only=True,
        )
    else:
        models = plan_models(
            root,
            step,
            selection.model_collections,
            selection.risk_reason,
            feedback_only=selection.targeted_feedback,
        )
    model_plan = asdict(models)
    if selection.library_tests:
        model_plan["selection_kind"] = "paths"
    inventory = load_scope(step)
    native_scope = (
        "legacy"
        if inventory is None
        else "extended"
        if selection.mode == "extended"
        else "all"
        if selection.mode == "all-steps"
        else "primary"
    )
    if models.effective and selection.mode != "focused":
        raise ValueError("Model collection selection is exploratory only")
    complete_docs = selection.mode in {"qualification", "all-steps"} or (
        "integration" in layers and "backend" in layers and not models.effective
    )
    docs_scope = (
        ("evidence" if complete_docs else "contract")
        if "docs" in layers
        else "not_applicable"
    )
    contract_scope = "active"
    print(
        f"{name}: mode={selection.mode}; layers={layers}; "
        f"docs={docs_scope}; historical contracts={contract_scope}; "
        f"native_scope={native_scope}; model_plan={json.dumps(model_plan)}",
        flush=True,
    )
    with tempfile.TemporaryDirectory(prefix="forge-step-") as directory:
        dev = Path(directory) / "dev"
        clean = Path(directory) / "clean"
        env = {
            **os.environ,
            "FORGE_CLEAN_PYTHON": python_executable(clean),
            "FORGE_EVIDENCE": str(output),
            "FORGE_STEP": str(step),
            "FORGE_CONTRACT_SCOPE": contract_scope,
            "FORGE_MODEL_PLAN": json.dumps(model_plan),
            "FORGE_NATIVE_SCOPE": native_scope,
            "FORGE_COMPOSITION_SOURCE": source,
            "FORGE_VERIFICATION_SOURCE": source if verification is not None else "",
            "FORGE_COMPOSITION_EXPLORATORY": str(
                int(selection.mode != "qualification")
            ),
            "FORGE_COMPOSITION_REQUIRE_ALL": str(int(not models.effective)),
            "FORGE_NATIVE_BATCH_MODE": (
                os.environ.get("FORGE_NATIVE_BATCH_MODE", "batch")
                if selection.mode == "focused"
                else "batch"
            ),
        }
        env.pop("FORGE_NATIVE_SHARD", None)
        env.pop("FORGE_NATIVE_STOP_FILE", None)
        modern_root = step == root and (root / "modules/build").is_dir()
        fast_source = (
            selection.automatic_draft
            and modern_root
            and not set(layers) & {"integration", "backend"}
        )
        separate_modules = selection.module_policy and modern_root
        aggregate_tooling = not separate_modules and not (
            selection.automatic_draft
            and modern_root
            and ("backend" not in layers or bool(models.requested))
        )
        if fast_source:
            # Source feedback is not an installed-package qualification.
            env["PYTHONPATH"] = os.pathsep.join(
                filter(None, (str(step / "src"), env.get("PYTHONPATH")))
            )
        if (root / "modules/build").is_dir():
            env["MYPYPATH"] = os.pathsep.join(
                (str(step / "src"), *map(str, tool_sources(root)))
            )
        checks = build_checks(
            root,
            step,
            output,
            layers,
            dev,
            clean,
            selection.strategy,
            runtime_cache,
            complete_docs=complete_docs,
            fast_source=fast_source,
            aggregate_tooling=aggregate_tooling,
            separate_modules=separate_modules,
        )
        workers, worker_reason = primary_worker_count(
            native_scope=native_scope,
            mode=selection.mode,
            backend_selected="backend" in layers,
            model_requested=bool(models.requested),
            batch_mode=env["FORGE_NATIVE_BATCH_MODE"],
            configured=os.environ.get("FORGE_NATIVE_WORKERS", "3"),
        )
        print(
            f"Native execution plan: workers={workers}; {worker_reason}; "
            f"strategy={selection.strategy}",
            flush=True,
        )
        if workers > 1:
            checks = [
                replace(
                    check,
                    command=(
                        python_executable(dev),
                        "-m",
                        "forge_dev_tools.native_parallel",
                        str(workers),
                        "--strategy",
                        selection.strategy,
                    ),
                )
                if check.name == "backend"
                else check
                for check in checks
            ]
        results = CheckRunner(selection.strategy, output / "logs", env).run(
            checks, stopped
        )
        gates = {
            layer: _status([results[c.name] for c in checks if c.layer == layer])
            for layer in LAYERS
        }
        selected = [gates[layer] for layer in layers]
        setup = [results[c.name].status for c in checks if c.layer == "setup"]
        if stopped:
            status = "not_run"
        elif all(value == "passed" for value in selected + setup):
            status = "passed"
        else:
            status = "failed"
        if verification is not None:
            evidence = collect_results(
                step,
                output,
                logical_tests,
                source_sha=source,
                source_clean=source_clean and _source_clean(root, source),
                exploratory=selection.mode != "qualification",
                native_scope=native_scope,
            )
            _write_json(output / "tests/verification.json", evidence)
            for test in evidence["tests"]:
                outcomes = ", ".join(case["status"] for case in test["cases"])
                print(f"Verification {test['id']}: {outcomes or 'not collected'}")
        if (
            status == "passed"
            and modern_root
            and selection.mode == "qualification"
            and set(layers) == set(LAYERS)
            and native_scope == "primary"
            and not models.requested
            and os.environ.get("GITHUB_ACTIONS") == "true"
        ):
            environment = capture(python_executable(dev), python_executable(clean))
            _write_json(output / "qualification-environment.json", environment)
            print(f"Qualification environment captured: {environment['available']}")
        manifest = {
            "step": name,
            "source_sha": source,
            "branch": branch,
            "exploratory": selection.mode != "qualification",
            "run_strategy": selection.strategy,
            "strategy_source": selection.strategy_source,
            "result": status,
            "gates": {layer: gates[layer] for layer in layers},
            "layer_status": gates,
            "checks": {key: asdict(value) for key, value in results.items()},
            "check_plan": describe_checks(checks),
            "python": sys.version.split()[0],
            "dependencies": installed_dependencies(output),
            "model_collections": model_plan,
            "docs_scope": docs_scope,
            "contract_scope": contract_scope,
            "native_scope": native_scope,
            "native_execution_plan": {"workers": workers, "reason": worker_reason},
            "source_feedback": fast_source,
            "aggregate_tooling": aggregate_tooling,
            **({"separate_modules": True} if separate_modules else {}),
            "extended_status": (
                "pending" if native_scope == "primary" else "not_applicable"
            ),
            "duration_seconds": time.monotonic() - started,
            "slowest_tests": slowest_tests(output),
            "native_batch": native_batch_summary(output),
            "artifacts": sorted(
                str(path.relative_to(output))
                for path in output.rglob("*")
                if path.is_file()
            ),
        }
        _write_json(output / "manifest.json", manifest)
        return manifest


def _reuse_primary(
    root: Path, selection: RunSelection, source: str, branch: str
) -> bool:
    """Reuse exact retained reports only after actual environment validation."""
    candidate = os.environ.get("FORGE_REUSE_CANDIDATE")
    if not candidate:
        return False
    started = time.monotonic()
    build = root / "build"
    copied: list[Path] = []
    try:
        if (
            os.environ.get("GITHUB_ACTIONS") != "true"
            or os.environ.get("GITHUB_EVENT_NAME") != "pull_request"
            or os.environ.get("GITHUB_RUN_ATTEMPT") != "1"
            or selection.mode != "qualification"
            or selection.scope != "active-step"
            or selection.automatic_draft
            or selection.model_collections
            or selection.library_tests
            or len(selection.steps) != 1
            or not _source_clean(root, source)
        ):
            raise ValueError("Not exact active-step PR readiness")
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        pr = event["pull_request"]
        if event["action"] != "ready_for_review" or pr["draft"]:
            raise ValueError("Not a ready transition")
        name, layers = next(iter(selection.steps.items()))
        step = step_path(root, name)
        if (
            step != root
            or not (root / "modules/build").is_dir()
            or set(layers) != set(LAYERS)
            or load_scope(step) is None
        ):
            raise ValueError("Not a complete modern primary inventory")
        directory = Path(candidate).resolve()
        if not directory.is_relative_to(Path(os.environ["RUNNER_TEMP"]).resolve()):
            raise ValueError("Candidate is outside the runner temporary directory")
        provenance = json.loads((directory / "provenance.json").read_text())
        tree = subprocess.check_output(
            ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
        ).strip()
        if (
            provenance["schema"] != 1
            or provenance["source_sha"] != source
            or provenance["tree"] != tree
            or provenance["pr"] != pr["number"]
            or provenance["head_sha"] != pr["head"]["sha"]
            or provenance["base_sha"] != pr["base"]["sha"]
            or provenance["repository"] != os.environ["GITHUB_REPOSITORY"]
            or provenance["current_run_id"] != int(os.environ["GITHUB_RUN_ID"])
            or provenance["run_attempt"] != 1
            or provenance["run_id"] == provenance["current_run_id"]
        ):
            raise ValueError("Candidate provenance differs")
        archive = directory / "artifact.zip"
        if not 0 < archive.stat().st_size <= MAX_BYTES:
            raise ValueError("Invalid candidate archive size")
        data = archive.read_bytes()
        if (
            len(data) != provenance["size_in_bytes"]
            or "sha256:" + hashlib.sha256(data).hexdigest() != provenance["digest"]
        ):
            raise ValueError("Candidate archive digest differs")
        with tempfile.TemporaryDirectory(prefix="forge-validate-reuse-") as work:
            workspace = Path(work)
            retained = workspace / "retained"
            retained.mkdir()
            extract_evidence(data, retained, source)
            prior = json.loads(
                (retained / name / "qualification-environment.json").read_text()
            )
            if (
                prior.get("schema") not in (1, 2)
                or prior.get("available") is not True
                or prior.get("runner") != runner_identity()
            ):
                raise ValueError("Previous runner identity is not equivalent")
            dev, clean = workspace / "dev", workspace / "clean"
            output = workspace / "setup"
            output.mkdir()
            checks = build_checks(
                root,
                step,
                output,
                layers,
                dev,
                clean,
                selection.strategy,
                workspace / "runtime-cache",
                separate_modules=selection.module_policy,
            )
            validated = validate_primary_receipt(
                retained,
                name,
                source,
                branch,
                {check.name: check.layer for check in checks},
                expected_plan=describe_checks(checks),
                separate_modules=selection.module_policy,
            )
            setup = [
                check
                for check in checks
                if check.layer == "setup" and check.name != "runtime_health"
            ]
            observed = CheckRunner(
                selection.strategy, output / "logs", dict(os.environ)
            ).run(setup)
            if not observed or any(
                result.status != "passed" for result in observed.values()
            ):
                raise ValueError("Current environment setup failed")
            environment = capture(python_executable(dev), python_executable(clean))
            if environment != prior:
                raise ValueError("Installed environments are not equivalent")
            prepare(step, output)
            if (
                json.loads((output / "runtime.json").read_text())
                != validated["runtime"]
            ):
                raise ValueError("Current native runtime differs")
            if not _source_clean(root, source):
                raise ValueError("Source changed during reuse validation")
            for target in (build / name, build / "summary.json"):
                if target.exists():
                    raise ValueError("Unexpected pre-existing qualification evidence")
            copied.append(build / name)
            shutil.copytree(retained / name, build / name)
            copied.append(build / "summary.json")
            shutil.copyfile(retained / "summary.json", build / "summary.json")
            receipt = {
                **provenance,
                "validated": validated,
                "environment": environment,
                "setup_checks": {key: asdict(value) for key, value in observed.items()},
                "test_executions": 0,
                "validation_seconds": time.monotonic() - started,
            }
            copied.append(build / "qualification-reuse.json")
            _write_json(build / "qualification-reuse.json", receipt)
        summary = json.loads((build / "summary.json").read_text(encoding="utf-8"))
        write_job_summary(summary, reuse=receipt)
        return True
    except (
        OSError,
        KeyError,
        TypeError,
        ValueError,
        RuntimeError,
        ET.ParseError,
        zipfile.BadZipFile,
        subprocess.SubprocessError,
    ) as error:
        for path in reversed(copied):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        print(f"Qualification reuse declined: {type(error).__name__}: {error}")
        return False


def _reuse_permanent(
    root: Path, selection: RunSelection, source: str, branch: str
) -> bool:
    """Adopt a fresh, trusted Ready result only for an ordinary DEV squash."""
    candidate = os.environ.get("FORGE_ADOPTION_CANDIDATE")
    if not candidate:
        return False
    started = time.monotonic()
    build = root / "build"
    copied: list[Path] = []
    try:
        if (
            os.environ.get("GITHUB_ACTIONS") != "true"
            or os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
            or os.environ.get("GITHUB_REF_NAME") != "dev"
            or os.environ.get("GITHUB_SHA") != source
            or os.environ.get("GITHUB_RUN_ATTEMPT") != "1"
            or branch != "dev"
            or selection.mode != "qualification"
            or selection.scope != "active-step"
            or selection.strategy_source != "ci.yml"
            or selection.automatic_draft
            or selection.model_collections
            or selection.library_tests
            or len(selection.steps) != 1
            or not _source_clean(root, source)
        ):
            raise ValueError("Not exact ordinary DEV qualification")
        name, layers = next(iter(selection.steps.items()))
        step = step_path(root, name)
        if (
            step != root
            or not (root / "modules/build").is_dir()
            or set(layers) != set(LAYERS)
            or load_scope(step) is None
            or revision_step(root, "HEAD^1") != name
            or revision_step(root, "HEAD") != name
        ):
            raise ValueError("Not an ordinary complete modern primary inventory")
        directory = Path(candidate).resolve()
        if not directory.is_relative_to(Path(os.environ["RUNNER_TEMP"]).resolve()):
            raise ValueError("Candidate is outside the runner temporary directory")
        provenance = json.loads((directory / "provenance.json").read_text())
        binding = provenance["binding"]
        tree = subprocess.check_output(
            ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
        ).strip()
        parent = subprocess.check_output(
            ["git", "rev-parse", "HEAD^1"], cwd=root, text=True
        ).strip()
        run_id = int(os.environ["GITHUB_RUN_ID"])
        if (
            binding["accepted_sha"] != source
            or binding["base_sha"] != parent
            or binding["tree"] != tree
            or binding["repository"] != os.environ["GITHUB_REPOSITORY"]
            or provenance["current_run_id"] != run_id
            or len({run_id, binding["run_id"], binding["policy_run_id"]}) != 3
        ):
            raise ValueError("Permanent candidate provenance differs")
        binding_zip = directory / "binding.zip"
        archive = directory / "artifact.zip"
        if not 0 < binding_zip.stat().st_size <= 64 * 1024:
            raise ValueError("Invalid trusted binding size")
        if not 0 < archive.stat().st_size <= MAX_BYTES:
            raise ValueError("Invalid candidate archive size")
        proof_bytes = binding_zip.read_bytes()
        if (
            len(proof_bytes) != provenance["binding_size_in_bytes"]
            or "sha256:" + hashlib.sha256(proof_bytes).hexdigest()
            != provenance["binding_digest"]
        ):
            raise ValueError("Trusted binding digest differs")
        with zipfile.ZipFile(binding_zip) as bundle:
            members = bundle.infolist()
            if (
                len(members) != 1
                or members[0].filename != "forge-adoption.json"
                or not 0 < members[0].file_size <= 64 * 1024
                or json.loads(bundle.read(members[0])) != binding
            ):
                raise ValueError("Trusted binding bytes differ")
        data = archive.read_bytes()
        if (
            len(data) != binding["size_in_bytes"]
            or "sha256:" + hashlib.sha256(data).hexdigest() != binding["digest"]
        ):
            raise ValueError("Candidate archive digest differs")
        # Refuse a different hosted image/kernel before paying for environment
        # installation. The complete original archive and actual installed
        # environments are still validated after setup on the positive path.
        with zipfile.ZipFile(archive) as bundle:
            members = [
                item
                for item in bundle.infolist()
                if item.filename == f"{name}/qualification-environment.json"
            ]
            if len(members) != 1 or not 0 < members[0].file_size <= 1024 * 1024:
                raise ValueError("Missing or oversized prior environment")
            prior = json.loads(bundle.read(members[0]))
        if (
            prior.get("available") is not True
            or prior.get("schema") not in (1, 2)
            or prior["runner"]["GITHUB_WORKFLOW_SHA"] != binding["source_sha"]
            or {**prior["runner"], "GITHUB_WORKFLOW_SHA": source} != runner_identity()
        ):
            raise ValueError("Previous runner identity is not equivalent")
        with tempfile.TemporaryDirectory(prefix="forge-validate-adoption-") as work:
            workspace = Path(work)
            retained = workspace / "retained"
            retained.mkdir()
            dev, clean = workspace / "dev", workspace / "clean"
            output = workspace / "setup"
            output.mkdir()
            checks = build_checks(
                root,
                step,
                output,
                layers,
                dev,
                clean,
                selection.strategy,
                workspace / "runtime-cache",
                separate_modules=selection.module_policy,
            )
            setup = [
                check
                for check in checks
                if check.layer == "setup" and check.name != "runtime_health"
            ]
            observed = CheckRunner(
                selection.strategy, output / "logs", dict(os.environ)
            ).run(setup)
            if not observed or any(
                result.status != "passed" for result in observed.values()
            ):
                raise ValueError("Current environment setup failed")
            environment = capture(python_executable(dev), python_executable(clean))
            prepare(step, output)
            runtime = json.loads((output / "runtime.json").read_text())
            validated = validate_adoption_receipt(
                retained,
                data,
                name,
                binding=binding,
                tested_commit=provenance["tested_commit"],
                accepted_commit=provenance["accepted_commit"],
                expected_checks={check.name: check.layer for check in checks},
                expected_plan=describe_checks(checks),
                separate_modules=selection.module_policy,
                expected_strategy=selection.strategy,
                current_environment=environment,
                current_runtime=runtime,
            )
            if not _source_clean(root, source):
                raise ValueError("Source changed during adoption validation")
            manifest = json.loads((retained / name / "manifest.json").read_text())
            verification = json.loads(
                (retained / name / "tests/verification.json").read_text()
            )
            receipt = {
                "schema": 1,
                "kind": "qualification-adoption",
                "binding": binding,
                "validation": validated,
                "validation_run_id": run_id,
                "binding_artifact_id": provenance["binding_artifact_id"],
                "binding_digest": provenance["binding_digest"],
                "manifest_digest": qualification_document_digest(manifest),
                "verification_digest": qualification_document_digest(verification),
                "environment": environment,
                "setup_checks": {key: asdict(value) for key, value in observed.items()},
                "test_executions": 0,
                "validation_seconds": time.monotonic() - started,
            }
            identity = adopted_qualification(manifest, verification, receipt)
            if identity["source_sha"] != source:
                raise ValueError("Adoption receipt does not identify current source")
            for target in (build / name, build / "summary.json"):
                if target.exists():
                    raise ValueError("Unexpected pre-existing qualification evidence")
            copied.append(build / name)
            shutil.copytree(retained / name, build / name)
            copied.append(build / "summary.json")
            shutil.copyfile(retained / "summary.json", build / "summary.json")
            _write_json(build / name / "adoption.json", receipt)
        summary = json.loads((build / "summary.json").read_text(encoding="utf-8"))
        print(
            f"Adopted qualification for {source} from execution {binding['source_sha']}."
        )
        write_job_summary(
            summary,
            reuse={
                **receipt,
                "run_id": binding["run_id"],
                "accepted_source_sha": source,
                "execution_source_sha": binding["source_sha"],
            },
        )
        return True
    except (
        OSError,
        KeyError,
        TypeError,
        ValueError,
        RuntimeError,
        ET.ParseError,
        zipfile.BadZipFile,
        subprocess.SubprocessError,
    ) as error:
        for path in reversed(copied):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        print(
            f"Permanent qualification reuse declined: {type(error).__name__}: {error}"
        )
        return False


def _source_clean(root: Path, source: str) -> bool:
    try:
        actual = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=root, text=True
        ).strip()
        status = subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=root, text=True
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return False
    return actual == source and not status


def _status(results: list[CheckResult]) -> str:
    if not results:
        return "not_applicable"
    for status in ("failed", "blocked", "not_run"):
        if any(result.status == status for result in results):
            return status
    return "passed"


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
