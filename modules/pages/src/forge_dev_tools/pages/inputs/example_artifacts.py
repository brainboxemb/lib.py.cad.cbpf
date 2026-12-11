"""Resolve declared example artifact identities from exact API inventories."""

import json
import re
from dataclasses import dataclass
from typing import Any

from forge_dev_tools.pages.git_source import GitSource, source_prefix


@dataclass(frozen=True)
class ExampleResult:
    """One historical case and its retained source and observed evidence."""

    case: str
    artifacts: dict[str, str]
    source_path: str | None
    code: str | None
    verification: dict[str, Any]


def read_model_results(
    reader: GitSource,
    step: str,
    source: str | None,
    files: set[str],
    build: str | None,
    evidence: set[str],
) -> list[ExampleResult]:
    """Read the exact historical model inventory in its existing display order."""
    prefix = f"{step}/examples/"
    models: dict[str, dict[str, str]] = {}
    for path in sorted(evidence) if build else []:
        if path.startswith(prefix):
            case, separator, artifact = path.removeprefix(prefix).partition("/")
            if separator:
                if case.startswith("stub_"):
                    case = case.removeprefix("stub_")
                    artifact = f"stub/{artifact}"
                models.setdefault(case, {})[artifact] = path

    sources: dict[str, str] = {}
    cases = read_example_cases(reader, build, step, step, evidence) if build else {}
    examples_prefix = f"{source_prefix(step, files)}examples/"
    for path in sorted(files) if source else []:
        if path.startswith(examples_prefix) and path.endswith("/model.py"):
            relative = path.removeprefix(examples_prefix)
            case = cases.get(
                f"examples/{relative}",
                relative.removesuffix("model.py").rstrip("/"),
            )
            sources[case] = path
            models.setdefault(case, {})

    results = []
    for case in sorted(
        models,
        key=lambda name: (
            "preview.png" not in models[name],
            sources.get(name) != f"{examples_prefix}model.py",
            name,
        ),
    ):
        artifacts = models[case]
        source_path = sources.get(case)
        report = (
            json.loads(reader.read(build, artifacts["verification.json"]))
            if build and "verification.json" in artifacts
            else {}
        )
        code = reader.read(source, source_path) if source and source_path else None
        results.append(ExampleResult(case, artifacts, source_path, code, report))
    return results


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
        match = re.fullmatch(r"\.\./examples/((?:[A-Za-z0-9_-]+/)*)ir\.json", target)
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
