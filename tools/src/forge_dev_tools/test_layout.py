"""Discover native integration owners and validate reviewable test contracts."""

import ast
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

_LAYOUT = {
    "backend": "tests/integration/backend/solidcraft",
    "forge": "tests/integration/forge",
    "extended": "tests/integration/extended",
    "retired": "tests/integration/retired",
}


def layered(step: Path) -> bool:
    """Opt in explicitly; never reinterpret an accepted historical snapshot."""
    path = step / "qualification.yml"
    if not path.is_file():
        return False
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return isinstance(data, dict) and data.get("schema") == 2


def native_roots(step: Path) -> tuple[Path, ...]:
    """Return all native test roots, including explicitly retired modules."""
    if not layered(step):
        return (step / "tests/backend",)
    return tuple(step / folder for folder in _LAYOUT.values())


def native_modules(step: Path) -> dict[str, Path]:
    """Map unique module names to exact test paths without silent omissions."""
    roots = native_roots(step)
    if layered(step):
        if (step / "tests/backend").exists():
            raise ValueError("Layered tests must not use the legacy backend folder")
        if any(not root.is_dir() for root in roots):
            raise ValueError("Missing native integration test root")
    modules: dict[str, Path] = {}
    for root in roots:
        files = root.rglob("test_*.py") if layered(step) else root.glob("test_*.py")
        for path in sorted(files):
            if path.name in modules or path.parent != root:
                raise ValueError(f"Ambiguous or nested native test module: {path}")
            modules[path.name] = path
    return modules


def review_inventory(step: Path) -> list[dict[str, Any]]:
    """Validate code-level contracts and produce a source-linked review inventory."""
    if not layered(step):
        raise ValueError("Review inventory requires layered test layout")
    rows = []
    for path in native_modules(step).values():
        owner = next(
            name for name, folder in _LAYOUT.items() if path.parent == step / folder
        )
        tree = ast.parse(path.read_text(encoding="utf-8"))
        if owner == "retired":
            continue
        if not ast.get_docstring(tree):
            raise ValueError(f"Missing test module responsibility: {path}")
        if owner == "backend":
            _validate_backend_imports(tree, path)
        for node in tree.body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not node.name.startswith("test_"):
                continue
            contract = ast.get_docstring(node) or ""
            for label in ("Given", "When", "Then"):
                if not re.search(rf"^{label}:\s*\S", contract, re.MULTILINE):
                    raise ValueError(f"Missing {label} contract: {path}:{node.lineno}")
            rows.append(
                {
                    "owner": owner,
                    "scope": "extended" if owner == "extended" else "primary",
                    "source": path.relative_to(step).as_posix(),
                    "line": node.lineno,
                    "test": node.name,
                    "contract": contract,
                }
            )
        if any(
            isinstance(node, ast.ClassDef)
            and any(
                isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef))
                and member.name.startswith("test_")
                for member in node.body
            )
            for node in tree.body
        ):
            raise ValueError(f"Use explicit function-level test contracts: {path}")
    if not rows:
        raise ValueError("Missing active test contracts")
    return rows


def main() -> None:
    """Write source review evidence; no CAD runtime or test execution."""
    step, output = Path(sys.argv[1]), Path(sys.argv[2])
    rows = review_inventory(step)
    output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(f"Reviewable native test contracts: {len(rows)}")


def _validate_backend_imports(tree: ast.AST, path: Path) -> None:
    # Direct imports are enforceable here; indirect helper ownership is reviewed.
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        if any(
            name == "forge"
            or name == "forge.forge"
            or name.startswith(("forge.frontend", "forge.model_", "forge.engine"))
            for name in names
        ):
            raise ValueError(f"Backend test crosses frontend/engine boundary: {path}")


if __name__ == "__main__":
    main()
