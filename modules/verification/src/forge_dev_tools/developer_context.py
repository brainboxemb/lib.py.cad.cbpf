"""Pilot: task-oriented developer context from canonical current sources."""

import argparse
import json
import re
import subprocess
from collections.abc import Iterable
from copy import deepcopy
from pathlib import Path
from typing import Any
from urllib.parse import quote

import griffe
import yaml

from forge_dev_tools.evidence import adopted_qualification
from forge_dev_tools.layout import documentation_root, package_name, step_name
from forge_dev_tools.modeling_api import (
    api_metadata_path,
    load_contract,
    load_geometry_contract,
    specification_api_ids,
)
from forge_dev_tools.specifications import load_specifications
from forge_dev_tools.test_layout import layered, review_inventory
from forge_dev_tools.verification_links import declarations


class UnmappedContext(ValueError):
    """No known declaration for the requested identifier or source."""


def main() -> None:
    """Read current contracts, without a native build or product import."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument(
        "--id",
        required=True,
        help="API ID, family, symbol, source path or SPEC/BKS/VER/TEST/node ID",
    )
    parser.add_argument(
        "--format",
        choices=("md", "md-grouped", "json", "json-compact", "yaml"),
        default="md",
    )
    parser.add_argument("--view", choices=("index", "full"), default="full")
    parser.add_argument("--scope", choices=("family", "direct"), default="family")
    parser.add_argument(
        "--links",
        action="store_true",
        help="Link Markdown sources to clean Git revision",
    )
    parser.add_argument("--evidence", type=Path, help="Optional retained step evidence")
    args = parser.parse_args()
    context = source_context(
        args.root.resolve(), args.id, evidence=args.evidence, scope=args.scope
    )
    print(
        render_context(
            project_context(context, args.view), args.format, links=args.links
        ),
        end="",
    )


def source_context(
    root: Path,
    query: str,
    *,
    evidence: Path | None = None,
    scope: str = "family",
) -> dict[str, Any]:
    """Resolve one bounded task neighborhood from the actual source checkout."""
    identity = checkout_identity(root)
    inventory = load_context_inventory(root)
    result = context_from_inventory(
        root, query, inventory, identity, evidence=evidence, scope=scope
    )
    if identity != checkout_identity(root):
        raise RuntimeError("Checkout identity changed while generating context")
    return result


def load_context_inventory(
    root: Path,
) -> tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]]:
    """Extract canonical API, contracts and declarations once for all task views."""
    operations = load_contract(root)
    geometry = load_geometry_contract(root)
    specs = load_specifications(root, specification_api_ids(root, operations))
    specs = specs or {"families": [], "backends": [], "verifications": []}
    tests = declarations(root, {row["id"] for row in specs["verifications"]})
    return _api_records(root, operations, geometry), specs, tests


def context_from_inventory(
    root: Path,
    query: str,
    inventory: tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]],
    identity: dict[str, Any],
    *,
    evidence: Path | None = None,
    scope: str = "family",
    source_index: dict[str, dict[str, list[int]]] | None = None,
) -> dict[str, Any]:
    """Project a task without repeating whole-inventory extraction."""
    api, specs, tests = inventory
    try:
        result = select_context(query, api, specs, tests, scope=scope)
    except UnmappedContext:
        result = _unmapped_context(root, query, scope)
    result = deepcopy(result)
    result["revision"] = identity
    result["requirements"] = _requirements(root, result["specifications"])
    _source_lines(root, result, source_index)
    result["reading"] = _reading(root)
    result["evidence"] = _evidence(evidence, identity, result["tests"])
    return result


def checkout_identity(root: Path) -> dict[str, Any]:
    """Identify the exact source checkout and optional GitHub repository."""

    def git(*args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

    if Path(git("rev-parse", "--show-toplevel")).resolve() != root:
        raise ValueError("Context root must be the exact Git checkout root")
    identity = {
        "step": step_name(root),
        "source_sha": git("rev-parse", "HEAD"),
        "dirty": bool(git("status", "--porcelain", "--untracked-files=normal")),
    }
    origin = subprocess.run(
        ["git", "remote", "get-url", "origin"],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )
    match = re.fullmatch(
        r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
        r"([a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+?)(?:\.git)?",
        origin.stdout.strip(),
    )
    if origin.returncode == 0 and match:
        identity["repository_url"] = "https://github.com/" + match.group(1)
    return identity


def select_context(
    query: str,
    api: list[dict[str, Any]],
    specs: dict[str, Any],
    tests: list[dict[str, Any]],
    *,
    scope: str = "family",
) -> dict[str, Any]:
    """Select a bounded family neighborhood or direct declared relationships."""
    if scope not in ("family", "direct"):
        raise ValueError(f"Unknown context scope: {scope}")
    api_seeds = {
        row["id"]
        for row in api
        if query in (row["id"], row.get("source"))
        or any(
            query in (item["symbol"], item.get("source"))
            for item in row["implementation"]
        )
    }
    if len(api_seeds) > 1:
        raise ValueError(
            "Ambiguous public source; choose an API ID: " + ", ".join(sorted(api_seeds))
        )
    family_seeds = {
        row["key"] for row in specs["families"] if query in (row["key"], row["source"])
    }
    node = query.partition("[")[0] if "::" in query else query
    test_seeds = {
        row["id"]
        for row in tests
        if node in (row["id"], row["source"], f"{row['source']}::{row['function']}")
    }
    direct = {
        row["id"]
        for row in specs["verifications"]
        if query in (row["id"], row.get("source"))
        or (scope == "direct" and api_seeds.intersection(row["verifies"]))
        or any(
            test["id"] in test_seeds and row["id"] in test["verifies"] for test in tests
        )
    }
    contract_seeds = {
        row["id"]
        for family in specs["families"]
        for row in family["specifications"]
        if query == row["id"]
    } | {
        row["id"]
        for row in specs["backends"]
        if query in (row["id"], row.get("source"))
    }
    if not (api_seeds or family_seeds or test_seeds or direct or contract_seeds):
        raise UnmappedContext(f"No mapped context for {query}; impact is unknown")
    direct_targets = contract_seeds | {
        target
        for row in specs["verifications"]
        if row["id"] in direct
        for target in row["verifies"]
    }
    direct_targets.update(
        target
        for row in specs["backends"]
        if row["id"] in direct_targets
        for target in row["realizes"]
    )
    families = [
        row
        for row in specs["families"]
        if row["key"] in family_seeds
        or set(row["api"]).intersection(api_seeds | direct_targets)
        or any(clause["id"] in direct_targets for clause in row["specifications"])
    ]
    focused = scope == "direct" and not family_seeds
    clauses = [
        {**clause, "source": family["source"]}
        for family in families
        for clause in family["specifications"]
        if not focused or clause["id"] in direct_targets
    ]
    clause_ids = {row["id"] for row in clauses}
    backend_seed = any(row["id"] in contract_seeds for row in specs["backends"])
    backends = [
        row
        for row in specs["backends"]
        if row["id"] in direct_targets
        or (
            not (focused and (direct or backend_seed))
            and clause_ids.intersection(row["realizes"])
        )
    ]
    api_ids = set(api_seeds)
    if not focused:
        api_ids.update(identifier for row in families for identifier in row["api"])
    api_ids.update(row["id"] for row in api if row["id"] in direct_targets)
    targets = api_ids | clause_ids | {row["id"] for row in backends}
    verifications = [
        row
        for row in specs["verifications"]
        if row["id"] in direct
        or (not (focused and direct) and targets.intersection(row["verifies"]))
    ]
    if focused:
        verified_targets = {
            target for row in verifications for target in row["verifies"]
        }
        api_ids.update(row["id"] for row in api if row["id"] in verified_targets)
    verification_ids = {row["id"] for row in verifications}
    selected_tests = [
        row
        for row in tests
        if verification_ids.intersection(row["verifies"])
        and (not (focused and test_seeds) or row["id"] in test_seeds)
    ]
    warnings = [
        "Family membership is advisory, not clause-level dependency proof.",
        "No transitive dependency closure or automatic test-selection authority.",
        "Static TEST declarations are not observed execution outcomes.",
    ]
    if focused:
        warnings.append(
            "Direct scope omits broader family associations; use --scope family "
            "before reviewing complete change impact."
        )
    if not families:
        warnings.append("No mapped functional family; impact remains unknown.")
    if backends:
        warnings.append(
            "Backend implementation symbol mapping is unavailable; inspect backend source."
        )
    if missing := verification_ids - {
        identifier for row in selected_tests for identifier in row["verifies"]
    }:
        warnings.append(
            "Unmapped verification obligations: " + ", ".join(sorted(missing))
        )
    return {
        "query": query,
        "scope": scope,
        "seeds": sorted(
            api_seeds | family_seeds | test_seeds | direct | contract_seeds
        ),
        "api": [row for row in api if row["id"] in api_ids],
        "families": [
            {
                "key": row["key"],
                "title": row["title"],
                "source": row["source"],
                "api": row["api"],
            }
            for row in families
        ],
        "specifications": clauses,
        "backends": backends,
        "verifications": verifications,
        "tests": selected_tests,
        "warnings": warnings,
    }


def project_context(context: dict[str, Any], view: str) -> dict[str, Any]:
    """Offer a discovery index before spending context on detailed contracts."""
    if view == "full":
        return context
    if view != "index":
        raise ValueError(f"Unknown context view: {view}")
    fields = {
        "specifications": ("id", "source", "line", "refines"),
        "backends": ("id", "source", "line", "backend", "realizes"),
        "verifications": ("id", "source", "line", "owner", "verifies"),
        "tests": ("id", "source", "line", "function", "verifies"),
        "requirements": ("id", "source", "line", "statement"),
    }
    result = {
        **context,
        "view": "index; use --view full for statements, criteria and observed cases",
    }
    for key, names in fields.items():
        result[key] = [
            {name: row[name] for name in names if name in row} for row in context[key]
        ]
    evidence = context["evidence"]
    result["evidence"] = {
        key: value for key, value in evidence.items() if key != "tests"
    }
    if "tests" in evidence:
        result["evidence"]["case_counts"] = {
            row["id"]: len(row["cases"]) for row in evidence["tests"]
        }
    return result


def render_context(
    context: dict[str, Any], format_name: str, *, links: bool = False
) -> str:
    """Project one semantic context into equivalent human or structured formats."""
    if format_name == "json":
        return json.dumps(context, ensure_ascii=False, indent=2) + "\n"
    if format_name == "json-compact":
        return json.dumps(context, ensure_ascii=False, separators=(",", ":")) + "\n"
    if format_name == "yaml":
        return yaml.safe_dump(context, allow_unicode=True, sort_keys=False)
    if format_name not in ("md", "md-grouped"):
        raise ValueError(f"Unknown context format: {format_name}")
    grouped = format_name == "md-grouped"
    lines = ["# Developer context", "", f"Query: `{context['query']}`", ""]
    # Put freshness and view limits before the reading plan.
    keys = ("revision", "view", "seeds")
    ordered = {key: context[key] for key in keys if key in context}
    ordered.update(context)
    revision = context["revision"]
    source_base = None
    if links and not revision["dirty"] and revision.get("repository_url"):
        source_base = revision["repository_url"] + "/blob/" + revision["source_sha"]
    for key, value in ordered.items():
        if key == "query":
            continue
        lines.extend([f"## {key.replace('_', ' ').title()}", ""])
        lines.extend(_markdown(value, source_base=source_base, grouped=grouped))
        lines.append("")
    return "\n".join(lines)


def _unmapped_context(root: Path, query: str, scope: str) -> dict[str, Any]:
    """Navigate real unmarked tests or code without inventing formal obligations."""
    result: dict[str, Any] = {
        "query": query,
        "scope": scope,
        "seeds": [],
        "api": [],
        "families": [],
        "specifications": [],
        "backends": [],
        "verifications": [],
        "tests": [],
        "warnings": ["No explicit mapping for this source; impact remains unknown."],
    }
    source, separator, member = query.partition("::")
    path = Path(source)
    target = (root / path).resolve()
    if (
        path.is_absolute()
        or ".." in path.parts
        or not target.is_relative_to(root)
        or not target.is_file()
    ):
        raise UnmappedContext(f"No mapped context for {query}; impact is unknown")
    if separator:
        name = member.partition("[")[0].replace("::", ".")
        if not layered(root):
            raise UnmappedContext(f"No source review inventory for {query}")
        matches = [
            row
            for row in review_inventory(root)
            if row["source"] == path.as_posix() and row["test"] == name
        ]
        if len(matches) != 1:
            raise UnmappedContext(
                f"No unique test source for {query}; impact is unknown"
            )
        result["unmapped_test"] = matches[0]
        result["warnings"].append(
            "Unmarked test: source contract available, no declared VER/TEST relation "
            "or observed case through the verification report."
        )
    else:
        result["unmapped_source"] = path.as_posix()
    return result


def _api_records(
    root: Path, operations: list[dict[str, Any]], geometry: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    package: Any = griffe.load(
        package_name(root),
        search_paths=[root / "src"],
        allow_inspection=False,
        resolve_aliases=True,
    )
    bindings_path = api_metadata_path(root, "api-bindings.yml")
    bindings = yaml.safe_load(bindings_path.read_text(encoding="utf-8"))
    rows = []
    for op in operations:
        identifier = op["id"]
        rows.append(
            {
                "id": identifier,
                "source": _api_path(identifier),
                "syntax": op["syntax"],
                "summary": op.get("summary", op["description"]),
                "implementation": [
                    _binding(root, package, symbol)
                    for symbol in bindings["operations"]
                    .get(identifier, {})
                    .get("symbols", [])
                ],
                "examples": [
                    {
                        key: example[key]
                        for key in ("name", "file", "expected_file")
                        if key in example
                    }
                    for example in op["examples"]
                ],
            }
        )
    for symbol, entry in geometry.items():
        identifier = entry["concept"]
        rows.append(
            {
                "id": identifier,
                "source": _api_path(identifier),
                "summary": entry.get("description", entry["usage"][0]["description"]),
                "implementation": [_binding(root, package, symbol)],
                "examples": [],
            }
        )
    return rows


def _binding(root: Path, package: Any, symbol: str) -> dict[str, Any]:
    try:
        member = package[symbol.removeprefix(f"{package_name(root)}.")]
        source = Path(member.filepath).relative_to(root).as_posix()
        return {"symbol": symbol, "source": source, "line": member.lineno}
    except (KeyError, ValueError, griffe.AliasResolutionError):
        return {"symbol": symbol, "state": "unresolved"}


def _api_path(identifier: str) -> str:
    return "api/modeling/" + identifier.replace(".", "/") + ".yml"


def _source_lines(
    root: Path,
    context: dict[str, Any],
    index: dict[str, dict[str, list[int]]] | None = None,
) -> None:
    """Locate unique authored YAML record IDs, without assuming file layout lines."""
    if index is None:
        index = {}

    def walk(node: Any, found: dict[str, list[int]]) -> None:
        if isinstance(node, yaml.MappingNode):
            for key, value in node.value:
                if (
                    isinstance(key, yaml.ScalarNode)
                    and key.value == "id"
                    and isinstance(value, yaml.ScalarNode)
                ):
                    found.setdefault(value.value, []).append(value.start_mark.line + 1)
                else:
                    walk(value, found)
        elif isinstance(node, yaml.SequenceNode):
            for value in node.value:
                walk(value, found)

    for section in ("api", "specifications", "backends", "verifications"):
        for record in context[section]:
            source = record["source"]
            if source not in index:
                found: dict[str, list[int]] = {}
                walk(yaml.compose((root / source).read_text(encoding="utf-8")), found)
                index[source] = found
            lines = index[source].get(record["id"], [])
            if len(lines) == 1:
                record["line"] = lines[0]


def _requirements(root: Path, clauses: list[dict[str, Any]]) -> list[dict[str, Any]]:
    ids = {identifier for row in clauses for identifier in row.get("refines", [])}
    docs = documentation_root(root)
    path = docs / (
        "requirements/README.md" if docs.name == "dhf" else "requirements.md"
    )
    if not path.is_file():
        return []
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        parts = [part.strip() for part in line.split("|")]
        if len(parts) >= 6 and parts[1] in ids:
            rows.append(
                {
                    "id": parts[1],
                    "source": path.relative_to(root).as_posix(),
                    "line": number,
                    "statement": parts[2],
                    "acceptance": parts[4],
                }
            )
    return rows


def _reading(root: Path) -> list[dict[str, str]]:
    docs = documentation_root(root)
    entries = [
        (root / "AGENTS.md", "Development and approval rules"),
        (
            api_metadata_path(root, "api-bindings.yml"),
            "Canonical API-to-public-symbol bindings",
        ),
        (docs / "architecture/README.md", "Architecture and ownership boundaries"),
        (docs / "architecture/testing.md", "Test ownership and independent proof"),
        (
            docs / "risks/design-impact.md",
            "Current design constraints and deferred decisions",
        ),
    ]
    return [
        {"source": path.relative_to(root).as_posix(), "reason": reason}
        for path, reason in entries
        if path.is_file()
    ]


def _evidence(
    directory: Path | None, revision: dict[str, Any], tests: list[dict[str, Any]]
) -> dict[str, Any]:
    if directory is None:
        return {
            "state": "unavailable",
            "reason": "Source-only query; no observed results",
        }
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    report = json.loads(
        (directory / "tests/verification.json").read_text(encoding="utf-8")
    )
    sha = manifest.get("source_sha")
    execution = sha
    adoption = directory / "adoption.json"
    if adoption.is_file():
        identity = adopted_qualification(
            manifest, report, json.loads(adoption.read_text())
        )
        sha = identity["source_sha"]
        execution = identity["execution_source_sha"]
    if (
        revision["dirty"]
        or sha != revision["source_sha"]
        or report.get("source_sha") != execution
        or manifest.get("step") != revision["step"]
        or report.get("step") != revision["step"]
    ):
        return {
            "state": "stale",
            "source_sha": sha,
            "reason": "Not exact clean checkout",
        }
    if report.get("schema") != 1:
        raise ValueError("Unsupported verification evidence schema")
    observed = {row["id"]: row for row in report["tests"]}
    if len(observed) != len(report["tests"]):
        raise ValueError("Duplicate observed test identity")
    selected = []
    for test in tests:
        row = observed.get(test["id"])
        if row is None:
            continue
        if any(
            row.get(key) != test[key]
            for key in ("source", "function", "verifies", "line")
        ):
            raise ValueError(f"Evidence declaration differs: {test['id']}")
        selected.append({"id": row["id"], "cases": row["cases"]})
    diagnostic = (
        manifest.get("exploratory") is not False
        or report.get("exploratory") is not False
        or report.get("source_clean") is not True
    )
    return {
        "state": "diagnostic" if diagnostic else "observed",
        "source_sha": sha,
        **({"execution_source_sha": execution} if adoption.is_file() else {}),
        "result": manifest.get("result"),
        "native_scope": report.get("native_scope"),
        "runtime": report.get("runtime"),
        "tests": selected,
    }


def _markdown(
    value: Any,
    depth: int = 0,
    *,
    source_base: str | None = None,
    grouped: bool = False,
) -> Iterable[str]:
    """Keep every field visible without embedding JSON in the reading view."""
    prefix = "  " * depth
    if isinstance(value, dict):
        for key, item in value.items():
            label = key.replace("_", " ")
            if (
                grouped
                and key in ("refines", "realizes", "verifies", "api")
                and isinstance(item, list)
                and all(isinstance(part, str) for part in item)
            ):
                yield f"{prefix}- **{label}:** " + ", ".join(item)
            elif isinstance(item, (dict, list)):
                yield f"{prefix}- **{label}:**"
                yield from _markdown(
                    item, depth + 1, source_base=source_base, grouped=grouped
                )
            elif key in ("source", "file", "expected_file", "unmapped_source"):
                line = value.get("line") if key == "source" else None
                link = _source_label(item, line, source_base)
                yield f"{prefix}- **{label}:** {link}"
            else:
                yield f"{prefix}- **{label}:** {item}"
    elif isinstance(value, list):
        if (
            grouped
            and value
            and all(
                isinstance(item, dict)
                and "source" in item
                and any(key in item for key in ("id", "key", "symbol"))
                for item in value
            )
        ):
            yield from _grouped_sources(value, depth, source_base)
            return
        if not value:
            yield f"{prefix}- (none)"
        for item in value:
            if isinstance(item, dict):
                identifier = item.get("id", item.get("key", item.get("symbol")))
                if identifier:
                    yield f"{prefix}- **{identifier}**"
                    identity_key = next(
                        key for key in ("id", "key", "symbol") if key in item
                    )
                    yield from _markdown(
                        {key: val for key, val in item.items() if key != identity_key},
                        depth + 1,
                        source_base=source_base,
                        grouped=grouped,
                    )
                else:
                    yield f"{prefix}- Record:"
                    yield from _markdown(
                        item, depth + 1, source_base=source_base, grouped=grouped
                    )
            else:
                yield f"{prefix}- {item}"
    else:
        yield f"{prefix}{value}"


def _source_label(path: str, line: int | None, source_base: str | None) -> str:
    if source_base is None:
        return path
    anchor = f"#L{line}" if line else ""
    target = source_base + "/" + quote(path, safe="/") + anchor
    return f"[{path}]({target})"


def _grouped_sources(
    rows: list[dict[str, Any]], depth: int, source_base: str | None
) -> Iterable[str]:
    """Group consecutive source records without dropping any record or relation."""
    prefix = "  " * depth
    previous = None
    for row in rows:
        path = row["source"]
        if path != previous:
            yield f"{prefix}- **Source:** {_source_label(path, None, source_base)}"
            previous = path
        key = next(name for name in ("id", "key", "symbol") if name in row)
        label = f"**{row[key]}**"
        if line := row.get("line"):
            if source_base:
                target = source_base + "/" + quote(path, safe="/") + f"#L{line}"
                label += f" ([line {line}]({target}))"
            else:
                label += f" (line {line})"
        yield f"{prefix}  - {label}"
        yield from _markdown(
            {
                name: value
                for name, value in row.items()
                if name not in (key, "source", "line")
            },
            depth + 2,
            source_base=source_base,
            grouped=True,
        )


if __name__ == "__main__":
    main()
