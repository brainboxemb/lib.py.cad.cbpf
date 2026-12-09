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

from forge_dev_tools.checks import Check, CheckResult, CheckRunner
from forge_dev_tools.evidence import (
    adopted_qualification,
    qualification_document_digest,
)
from forge_dev_tools.evidence_archive import MAX_BYTES, extract_evidence
from forge_dev_tools.layout import (
    documentation_root,
    package_name,
    revision_step,
    step_name,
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
from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.runtime import prepare
from forge_dev_tools.selection import (
    LAYERS,
    STRATEGIES,
    RunSelection,
    resolve_library_tests,
    select,
    validate_layer_order,
)
from forge_dev_tools.source_setup import qualification_packages, source_path
from forge_dev_tools.specifications import load_specifications
from forge_dev_tools.test_layout import layered, native_roots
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
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if not run(root, selection, source, branch):
        raise SystemExit(1)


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
    _job_summary(summary)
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
            "FORGE_CLEAN_PYTHON": _python(clean),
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
        aggregate_tooling = not (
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
                (str(step / "src"), *map(str, _tool_sources(root)))
            )
        checks = _checks(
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
                        _python(dev),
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
            environment = capture(_python(dev), _python(clean))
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
            "check_plan": _check_plan(checks),
            "python": sys.version.split()[0],
            "dependencies": _dependencies(output),
            "model_collections": model_plan,
            "docs_scope": docs_scope,
            "contract_scope": contract_scope,
            "native_scope": native_scope,
            "native_execution_plan": {"workers": workers, "reason": worker_reason},
            "source_feedback": fast_source,
            "aggregate_tooling": aggregate_tooling,
            "extended_status": (
                "pending" if native_scope == "primary" else "not_applicable"
            ),
            "duration_seconds": time.monotonic() - started,
            "slowest_tests": _slowest_tests(output),
            "native_batch": _native_batch_summary(output),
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
            checks = _checks(
                root,
                step,
                output,
                layers,
                dev,
                clean,
                selection.strategy,
                workspace / "runtime-cache",
            )
            validated = validate_primary_receipt(
                retained,
                name,
                source,
                branch,
                {check.name: check.layer for check in checks},
                expected_plan=_check_plan(checks),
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
            environment = capture(_python(dev), _python(clean))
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
        _job_summary(summary, reuse=receipt)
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
            checks = _checks(
                root,
                step,
                output,
                layers,
                dev,
                clean,
                selection.strategy,
                workspace / "runtime-cache",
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
            environment = capture(_python(dev), _python(clean))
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
                expected_plan=_check_plan(checks),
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
        _job_summary(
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


def _checks(
    root: Path,
    step: Path,
    output: Path,
    layers: list[str],
    dev: Path,
    clean: Path,
    strategy: str,
    runtime_cache: Path,
    *,
    complete_docs: bool = True,
    fast_source: bool = False,
    aggregate_tooling: bool = True,
) -> list[Check]:
    host = sys.executable
    ordered = step == root and (root / "modules/build").is_dir()
    if ordered:
        validate_layer_order(layers)
    if fast_source and set(layers) & {"integration", "backend"}:
        raise ValueError("Source feedback cannot run integration or native tests")
    python = host if fast_source else _python(dev)
    source_tooling = ordered and os.environ.get("PYTHONPATH") == source_path(
        qualification_packages(root)
    )
    dev_needs = () if fast_source else ("dev_install",)
    tests = output / "tests"
    checks: list[Check] = []
    stop = ("-x",) if strategy == "fail-fast" else ()
    if "static" in layers:
        paths: tuple[str, ...] = (
            str(step / "src"),
            str(step / "tests"),
            str(step / "examples"),
        )
        paths += tuple(map(str, (*_tool_sources(root), *_tool_tests(root))))
        checks.extend(
            [
                Check("lint", "static", (host, "-m", "ruff", "check", *paths)),
                Check(
                    "format", "static", (host, "-m", "ruff", "format", "--diff", *paths)
                ),
            ]
        )
    if "docs" in layers:
        checks.append(
            Check(
                "api_preflight",
                "docs",
                (
                    host,
                    "-m",
                    "forge_dev_tools.docs_cli",
                    str(step),
                    str(output / "docs"),
                ),
            )
        )
        contract_test = step / "tests/integration/test_docs_contract.py"
        if contract_test.is_file():
            checks.append(
                Check(
                    "api_contract",
                    "docs",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(contract_test),
                        f"--junitxml={tests / 'docs-contract.xml'}",
                    ),
                    ("api_preflight",),
                )
            )
    overlap_clean = "integration" in layers
    clean_env = Check(
        "clean_env", "setup", (host, "-m", "venv", str(clean)), overlap=overlap_clean
    )
    clean_install = Check(
        "clean_install",
        "setup",
        (_python(clean), "-I", "-m", "pip", "install", str(step))
        if source_tooling
        else (_python(clean), "-m", "pip", "install", str(step)),
        ("clean_env", "dev_install"),
        overlap=overlap_clean,
    )
    if fast_source:
        checks.append(Check("versions", "setup", (python, "-m", "pip", "freeze")))
    elif set(layers) & {"static", "unit", "integration", "backend"}:
        checks.append(Check("dev_env", "setup", (host, "-m", "venv", str(dev))))
        if overlap_clean:
            checks.append(clean_env)
        checks.extend(
            [
                Check(
                    "dev_install",
                    "setup",
                    (
                        python,
                        "-I",
                        str(
                            root
                            / "modules/common/src/forge_dev_tools/source_setup.py"
                        ),
                        "--product",
                        str(step),
                        *map(str, _tool_packages(root)),
                    )
                    if source_tooling
                    else (
                        python,
                        "-m",
                        "pip",
                        "install",
                        str(step),
                        *map(str, _tool_packages(root)),
                    ),
                    ("dev_env",),
                ),
                Check(
                    "versions",
                    "setup",
                    (python, "-m", "pip", "freeze"),
                    ("dev_install",),
                ),
            ]
        )
        if overlap_clean:
            # Both installations may write to the snapshot's setuptools metadata.
            # Prepare the second venv concurrently, not two builds of one source.
            checks.append(clean_install)
    if "static" in layers:
        checks.extend(
            [
                Check(
                    "types",
                    "static",
                    (
                        python,
                        "-m",
                        "mypy",
                        *(
                            ("--explicit-package-bases",)
                            if (root / "modules/build").is_dir()
                            else ()
                        ),
                        str(step / "src"),
                        *map(str, _tool_sources(root)),
                    ),
                    dev_needs,
                ),
                Check(
                    "architecture",
                    "static",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(step / "tests/static"),
                        f"--junitxml={tests / 'static.xml'}",
                    ),
                ),
            ]
        )
        if aggregate_tooling:
            checks.append(
                Check(
                    "tooling_tests",
                    "static",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        *(str(package / "tests") for package in _tool_packages(root)),
                        f"--ignore={_api_test_path(root)}",
                        f"--junitxml={tests / 'tooling.xml'}",
                    ),
                    # Use the existing background worker for independent source
                    # tests; runtime_health still requires tooling success.
                    overlap=(step == root and (root / "modules/build").is_dir()),
                )
            )
        checks.extend(_api_checks(root, step, tests, stop))
    if "static" in layers and (step / "composition.yml").is_file():
        checks.append(
            Check(
                "composition_contract",
                "static",
                (
                    host,
                    "-m",
                    "forge_dev_tools.composition",
                    "validate",
                    str(step),
                    str(output),
                ),
            )
        )
    if "unit" in layers:
        checks.append(
            Check(
                "unit",
                "unit",
                (
                    python,
                    "-m",
                    "pytest",
                    *stop,
                    "-p",
                    "forge_dev_tools.verification_collection",
                    str(step / "tests/unit"),
                    f"--cov={package_name(step)}",
                    f"--cov-report=xml:{tests / 'coverage.xml'}",
                    f"--junitxml={tests / 'unit.xml'}",
                ),
                dev_needs,
            )
        )
    if "static" in layers and layered(step):
        checks.append(
            Check(
                "test_contracts",
                "static",
                (
                    host,
                    "-m",
                    "forge_dev_tools.test_layout",
                    str(step),
                    str(tests / "review-inventory.json"),
                ),
            )
        )
    if "integration" in layers:
        checks.append(
            Check(
                "integration",
                "integration",
                (
                    python,
                    "-m",
                    "pytest",
                    *stop,
                    "-p",
                    "forge_dev_tools.verification_collection",
                    str(step / "tests/integration"),
                    *(
                        f"--ignore={path}"
                        for path in native_roots(step)
                        if layered(step)
                    ),
                    f"--ignore={step / 'tests/integration/test_docs.py'}",
                    f"--ignore={step / 'tests/integration/test_docs_contract.py'}",
                    f"--junitxml={tests / 'integration.xml'}",
                ),
                ("dev_install", "clean_install"),
            )
        )
    if "integration" in layers and (step / "api/modeling").is_dir():
        checks.append(
            Check(
                "api_examples",
                "integration",
                (
                    host,
                    "-m",
                    "forge_dev_tools.contract_examples",
                    str(step),
                    str(output),
                    _python(clean),
                ),
                ("clean_install",),
            )
        )
    if "backend" in layers:
        # Do not initialize CAD when a required cheap source check has failed.
        preconditions = tuple(
            check.name
            for check in checks
            if check.name
            in {
                "lint",
                "format",
                "api_preflight",
                "api_contract",
                "active_api_contract",
                "architecture",
                "tooling_tests",
                "types",
                "unit",
                "integration",
                "api_examples",
                "composition_contract",
                "test_contracts",
                "dev_install",
            }
        )
        checks.extend(
            [
                Check(
                    "runtime_health",
                    "setup",
                    (
                        host,
                        "-m",
                        "forge_dev_tools.runtime",
                        str(step),
                        str(output),
                        "--cache",
                        str(runtime_cache),
                    ),
                    preconditions,
                ),
                Check(
                    "backend",
                    "backend",
                    (
                        python,
                        "-m",
                        "pytest",
                        *stop,
                        "-v",
                        "-p",
                        "forge_dev_tools.model_collections",
                        "-p",
                        "forge_dev_tools.verification_collection",
                        *map(str, native_roots(step)),
                        f"--junitxml={tests / 'backend.xml'}",
                    ),
                    ("dev_install", "runtime_health"),
                ),
            ]
        )
    if "backend" in layers and (step / "composition.yml").is_file():
        checks.append(
            Check(
                "composition_evidence",
                "backend",
                (
                    host,
                    "-m",
                    "forge_dev_tools.composition",
                    "collect",
                    str(step),
                    str(output),
                ),
                ("runtime_health",),
            )
        )
    if "docs" in layers and (
        complete_docs or "integration" in layers or "backend" in layers
    ):
        # Regenerate from observed artifacts, never from preflight placeholders.
        checks.append(
            Check(
                "api_generate",
                "docs",
                (
                    host,
                    "-m",
                    "forge_dev_tools.docs_cli",
                    str(step),
                    str(output / "docs"),
                ),
                ("api_preflight",),
            )
        )
        if complete_docs:
            checks.append(
                Check(
                    "api_validate",
                    "docs",
                    (
                        host,
                        "-m",
                        "pytest",
                        *stop,
                        str(step / "tests/integration/test_docs.py"),
                        f"--junitxml={tests / 'docs.xml'}",
                    ),
                    ("api_generate",),
                )
            )
    return _ordered_checks(checks, layers) if ordered else checks


def _ordered_checks(checks: list[Check], layers: list[str]) -> list[Check]:
    """Apply layer priority without moving setup or final evidence past consumers."""
    final_names = {"api_generate", "api_validate"}
    setup = [
        check
        for check in checks
        if check.layer == "setup" and check.name != "runtime_health"
    ]
    final = [check for check in checks if check.name in final_names]
    plan: list[Check] = []
    for layer in layers:
        group = [
            check
            for check in checks
            if check.name not in final_names
            and (
                check.layer == layer
                or (layer == "backend" and check.name == "runtime_health")
            )
        ]
        if setup and layer != "docs":
            # Keep inexpensive lint/format before installation when static leads.
            if layer == "static":
                early = [c for c in group if c.name in {"lint", "format"}]
                plan.extend(early)
                group = [c for c in group if c not in early]
            plan.extend(setup)
            setup = []
        plan.extend(group)
    return [*plan, *setup, *final]


def _check_plan(checks: list[Check]) -> dict[str, dict[str, Any]]:
    """Record the exact order, prerequisites and overlap policy."""
    return {
        check.name: {
            "layer": check.layer,
            "needs": list(check.needs),
            "overlap": check.overlap,
        }
        for check in checks
    }


def _tool_packages(
    root: Path, *, include_publication: bool = False
) -> tuple[Path, ...]:
    """Resolve qualification owners; retain legacy and full static audit scope."""
    if not (root / "modules/build").is_dir():
        return (root / "tools",)
    packages = qualification_packages(root)
    if include_publication:
        packages += (root / "modules/archive", root / "modules/pages")
    return packages


def _tool_sources(root: Path) -> tuple[Path, ...]:
    return tuple(
        package / "src" for package in _tool_packages(root, include_publication=True)
    )


def _tool_tests(root: Path) -> tuple[Path, ...]:
    return tuple(
        package / "tests" for package in _tool_packages(root, include_publication=True)
    )


def _api_test_path(root: Path) -> Path:
    if (root / "modules/build").is_dir():
        return root / "modules/documentation/tests/test_api_contracts.py"
    return root / "tools/tests/test_api_contracts.py"


def _api_checks(
    root: Path,
    step: Path,
    tests: Path,
    stop: tuple[str, ...],
) -> list[Check]:
    """Validate only the selected snapshot; history is separate maintenance."""
    module = _api_test_path(root)
    command = (sys.executable, "-m", "pytest", *stop)
    checks = []

    def node(owner: Path) -> str:
        return f"{module}::test_real_contracts_and_bindings[{step_name(owner)}]"

    if (step / "api/modeling").is_dir():
        checks.append(
            Check(
                "active_api_contract",
                "static",
                (
                    *command,
                    node(step),
                    f"--junitxml={tests / 'api-active.xml'}",
                ),
            )
        )
    return checks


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


def _python(path: Path) -> str:
    return str(path / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))


def _slowest_tests(output: Path) -> list[dict[str, Any]]:
    """Read measured testcase durations, retaining the slowest twenty."""
    rows: list[dict[str, Any]] = []
    for path in sorted((output / "tests").glob("*.xml")):
        if path.name == "coverage.xml":
            continue
        try:
            tests = ET.parse(path).iter("testcase")
        except ET.ParseError:
            continue
        for test in tests:
            rows.append(
                {
                    "layer": path.stem,
                    "test": f"{test.get('classname')}::{test.get('name')}",
                    "duration_seconds": float(test.get("time", "0")),
                }
            )
    return sorted(rows, key=lambda row: row["duration_seconds"], reverse=True)[:20]


def _native_batch_summary(output: Path) -> dict[str, Any]:
    """Expose measured native process/container costs without copying raw records."""
    path = output / "runtime-batch.json"
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return {
        key: data[key]
        for key in (
            "mode",
            "batch_container_starts",
            "container_start_seconds",
            "observed_cli_launches",
            "completed_cli_launches_by_role",
            "completed_cli_seconds",
            "isolated_session_container_starts",
            "duration_seconds",
        )
    }


def _dependencies(output: Path) -> list[str]:
    path = output / "logs/versions.log"
    if not path.is_file():
        return []
    return path.read_text(encoding="utf-8", errors="replace").splitlines()[1:]


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def _job_summary(
    summary: dict[str, Any], *, reuse: dict[str, Any] | None = None
) -> None:
    lines = [f"## Forge {summary['mode']}: {summary['result']}"]
    if reuse is not None:
        if "accepted_source_sha" in reuse:
            lines.extend(
                [
                    f"Adopted qualification from run {reuse['run_id']}.",
                    f"Original execution: {reuse['execution_source_sha']}",
                    f"Accepted source: {reuse['accepted_source_sha']}",
                ]
            )
        else:
            lines.append(f"Reused exact qualification from run {reuse['run_id']}.")
        lines.extend(
            [
                f"Validation duration: {reuse['validation_seconds']:.1f} seconds",
                "No tests re-executed. The results and check timings below "
                "describe the original execution.",
            ]
        )
    duration_label = "Original execution duration" if reuse is not None else "Duration"
    lines.extend(
        [
            f"Strategy: {summary['run_strategy']} ({summary['strategy_source']})",
            f"{duration_label}: {summary['duration_seconds']:.1f} seconds",
            "",
            "| Step | Static | Unit | Integration | Docs | Backend | Result |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for step in summary["steps"]:
        values = [
            step["step"],
            *(step["layer_status"].get(layer, "not_applicable") for layer in LAYERS),
            step["result"],
        ]
        lines.append("| " + " | ".join(values) + " |")
    for step in summary["steps"]:
        if "docs_scope" in step:
            lines.extend(
                [
                    "",
                    f"{step['step']} docs: {step['docs_scope']}; "
                    f"historical contracts: {step['contract_scope']}",
                ]
            )
        if checks := step.get("checks"):
            lines.extend(
                [
                    "",
                    f"### {step['step']} checks",
                    "",
                    "| Check | Layer | Status | Seconds | Prerequisites | Execution |",
                    "| --- | --- | --- | ---: | --- | --- |",
                ]
            )
            for name, result in checks.items():
                spec = step.get("check_plan", {}).get(name, {})
                needs = ", ".join(spec.get("needs", [])) or "—"
                execution = "Overlap eligible" if spec.get("overlap") else "Foreground"
                lines.append(
                    f"| {name} | {spec.get('layer', '—')} | {result['status']} | "
                    f"{result['duration_seconds']:.1f} | {needs} | {execution} |"
                )
        if plan := step.get("model_collections"):
            lines.append(
                f"Requested: {plan['requested']}; effective: {plan['effective']}; "
                f"risk: {plan['escalation'] or plan['reason']}"
            )
        if step.get("source_feedback"):
            lines.append("Source feedback uses the prepared tooling interpreter.")
        if step.get("aggregate_tooling") is False:
            lines.append(
                "Aggregate tooling deferred; affected modules run independently."
            )
        if execution := step.get("native_execution_plan"):
            lines.append(
                f"Native execution plan: {execution['workers']} workers; "
                f"{execution['reason']}"
            )
        if batch := step.get("native_batch"):
            lines.extend(
                [
                    "",
                    f"{step['step']} native runtime mode: {batch['mode']}; "
                    f"{batch['batch_container_starts']} batch containers, "
                    f"{batch['observed_cli_launches']} observed CLI launches, "
                    f"{batch['duration_seconds']:.1f}s session wall time.",
                ]
            )
    text = "\n".join(lines) + "\n"
    print(text, end="", flush=True)
    if path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(path).open("a", encoding="utf-8") as stream:
            stream.write(text)
