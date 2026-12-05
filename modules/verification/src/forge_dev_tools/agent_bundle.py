"""Generate the standalone, output-first developer documentation bundle."""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import quote

from forge_dev_tools.developer_context import (
    checkout_identity,
    context_from_inventory,
    load_context_inventory,
    render_context,
)


def main() -> None:
    """Build Markdown files for direct reading, not a required agent command."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build_bundle(args.root, args.out), indent=2))


def build_bundle(root: Path, output: Path) -> dict[str, Any]:
    """Build one revision-pinned bundle in an empty output directory."""
    root, output = root.resolve(), output.resolve()
    identity = checkout_identity(root)
    if identity["dirty"] or not identity.get("repository_url"):
        raise ValueError("Bundle requires a clean GitHub source checkout")
    if output.is_relative_to(root) and not output.is_relative_to(root / "build"):
        raise ValueError("Bundle output must be outside source or under build/")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("Bundle output must be empty")
    inventory = load_context_inventory(root)
    files, manifest = render_bundle(root, inventory, identity)
    if checkout_identity(root) != identity:
        raise RuntimeError("Checkout identity changed while generating bundle")
    for relative, content in sorted(files.items()):
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content, encoding="utf-8")
    return manifest


def render_bundle(
    root: Path,
    inventory: tuple[list[dict[str, Any]], dict[str, Any], list[dict[str, Any]]],
    identity: dict[str, Any],
) -> tuple[dict[str, str], dict[str, Any]]:
    """Render a navigable source-only reading surface from one inventory."""
    api, _, tests = inventory
    files: dict[str, str] = {}
    groups: dict[str, list[str]] = defaultdict(list)
    test_topics: dict[str, list[str]] = defaultdict(list)
    source_index: dict[str, dict[str, list[int]]] = {}
    for identifier in sorted({row["id"] for row in api}):
        group, path = _topic_path(identifier)
        groups[group].append(identifier)
        context = context_from_inventory(
            root, identifier, inventory, identity, source_index=source_index
        )
        for test in context["tests"]:
            test_topics[test["id"]].append(identifier)
        content = render_context(context, "md-grouped", links=True)
        content = content.replace("# Developer context\n", f"# {identifier}\n", 1)
        files[path] = (
            "[Start](../../index.md) | [Category](index.md) | "
            "[Tests](../../verification/index.md)\n\n" + content
        )

    for group, identifiers in sorted(groups.items()):
        lines = [f"# {group}", "", "[Start](../../index.md)", ""]
        for identifier in identifiers:
            _, path = _topic_path(identifier)
            lines.append(f"- [{identifier}]({Path(path).name})")
        files[f"api/{group}/index.md"] = _text(lines)

    source = identity["repository_url"] + "/blob/" + identity["source_sha"]
    files.update(_verification_pages(tests, test_topics, source))
    files["architecture/index.md"] = _architecture(root, source)
    files["workflows/index.md"] = _workflows(source)
    files["index.md"] = _index(identity, groups)
    manifest = {
        "schema": 1,
        "source_sha": identity["source_sha"],
        "step": identity["step"],
        "repository_url": identity["repository_url"],
        "kind": "source-only",
        "topics": len({row["id"] for row in api}),
        "declared_tests": len(tests),
    }
    files["manifest.json"] = json.dumps(manifest, indent=2) + "\n"
    _check_navigation(files)
    return files, manifest


def _index(identity: dict[str, Any], groups: dict[str, list[str]]) -> str:
    lines = [
        "# Forge developer documentation",
        "",
        f"Source revision: `{identity['source_sha']}` ({identity['step']})",
        "",
        "Generated reading surface. Edit the source checkout, never these files.",
        "Check the revision against your checkout before relying on a statement.",
        "If it differs, inspect current sources; this is orientation, not authority.",
        "The bundle contains declarations, not observed qualification results.",
        "",
        "## Start with your task",
        "",
        "- [Change, review or debug a feature](workflows/index.md)",
        "- [Understand the architecture](architecture/index.md)",
        "- [Find a declared test](verification/index.md)",
        "",
        "## Find a public operation",
        "",
        "Choose a category, then one operation. Read only the relevant topic.",
        "For a known ID such as primitives3d.box, open api/primitives3d/box.md.",
        "",
    ]
    for group, identifiers in sorted(groups.items()):
        lines.append(f"- [{group}](api/{group}/index.md) ({len(identifiers)} topics)")
    return _text(lines)


def _verification_pages(
    tests: list[dict[str, Any]], topics: dict[str, list[str]], source: str
) -> dict[str, str]:
    files: dict[str, str] = {}
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for test in tests:
        parts = Path(test["source"]).parts
        group = parts[1] if len(parts) > 2 and parts[0] == "tests" else "other"
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", group):
            raise ValueError(f"Invalid test group: {group}")
        groups[group].append(test)
    index = [
        "# Find a declared test",
        "",
        "[Start](../index.md)",
        "",
        "Search a group by TEST ID, source path or pytest function.",
        "These are declarations, not execution results; unmarked tests may exist.",
        "",
    ]
    for group, rows in sorted(groups.items()):
        index.append(f"- [{group}]({group}.md) ({len(rows)} declarations)")
        lines = [f"# Tests: {group}", "", "[Tests](index.md)", ""]
        for test in sorted(rows, key=lambda row: row["id"]):
            node = f"{test['source']}::{test['function']}"
            link = _source_link(source, test["source"], test.get("line"))
            lines.extend(
                [
                    f"## {test['id']}",
                    "",
                    f"- Source: [{node}]({link})",
                    "- Verifies: " + ", ".join(test["verifies"]),
                ]
            )
            related = topics.get(test["id"], [])
            if not related:
                lines.append("- No mapped public topic; impact is unknown.")
            for identifier in related:
                _, path = _topic_path(identifier)
                lines.append(f"- Related topic: [{identifier}](../{path})")
            lines.append("")
        files[f"verification/{group}.md"] = _text(lines)
    files["verification/index.md"] = _text(index)
    return files


def _architecture(root: Path, source: str) -> str:
    lines = [
        "# Architecture and design",
        "",
        "[Start](../index.md)",
        "",
        "Read the ownership rules before changing an interface or implementation.",
        "The following links point to the exact authored source revision.",
        "",
    ]
    for path in sorted((root / "docs/dhf/architecture").glob("*.md")):
        relative = path.relative_to(root).as_posix()
        lines.append(f"- [{path.stem}]({_source_link(source, relative)})")
    for name in ("design-log.md", "docs/dhf/risks/design-impact.md"):
        if (root / name).is_file():
            lines.append(f"- [{name}]({_source_link(source, name)})")
    return _text(lines)


def _workflows(source: str) -> str:
    guidance = _source_link(source, "AGENTS.md")
    return _text(
        [
            "# Developer tasks",
            "",
            "[Start](../index.md) | [Architecture](../architecture/index.md)",
            "",
            f"Follow the current source [AGENTS.md]({guidance}) for governance.",
            "",
            "## Change a feature",
            "",
            "1. Find the operation from the start page.",
            "2. Read its API, requirements, behavior, examples and test obligations.",
            "3. Open the linked editable source paths in your working checkout.",
            "4. Record design impact and obtain required approval before implementation.",
            "5. Implement and verify at the cheapest reliable layer.",
            "",
            "## Review a change",
            "",
            "Compare the approved change and actual diff with the linked contracts.",
            "Inspect exact candidate test evidence separately; declarations are not results.",
            "A missing relationship is unknown, not proof of no impact.",
            "",
            "## Investigate a failure",
            "",
            "Start at the [test index](../verification/index.md) or the failing node.",
            "Find the declaration and related topic, then inspect the test source.",
            "Use the actual run report and available native trace for observed results.",
            "Do not infer that a historical pass applies to a different source revision.",
        ]
    )


def _topic_path(identifier: str) -> tuple[str, str]:
    if not re.fullmatch(r"[a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)+", identifier):
        raise ValueError(f"Invalid public topic ID: {identifier}")
    group, name = identifier.split(".", 1)
    if name == "index":
        raise ValueError(f"Reserved public topic ID: {identifier}")
    return group, f"api/{group}/{name}.md"


def _source_link(source: str, path: str, line: int | None = None) -> str:
    return source + "/" + quote(path, safe="/") + (f"#L{line}" if line else "")


def _text(lines: list[str]) -> str:
    return "\n".join(lines).rstrip() + "\n"


def _check_navigation(files: dict[str, str]) -> None:
    """Reject dangling generated local Markdown navigation targets."""
    from posixpath import normpath

    for name, content in files.items():
        if not name.endswith(".md"):
            continue
        for target in re.findall(r"\]\(([^)]+\.md)\)", content):
            if "://" in target:
                continue
            resolved = normpath(str(Path(name).parent / target))
            if resolved not in files:
                raise ValueError(f"Missing generated link: {name} -> {target}")


if __name__ == "__main__":
    main()
