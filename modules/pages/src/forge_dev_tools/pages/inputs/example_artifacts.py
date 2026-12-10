"""Resolve declared example artifact identities from exact API inventories."""

import json
import re
from typing import Any

from forge_dev_tools.pages.git_source import GitSource


def example_cases(data: dict[str, Any], step: str) -> dict[str, str]:
    """Return source-to-artifact directory declarations without guessing aliases."""
    if data.get("schema") != 1 or data.get("step") != step:
        raise ValueError("Invalid API evidence metadata")
    cases: dict[str, str] = {}
    for symbol in data["symbols"]:
        filename = symbol.get("example", "")
        target = symbol.get("ir_evidence", "")
        if not isinstance(filename, str) or not isinstance(target, str):
            continue
        if not re.fullmatch(r"examples/(?:[A-Za-z0-9_-]+/)*model\.py", filename):
            continue
        match = re.fullmatch(
            r"\.\./examples/((?:[A-Za-z0-9_-]+/)*)ir\.json", target
        )
        if match is None:
            continue
        case = match[1].rstrip("/")
        if filename in cases and cases[filename] != case:
            raise ValueError(f"Conflicting artifact identities for {filename}")
        cases[filename] = case
    return cases


def read_example_cases(
    source: GitSource, build: str, step: str, root: str, evidence: set[str]
) -> dict[str, str]:
    """Read only the API inventory belonging to the selected build and step."""
    path = f"{root}/docs/api.json"
    if path not in evidence:
        return {}
    return example_cases(json.loads(source.read(build, path)), step)
