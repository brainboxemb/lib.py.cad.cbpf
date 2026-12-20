"""Publish qualified evidence using Git trees, not a historical checkout."""

import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

from forge_dev_tools.evidence import adopted_qualification
from forge_dev_tools.evidence_archive import plan_digest
from forge_dev_tools.layout import active_step_name, revision_step
from forge_dev_tools.selection import RunSelection, select


def main() -> None:
    """Emit the immutable evidence SHA for independent downstream jobs."""
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--accept-step", action="store_true")
    mode.add_argument("--integrated", action="store_true")
    parser.add_argument("--publication-context", type=Path)
    args = parser.parse_args()
    if args.publication_context and not args.integrated:
        parser.error("Publication context requires --integrated")
    if args.integrated:
        origin = (
            json.loads(args.publication_context.read_text(encoding="utf-8"))
            if args.publication_context
            else None
        )
        publish_integrated(Path.cwd(), origin=origin)
        return
    print(
        publish(
            Path.cwd(),
            os.environ["GITHUB_REF_NAME"],
            os.environ["GITHUB_SHA"],
            accept_step=args.accept_step,
        )
    )


def publish_integrated(repo: Path, *, origin: dict[str, Any] | None = None) -> None:
    """Publish the integrated revision and report its explicit acceptance intent."""
    current = revision_step(repo, "HEAD")
    previous = revision_step(repo, "HEAD^1")
    if current is None:
        raise ValueError("Integrated revision has no active milestone")
    branch = origin["ref"] if origin is not None else os.environ["GITHUB_REF_NAME"]
    source = origin["source_sha"] if origin is not None else os.environ["GITHUB_SHA"]
    accept = current != previous
    required_snapshot = None
    if accept and branch == "dev":
        parents = _git(repo, "show", "-s", "--format=%P", "HEAD").split()
        if len(parents) == 2 and revision_step(repo, parents[1]) == current:
            # A synchronized promotion has the old MAIN step as first parent
            # and the already accepted DEV step as second parent.
            required_snapshot = _snapshot_ref(repo, f"refs/tags/snapshot/{current}")
            if required_snapshot is None:
                raise ValueError("Synchronized DEV milestone has no archived snapshot")
            accept = False
    evidence = publish(
        repo,
        branch,
        source,
        accept_step=accept,
        required_snapshot=required_snapshot,
        origin=origin,
    )
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        output.write(f"evidence_sha={evidence}\n")
        output.write(f"accept_step={str(accept).lower()}\n")
        output.write(f"step={current}\n")


def publish(
    repo: Path,
    branch: str,
    source: str,
    *,
    accept_step: bool | None = None,
    required_snapshot: str | None = None,
    origin: dict[str, Any] | None = None,
) -> str:
    """Extend the observed build branch without rewriting any historical step."""
    repo = repo.resolve()
    if branch not in {"main", "dev"} or not re.fullmatch(r"[0-9a-f]{40}", source):
        raise ValueError("Invalid publication source")
    names, separate_modules = _evidence_steps(
        repo, branch, source, accept_step=accept_step, origin=origin
    )
    source_ref = f"refs/heads/{branch}"
    target_ref = f"refs/heads/build/{branch}"
    refs = (source_ref, target_ref)
    expected = _remote_refs(repo, refs)
    if expected.get(source_ref) != source or _git(repo, "rev-parse", "HEAD") != source:
        raise RuntimeError("Publication source moved")
    parent = expected.get(target_ref)
    modern = active_step_name(repo) is not None
    if modern and accept_step is None:
        raise ValueError("Explicit step acceptance intent required")
    ordinary = modern and not accept_step
    tag_ref = (
        f"refs/tags/snapshot/{names[0]}"
        if branch == "dev" and modern and len(names) == 1
        else None
    )
    frozen = _snapshot_ref(repo, tag_ref) if tag_ref else None
    if required_snapshot is not None and (not ordinary or frozen != required_snapshot):
        raise ValueError(
            "Required archived snapshot differs during current publication"
        )
    if parent:
        _git(repo, "fetch", "--depth=1", "--no-tags", "origin", target_ref)
        if _git(repo, "rev-parse", "FETCH_HEAD") != parent:
            raise RuntimeError("Publication target moved during fetch")
    if frozen:
        accepted = _verify_frozen_evidence(repo, names[0], frozen, parent)
        if accept_step:
            if source != accepted:
                raise ValueError(
                    "Cannot accept a different source for an archived step"
                )
            return ""
    git_dir = _git(repo, "rev-parse", "--absolute-git-dir")
    build = repo / "build"
    with tempfile.TemporaryDirectory(prefix="forge-evidence-") as directory:
        env = {
            **os.environ,
            "GIT_INDEX_FILE": str(Path(directory) / "index"),
            "GIT_AUTHOR_NAME": "github-actions[bot]",
            "GIT_AUTHOR_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
            "GIT_COMMITTER_NAME": "github-actions[bot]",
            "GIT_COMMITTER_EMAIL": (
                "41898282+github-actions[bot]@users.noreply.github.com"
            ),
        }
        # Build a tree of just this run, independent of the historical index.
        run_env = {**env, "GIT_INDEX_FILE": str(Path(directory) / "run-index")}
        _git(repo, "read-tree", "--empty", env=run_env)
        _git(
            build,
            f"--git-dir={git_dir}",
            f"--work-tree={build}",
            "add",
            "-f",
            "-A",
            "--",
            *names,
            env=run_env,
        )
        run_tree = _git(repo, "write-tree", env=run_env)
        module_tree = None
        if separate_modules:
            _git(repo, "read-tree", "--empty", env=run_env)
            _git(
                build,
                f"--git-dir={git_dir}",
                f"--work-tree={build}",
                "add",
                "-f",
                "-A",
                "--",
                "module-evidence",
                env=run_env,
            )
            combined = _git(repo, "write-tree", env=run_env)
            module_tree = _git(repo, "rev-parse", f"{combined}:module-evidence")
        _git(repo, "read-tree", parent or "--empty", env=env)
        _git(
            repo,
            "rm",
            "-r",
            "-f",
            "--cached",
            "--ignore-unmatch",
            "current",
            env=env,
        )
        if ordinary:
            _git(repo, "read-tree", "--prefix=current/", run_tree, env=env)
        else:
            for name in names:
                _git(
                    repo,
                    "rm",
                    "-r",
                    "-f",
                    "--cached",
                    "--ignore-unmatch",
                    name,
                    env=env,
                )
                step_tree = _git(repo, "rev-parse", f"{run_tree}:{name}")
                _git(repo, "read-tree", f"--prefix={name}/", step_tree, env=env)
        if module_tree is not None:
            destination = f"module-evidence/{'current' if ordinary else names[0]}"
            if not ordinary and parent:
                previous_tree = _git(repo, "ls-tree", parent, "--", destination)
                if previous_tree and previous_tree.split()[2] != module_tree:
                    raise ValueError("Cannot replace accepted package evidence")
            _git(
                repo,
                "rm",
                "-r",
                "-f",
                "--cached",
                "--ignore-unmatch",
                *dict.fromkeys(("module-evidence/current", destination)),
                env=env,
            )
            _git(repo, "read-tree", f"--prefix={destination}/", module_tree, env=env)
        tree = _git(repo, "write-tree", env=env)
        unchanged = parent and tree == _git(repo, "rev-parse", f"{parent}^{{tree}}")
        if unchanged:
            commit = parent
        else:
            parents = ("-p", parent) if parent else ()
            commit = _git(
                repo,
                "commit-tree",
                tree,
                *parents,
                "-m",
                f"build: qualify {branch} at {source}",
                env=env,
            )
    if _remote_refs(repo, refs) != expected:
        raise RuntimeError("Publication source or target moved")
    if tag_ref and _snapshot_ref(repo, tag_ref) != frozen:
        raise RuntimeError("Milestone archived during publication")
    if not unchanged:
        # The new commit is always a direct child of parent. The exact lease
        # only prevents a concurrent publisher from changing that parent.
        _git(
            repo,
            "push",
            f"--force-with-lease={target_ref}:{parent or ''}",
            "origin",
            f"{commit}:{target_ref}",
        )
    assert commit is not None
    return commit


def _snapshot_ref(repo: Path, ref: str) -> str | None:
    result = _git(repo, "ls-remote", "--refs", "origin", ref)
    if not result:
        return None
    sha, actual = result.split()
    if actual != ref or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid immutable snapshot reference")
    return sha


def _verify_frozen_evidence(
    repo: Path, step: str, snapshot: str, evidence: str | None
) -> str:
    """Verify the retained historical source and primary evidence."""
    if not evidence:
        raise ValueError("Archived milestone has no published evidence")
    _git(repo, "fetch", "--depth=2", "--no-tags", "origin", snapshot)
    parents = _git(repo, "show", "-s", "--format=%P", snapshot).split()
    if len(parents) != 2:
        raise ValueError("Expected accepted milestone archive")
    accepted = parents[1]
    if _git(repo, "rev-parse", f"{snapshot}^{{tree}}") != _git(
        repo, "rev-parse", f"{accepted}^{{tree}}"
    ):
        raise ValueError("Archive source tree differs")
    manifest = json.loads(_git(repo, "show", f"{evidence}:{step}/manifest.json"))
    if (
        manifest.get("source_sha") != accepted
        or manifest.get("step") != step
        or manifest.get("branch") != "dev"
        or manifest.get("exploratory") is not False
        or manifest.get("result") != "passed"
        or manifest.get("native_scope") != "primary"
        or manifest.get("gates")
        != dict.fromkeys(("static", "unit", "integration", "docs", "backend"), "passed")
    ):
        raise ValueError("Archived evidence provenance differs")
    return accepted


def _validate_origin(
    repo: Path, branch: str, source: str, origin: dict[str, Any]
) -> None:
    """Check the verified producer identity against the accepted checkout."""
    if (
        origin.get("schema") != 1
        or origin.get("ref") != branch
        or origin.get("source_sha") != source
        or origin.get("head_sha") != source
        or origin.get("event") not in {"push", "workflow_dispatch"}
        or origin.get("pr") is not None
        or origin.get("draft") is not False
        or not isinstance(origin.get("repository"), str)
        or not origin["repository"]
        or any(
            type(origin.get(key)) is not int or origin[key] < 1
            for key in ("run_id", "run_attempt")
        )
        or origin.get("tree_sha") != _git(repo, "rev-parse", "HEAD^{tree}")
        or origin.get("base_sha") != _git(repo, "rev-parse", "HEAD^1")
    ):
        raise ValueError("Publication origin differs from accepted source")


def _validate_module_evidence(
    repo: Path, selection: RunSelection, origin: dict[str, Any] | None
) -> None:
    """Bind the trusted receiver's package reports to the current product plan."""
    if origin is None:
        raise ValueError(
            "Separate package checks require a verified publication origin"
        )
    root = repo / "build/module-evidence"
    plan = json.loads((root / "test-plan.json").read_text(encoding="utf-8"))
    if (
        plan != origin
        or plan["steps"] != selection.steps
        or plan["module_names"] != list(selection.module_names)
        or plan["module_static_names"] != list(selection.module_static_names)
        or plan["module_mode"] != "installed"
        or plan["request_source"] != "ci.yml"
        or plan["library_tests"]
        or any(path.is_symlink() for path in (root, *root.rglob("*")))
    ):
        raise ValueError("Publication package scope differs from permanent policy")
    owners = set(selection.module_names) | set(selection.module_static_names)
    expected_files = {"test-plan.json"}
    if owners:
        matrix = json.loads((root / "module-plan.json").read_text(encoding="utf-8"))
        if (
            matrix["parent_run"] != f"{plan['run_id']}:{plan['run_attempt']}"
            or matrix["plan_digest"] != plan_digest(plan)
            or matrix["source_sha"] != plan["source_sha"]
            or matrix["tree_sha"] != plan["tree_sha"]
            or matrix["module_names"] != plan["module_names"]
            or matrix["module_static_names"] != plan["module_static_names"]
            or matrix["module_mode"] != "installed"
        ):
            raise ValueError("Published package matrix differs from the verified plan")
        expected_files.update(("module-plan.json", "artifacts.json"))
        for owner in owners:
            prefix = f"owners/{owner}/"
            expected_files.add(prefix + "result.json")
            if owner in selection.module_static_names:
                expected_files.add(prefix + "static.log")
            if owner in selection.module_names:
                reports = [
                    prefix + owner + extension
                    for extension in (".xml", ".log")
                    if (root / (prefix + owner + extension)).is_file()
                ]
                if len(reports) != 1:
                    raise ValueError(f"Missing exact package report: {owner}")
                expected_files.add(reports[0])
    actual = {
        path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()
    }
    if expected_files != actual:
        raise ValueError("Package publication file inventory differs")


def _evidence_steps(
    repo: Path,
    branch: str,
    source: str,
    *,
    accept_step: bool | None = None,
    origin: dict[str, Any] | None = None,
) -> tuple[list[str], bool]:
    if origin is not None:
        _validate_origin(repo, branch, source, origin)
    build = repo / "build"
    summary = json.loads((build / "summary.json").read_text(encoding="utf-8"))
    adoption_paths = list(build.glob("step*/adoption.json"))
    execution_source = source
    execution_branch = branch
    if adoption_paths:
        if (
            branch != "dev"
            or accept_step is not False
            or len(adoption_paths) != 1
            or summary.get("scope") != "active-step"
            or (
                origin is None
                and (
                    os.environ.get("GITHUB_ACTIONS") != "true"
                    or os.environ.get("GITHUB_EVENT_NAME") != "workflow_dispatch"
                    or os.environ.get("GITHUB_RUN_ATTEMPT") != "1"
                    or os.environ.get("GITHUB_REF_NAME") != "dev"
                    or os.environ.get("GITHUB_SHA") != source
                )
            )
            or (
                origin is not None
                and (
                    origin["event"] != "workflow_dispatch" or origin["run_attempt"] != 1
                )
            )
        ):
            raise ValueError(
                "Adoption is restricted to ordinary current DEV publication"
            )
        path = adoption_paths[0]
        record = json.loads(path.read_text(encoding="utf-8"))
        manifest = json.loads((path.parent / "manifest.json").read_text())
        verification = json.loads((path.parent / "tests/verification.json").read_text())
        identity = adopted_qualification(manifest, verification, record)
        if (
            identity["source_sha"] != source
            or record["validation_run_id"]
            != (
                origin["run_id"]
                if origin is not None
                else int(os.environ["GITHUB_RUN_ID"])
            )
            or record["binding"]["repository"]
            != (
                origin["repository"]
                if origin is not None
                else os.environ["GITHUB_REPOSITORY"]
            )
            or record["binding"]["tree"] != _git(repo, "rev-parse", "HEAD^{tree}")
            or record["binding"]["base_sha"] != _git(repo, "rev-parse", "HEAD^1")
            or revision_step(repo, "HEAD^1") != path.parent.name
            or revision_step(repo, "HEAD") != path.parent.name
        ):
            raise ValueError("Adoption does not apply to this publication source")
        expected = set(manifest["artifacts"])
        actual = {
            file.relative_to(path.parent).as_posix()
            for file in path.parent.rglob("*")
            if file.is_file()
        }
        setup = record["setup_checks"]
        if (
            len(expected) != len(manifest["artifacts"])
            or actual != expected | {"manifest.json", "adoption.json"}
            or {"manifest.json", "adoption.json"} & expected
            or any(file.is_symlink() for file in path.parent.rglob("*"))
            or not setup
            or any(result["status"] != "passed" for result in setup.values())
            or record["environment"]["runner"]["GITHUB_WORKFLOW_SHA"] != source
            or json.loads((path.parent / "runtime.json").read_text())
            != verification["runtime"]
        ):
            raise ValueError("Incomplete adopted publication evidence")
        execution_source = identity["execution_source_sha"]
        execution_branch = identity["execution_branch"]
    if (
        summary.get("source_sha") != execution_source
        or summary.get("mode") != "qualification"
        or summary.get("result") != "passed"
        or summary.get("scope") not in {"active-step", "all-steps"}
    ):
        raise ValueError("Invalid qualification summary")
    selection = select(
        repo, branch, False, active_step=summary["scope"] == "active-step"
    )
    if selection.module_policy:
        _validate_module_evidence(repo, selection, origin)
    names = sorted(selection.steps)
    rows = summary["steps"]
    if (
        sorted(row["step"] for row in rows) != names
        or sorted(path.name for path in build.glob("step*")) != names
    ):
        raise ValueError("Qualification evidence inventory differs from selection")
    for row in rows:
        name = row["step"]
        manifest = json.loads(
            (build / name / "manifest.json").read_text(encoding="utf-8")
        )
        if (
            manifest != row
            or manifest["branch"] != execution_branch
            or manifest["source_sha"] != execution_source
            or manifest["exploratory"] is not False
            or manifest["result"] != "passed"
            or manifest["gates"] != dict.fromkeys(selection.steps[name], "passed")
        ):
            raise ValueError(f"Unqualified evidence: {name}")
    return names, selection.module_policy


def _remote_refs(repo: Path, refs: tuple[str, str]) -> dict[str, str]:
    lines = _git(repo, "ls-remote", "--heads", "origin", *refs)
    return {ref: sha for sha, ref in (line.split() for line in lines.splitlines())}


def _git(repo: Path, *args: str, env: dict[str, str] | None = None) -> str:
    return subprocess.check_output(["git", *args], cwd=repo, env=env, text=True).strip()


if __name__ == "__main__":
    main()
