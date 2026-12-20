"""Select independently tested modules from exact PR changes."""

import json
import os
from pathlib import Path

from forge_dev_tools.change_paths import changed_paths
from forge_dev_tools.module_selection import (
    execution_matrix,
    load_modules,
    manual_selection,
    select_modules,
)


def main() -> None:
    """Emit the supplemental CI matrix without altering primary qualification."""
    root = Path.cwd()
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
    matrix = execution_matrix(modules, selected, mode=mode)
    print(f"Module test mode: {mode}")
    print(f"Selected independent modules: {', '.join(selected) or 'none'}")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"run={str(bool(matrix)).lower()}\n")
        output.write(f"matrix={json.dumps({'include': matrix})}\n")


if __name__ == "__main__":
    main()
