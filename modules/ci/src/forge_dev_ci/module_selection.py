"""Select independently tested modules from exact PR changes."""

import json
import os
from pathlib import Path

from forge_dev_ci.classify import changed_paths
from forge_dev_tools.module_selection import (
    Module,
    execution_matrix as resolved_matrix,
    load_modules,
    manual_selection,
    select_modules,
)


def execution_matrix(modules: dict[str, Module], selected: tuple[str, ...]) -> list[dict[str, str]]:
    """Retain the stable workflow's matrix fields until promotion."""
    return [
        {key: value for key, value in row.items() if key != "mode"}
        for row in resolved_matrix(modules, selected)
    ]


def main() -> None:
    """Emit the supplemental CI matrix without altering primary qualification."""
    root = Path.cwd()
    modules = load_modules(root)
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    event_name = os.environ["GITHUB_EVENT_NAME"]
    if event_name == "workflow_dispatch":
        selected = manual_selection(modules, event.get("inputs", {}).get("module", "all"))
    else:
        paths = changed_paths(root, event) if event_name == "pull_request" else None
        print("Exact changed paths:" if paths is not None else "Uncertain diff: all")
        for path in paths or ():
            print(repr(path))
        selected = select_modules(modules, paths)
    matrix = execution_matrix(modules, selected)
    print(f"Selected independent modules: {', '.join(selected) or 'none'}")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"run={str(bool(matrix)).lower()}\n")
        output.write(f"matrix={json.dumps({'include': matrix})}\n")


if __name__ == "__main__":
    main()
