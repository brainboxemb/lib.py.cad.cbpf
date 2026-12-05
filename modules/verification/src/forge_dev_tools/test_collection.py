"""Opt-in pytest collection inventory; never run or select tests."""

import ast
import json
import subprocess
from pathlib import Path
from typing import Any

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register a diagnostic-only output option."""
    parser.addoption("--inventory-output", type=Path, default=None)


def pytest_configure(config: pytest.Config) -> None:
    """Reject execution mode and stale output before collection."""
    output = config.getoption("inventory_output")
    if output is None:
        return
    if not config.option.collectonly:
        raise pytest.UsageError("--inventory-output requires --collect-only")
    if output.exists():
        raise pytest.UsageError("Inventory output already exists; choose a fresh path")


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    """Record final selected collection only after successful collection."""
    output = session.config.getoption("inventory_output")
    if output is None or exitstatus != pytest.ExitCode.OK:
        return
    report = collection_inventory(session)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")


def collection_inventory(session: pytest.Session) -> dict[str, Any]:
    """Describe exact nodes, pytest fixture closure and static module imports."""
    root = session.config.rootpath
    modules: dict[str, Any] = {}
    nodes = []
    for item in session.items:
        path = item.path
        source = path.relative_to(root).as_posix()
        if source not in modules:
            imports = _imports(path)
            modules[source] = {
                "imports": imports,
                "cross_test_import_candidates": [
                    name for name in imports if _test_import_candidate(name)
                ],
            }
        callspec = getattr(item, "callspec", None)
        nodes.append(
            {
                "nodeid": item.nodeid,
                "source": source,
                "fixture_closure": sorted(set(getattr(item, "fixturenames", []))),
                "parameters": sorted(callspec.params) if callspec is not None else [],
            }
        )
    if len({node["nodeid"] for node in nodes}) != len(nodes):
        raise ValueError("Duplicate collected node IDs")
    return {
        "schema": 1,
        "kind": "selected_collection",
        "source_sha": _git(root, "rev-parse", "HEAD"),
        "git_status": _git(root, "status", "--porcelain"),
        "args": list(session.config.invocation_params.args),
        "nodes": nodes,
        "modules": modules,
    }


def _imports(path: Path) -> list[str]:
    """List syntactic imports, not resolved call or verification relationships."""
    tree = ast.parse(path.read_bytes(), filename=str(path))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            prefix = "." * node.level + (node.module or "")
            separator = "." if node.module else ""
            names.update(f"{prefix}{separator}{alias.name}" for alias in node.names)
    return sorted(names)


def _test_import_candidate(name: str) -> bool:
    parts = name.lstrip(".").split(".")
    return any(part.startswith("test_") for part in parts) and (
        name.startswith(".")
        or parts[0].startswith("test_")
        or parts[0] == "tests"
        or parts[:2] == ["tools", "tests"]
    )


def _git(root: Path, *args: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", *args], cwd=root, text=True, stderr=subprocess.DEVNULL, timeout=5
        ).strip()
    except (OSError, subprocess.SubprocessError):
        return None
