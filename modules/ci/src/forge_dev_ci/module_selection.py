"""Select independently tested modules from exact PR changes."""

import json
import os
import subprocess
from pathlib import Path

import yaml

from forge_dev_tools.build_request import read_build_request
from forge_dev_tools.change_paths import changed_paths
from forge_dev_tools.module_selection import (
    execution_matrix,
    load_modules,
    manual_selection,
    resolve_module_request,
    resolve_static_owners,
    select_modules,
)


def resolved_matrix(root: Path) -> None:
    """Execute the new request contract without independently expanding owners."""
    from forge_dev_ci.pr_followup import plan_digest

    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    tree = subprocess.check_output(
        ["git", "rev-parse", "HEAD^{tree}"], cwd=root, text=True
    ).strip()
    parent = os.environ.get("PARENT_RUN", "")
    modules = load_modules(root)
    if parent:
        plan = json.loads(
            (Path(os.environ["RUNNER_TEMP"]) / "parent-test-plan.json").read_text(
                encoding="utf-8"
            )
        )
        digest = plan_digest(plan)
        if (
            digest != os.environ.get("PARENT_PLAN_DIGEST")
            or plan["source_sha"] != source or plan["tree_sha"] != tree
            or f"{plan['run_id']}:{plan['run_attempt']}" != parent
        ):
            raise ValueError("Package plan differs from the verified checkout")
        selected = tuple(plan["module_names"])
        static = tuple(plan["module_static_names"])
        mode = plan["module_mode"]
    else:
        branch = os.environ["GITHUB_REF_NAME"]
        if source != os.environ["GITHUB_SHA"]:
            raise ValueError("Manual package checkout differs from dispatch")
        request = read_build_request(root, branch, allow_modules=True)
        if "steps" in request or request.get("pages_preview", False):
            raise ValueError("Use the software workflow for a combined request")
        selected = resolve_module_request(modules, request["modules"])
        mode = "source"
        config = yaml.safe_load((root / "ci.yml").read_text(encoding="utf-8"))
        static = resolve_static_owners(modules, config, "draft", selected)
        digest = plan_digest({
            "request": request, "source_sha": source, "tree_sha": tree,
            "module_names": list(selected), "module_static_names": list(static),
            "module_mode": mode,
        })
    owners = tuple(sorted(set(selected) | set(static)))
    if not owners or any(name not in modules for name in owners):
        raise ValueError("No valid package owners selected")
    matrix = execution_matrix(
        modules, owners, mode=mode, suite_owners=selected, static_owners=static
    )
    record = {
        "schema": 1, "parent_run": parent, "plan_digest": digest,
        "source_sha": source, "tree_sha": tree,
        "module_run_id": int(os.environ["GITHUB_RUN_ID"]),
        "module_run_attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
        "module_names": list(selected), "module_static_names": list(static),
        "module_mode": mode,
    }
    output = root / "build"
    output.mkdir(exist_ok=True)
    (output / "module-plan.json").write_text(json.dumps(record), encoding="utf-8")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        stream.write(f"source={source}\n")
        stream.write(f"plan_digest={digest}\n")
        stream.write(f"matrix={json.dumps({'include': matrix})}\n")
    print(f"Package suites: {', '.join(selected)}; static: {', '.join(static)} ({mode})", flush=True)


def main() -> None:
    """Emit the supplemental CI matrix without altering primary qualification."""
    root = Path.cwd()
    if os.environ.get("MODULE_PLAN_MODE") == "resolved":
        resolved_matrix(root)
        return
    modules = load_modules(root)
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    event_name = os.environ["GITHUB_EVENT_NAME"]
    mode = "installed"
    if event_name == "workflow_dispatch" and os.environ.get("PARENT_RUN"):
        event = {"pull_request": {
            "base": {"sha": os.environ["PR_BASE_SHA"]},
            "head": {"sha": os.environ["PR_HEAD_SHA"]},
        }}
        paths = changed_paths(root, event)
        mode = (
            "source" if os.environ["PR_DRAFT"] == "true" and "build.yml" not in paths
            else "installed"
        )
        selected = select_modules(modules, paths)
    elif event_name == "workflow_dispatch":
        selected = manual_selection(modules, event.get("inputs", {}).get("module", "all"))
    else:
        paths = changed_paths(root, event) if event_name == "pull_request" else None
        if (
            event_name == "pull_request"
            and event["pull_request"].get("draft")
            and paths is not None
            and "build.yml" not in paths
        ):
            mode = "source"
        print("Exact changed paths:" if paths is not None else "Uncertain diff: all")
        for path in paths or ():
            print(repr(path))
        if (
            event_name == "pull_request"
            and event["pull_request"].get("draft")
            and event.get("action") == "synchronize"
            and all(
                path.endswith(".md")
                for path in changed_paths(root, event, incremental=True)
            )
        ):
            print("Markdown-only Draft update: no repeated module tests")
            selected = ()
        else:
            selected = select_modules(modules, paths)
    if os.environ.get("CR0457_STATIC_VALIDATION") == "1":
        mode = "installed"
    matrix = execution_matrix(modules, selected, mode=mode)
    print(f"Module test mode: {mode}")
    print(f"Selected independent modules: {', '.join(selected) or 'none'}")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"run={str(bool(matrix)).lower()}\n")
        output.write(f"matrix={json.dumps({'include': matrix})}\n")


if __name__ == "__main__":
    main()
