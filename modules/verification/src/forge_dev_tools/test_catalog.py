"""Read authored test intent without importing or collecting test modules."""

import ast
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from forge_dev_tools.qualification_scope import load_scope
from forge_dev_tools.test_layout import layered, native_modules, review_inventory


def build_test_catalog(
    root: Path, declarations: list[dict[str, Any]]
) -> dict[str, dict[str, Any]]:
    """Include static product and tooling definitions, not collected cases."""
    review = (
        {
            (row["source"], row["test"].replace(".", "::")): row
            for row in review_inventory(root)
        }
        if layered(root)
        else {}
    )
    scopes = load_scope(root) or {}
    native_paths = native_modules(root) if scopes else {}
    native = {
        native_paths[name].relative_to(root).as_posix(): scope
        for scope, names in scopes.items()
        for name in names
    }
    declared = {(row["source"], row["function"]): row for row in declarations}
    found: set[tuple[str, str]] = set()
    modules: dict[str, dict[str, Any]] = {}
    paths = sorted(
        set((root / "tests").rglob("test_*.py"))
        | set((root / "modules").glob("*/tests/**/test_*.py"))
    )
    for path in paths:
        source = path.relative_to(root).as_posix()
        tree = ast.parse(path.read_bytes(), filename=source)
        rows = []
        for name, function in _definitions(tree):
            key = (source, name)
            if key in found:
                raise ValueError(f"Duplicate static test definition: {source}::{name}")
            found.add(key)
            formal = declared.get(key, {})
            reviewed = review.get(key, {})
            doc = ast.get_docstring(function) or ""
            row: dict[str, Any] = {
                "function": name,
                "line": function.lineno,
                "end_line": function.end_lineno,
                "owner": reviewed.get("owner", _owner(source)),
                "scope": reviewed.get("scope", native.get(source, "source")),
                "purpose": _purpose(doc),
                "docstring": doc,
                "documentation_status": reviewed.get(
                    "documentation_status", "not-reviewed"
                ),
                "arguments": [
                    arg.arg
                    for arg in (
                        function.args.posonlyargs
                        + function.args.args
                        + function.args.kwonlyargs
                    )
                    if arg.arg not in {"self", "cls"}
                ],
                "decorators": [ast.unparse(d) for d in function.decorator_list],
                "assertions": [
                    {"line": item.lineno, "expression": ast.unparse(item.test)}
                    for item in _direct_nodes(function)
                    if isinstance(item, ast.Assert)
                ],
                "logical_id": formal.get("id"),
                "verifies": formal.get("verifies", []),
            }
            row["scenario"] = _scenario(doc)
            row["other_checks"] = _other_checks(function)
            rows.append(row)
        if rows:
            slug = re.sub(r"[^a-z0-9]+", "-", source.lower()).strip("-")
            if slug in modules:
                raise ValueError(f"Duplicate test module route: {source}")
            modules[slug] = {
                "source": source,
                "group": _owner(source).split(".")[0],
                "responsibility": ast.get_docstring(tree) or "",
                "definitions": rows,
            }
    if missing := declared.keys() - found:
        raise ValueError(f"Missing declared test definitions: {sorted(missing)}")
    if missing := review.keys() - found:
        raise ValueError(f"Missing reviewed test definitions: {sorted(missing)}")
    return modules


def _definitions(
    tree: ast.Module,
) -> Iterator[tuple[str, ast.FunctionDef | ast.AsyncFunctionDef]]:
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("test_"):
                yield node.name, node
        elif isinstance(node, ast.ClassDef):
            for method in node.body:
                if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if method.name.startswith("test_"):
                        yield f"{node.name}::{method.name}", method


def _direct_nodes(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
) -> Iterator[ast.AST]:
    queue: list[ast.AST] = list(function.body)
    while queue:
        node = queue.pop(0)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        yield node
        queue[0:0] = list(ast.iter_child_nodes(node))


def _other_checks(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
) -> list[dict[str, Any]]:
    checks = []
    for node in _direct_nodes(function):
        if not isinstance(node, ast.Call):
            continue
        name = ast.unparse(node.func)
        if name in {"pytest.raises", "pytest.warns"} or re.fullmatch(
            r"self\.assert[A-Z]\w*", name
        ):
            checks.append({"line": node.lineno, "expression": ast.unparse(node)})
    return checks


def _purpose(doc: str) -> str:
    preamble = re.split(r"(?m)^(?:Given|When|Then|Regression):", doc, maxsplit=1)[0]
    return preamble.strip().split("\n\n", 1)[0]


def _scenario(doc: str) -> dict[str, str]:
    """Only copy authored Given/When/Then sections; never infer missing ones."""
    pattern = r"(?m)^(Given|When|Then|Regression):[ \t]*"
    matches = list(re.finditer(pattern, doc))
    return {
        match.group(1).lower(): doc[
            match.end() : matches[i + 1].start() if i + 1 < len(matches) else len(doc)
        ].strip()
        for i, match in enumerate(matches)
    }


def _owner(source: str) -> str:
    parts = Path(source).parts
    if parts[0] == "modules":
        return f"tooling.{parts[1]}"
    if len(parts) > 2:
        return ".".join(parts[1:-1])
    return "unclassified"
