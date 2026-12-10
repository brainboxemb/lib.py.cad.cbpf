"""Discover native integration owners and validate reviewable test contracts."""

import ast
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from forge_dev_tools.layout import test_config_path

_LAYOUT = {
    "backend": "tests/integration/backend/solidcraft",
    "forge": "tests/integration/forge",
    "extended": "tests/integration/extended",
    "retired": "tests/integration/retired",
}


def layered(step: Path) -> bool:
    """Opt in explicitly; never reinterpret an accepted historical snapshot."""
    path = test_config_path(step, "qualification.yml")
    if not path.is_file():
        return False
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return isinstance(data, dict) and data.get("schema") == 2


def native_roots(step: Path) -> tuple[Path, ...]:
    """Return all native test roots, including explicitly retired modules."""
    if not layered(step):
        return (step / "tests/backend",)
    roots = tuple(step / folder for folder in _LAYOUT.values())
    legacy = step / "tests/native_legacy"
    return (*roots, legacy) if legacy.is_dir() else roots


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
    """Describe native and source owners; explicitly identify migration gaps."""
    if not layered(step):
        raise ValueError("Review inventory requires layered test layout")
    rows = []
    path = test_config_path(step, "qualification.yml")
    inventory = yaml.safe_load(path.read_text(encoding="utf-8"))
    for path in native_modules(step).values():
        if path.parent == step / "tests/native_legacy":
            if path.name in inventory["retired"]:
                continue
            scope = "extended" if path.name in inventory["extended"] else "primary"
            rows.extend(
                _review_module(step, path, "native.legacy", scope, required=False)
            )
            continue
        owner = next(
            name for name, folder in _LAYOUT.items() if path.parent == step / folder
        )
        if owner == "retired":
            continue
        scope = "extended" if owner == "extended" else "primary"
        rows.extend(_review_module(step, path, owner, scope, required=True))
    if not rows:
        raise ValueError("Missing active test contracts")
    for path, owner, required in _source_modules(step):
        rows.extend(_review_module(step, path, owner, "source", required=required))
    return rows


def main() -> None:
    """Write source review evidence; no CAD runtime or test execution."""
    step, output = Path(sys.argv[1]), Path(sys.argv[2])
    rows = review_inventory(step)
    output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    documented = sum(row["documentation_status"] == "documented" for row in rows)
    print(f"Test contracts: {documented} documented, {len(rows) - documented} pending")


def _source_modules(step: Path) -> list[tuple[Path, str, bool]]:
    """Keep legacy flat source tests visible while owners migrate incrementally."""
    rows = []
    owners = {"frontend", "ir", "engine", "backend", "shared"}
    unit = step / "tests/unit"
    for path in sorted(unit.rglob("test_*.py")):
        relative = path.relative_to(unit)
        if len(relative.parts) == 1:
            rows.append((path, "unit.legacy", False))
        elif relative.parts[0] in owners:
            rows.append((path, f"unit.{relative.parts[0]}", True))
        else:
            raise ValueError(f"Unknown unit test owner: {path}")
    integration = step / "tests/integration"
    roots = native_roots(step)
    for path in sorted(integration.rglob("test_*.py")):
        if any(path.is_relative_to(root) for root in roots):
            continue
        relative = path.relative_to(integration)
        if len(relative.parts) == 1:
            rows.append((path, "integration.legacy", False))
        elif relative.parts[0] == "source":
            rows.append((path, "integration.source", True))
        else:
            raise ValueError(f"Unknown integration test owner: {path}")
    return rows


def _review_module(
    step: Path, path: Path, owner: str, scope: str, *, required: bool
) -> list[dict[str, Any]]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    if required:
        if not ast.get_docstring(tree):
            raise ValueError(f"Missing test module responsibility: {path}")
        _validate_imports(tree, path, owner)
    functions = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("test_"):
                functions.append((node.name, node))
        elif isinstance(node, ast.ClassDef):
            for member in node.body:
                if isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    if member.name.startswith("test_"):
                        if required:
                            raise ValueError(
                                f"Use explicit function-level test contracts: {path}"
                            )
                        functions.append((f"{node.name}.{member.name}", member))
    rows = []
    for name, function in functions:
        contract = ast.get_docstring(function) or ""
        if required:
            labels = []
            for label in ("Given", "When", "Then"):
                matches = list(
                    re.finditer(rf"^{label}:[ \t]+\S", contract, re.MULTILINE)
                )
                if len(matches) != 1:
                    raise ValueError(
                        f"Missing or repeated {label} contract: {path}:{function.lineno}"
                    )
                labels.append(matches[0].start())
            if labels != sorted(labels):
                raise ValueError(f"Unordered test contract: {path}:{function.lineno}")
        rows.append(
            {
                "owner": owner,
                "scope": scope,
                "source": path.relative_to(step).as_posix(),
                "line": function.lineno,
                "test": name,
                "contract": contract,
                "documentation_status": "documented" if required else "legacy-pending",
            }
        )
    return rows


def _validate_imports(tree: ast.AST, path: Path, owner: str) -> None:
    """Check direct imports only; indirect dependency review remains manual."""
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            names.append(module)
            names.extend(f"{module}.{alias.name}" for alias in node.names)

    # Apply the same ownership policy to the current and historical namespaces.
    names = [
        "forge" + name[4:] if name == "cbpf" or name.startswith("cbpf.") else name
        for name in names
    ]
    engine = ("forge.forge", "forge.model_", "forge.engine")
    frontend = ("forge.frontend", "forge.cadmath")
    if owner in {"backend", "unit.backend"}:
        if any(name == "forge" or name.startswith(engine + frontend) for name in names):
            raise ValueError(f"Backend test crosses frontend/engine boundary: {path}")
    elif owner == "unit.frontend":
        if any(name.startswith(engine + ("forge.backend",)) for name in names):
            raise ValueError(f"Frontend test crosses engine/backend boundary: {path}")
    elif owner == "unit.ir":
        if any(
            name == "forge" or name.startswith(engine + frontend + ("forge.backend",))
            for name in names
        ):
            raise ValueError(f"IR test crosses its owner boundary: {path}")
    elif owner == "unit.engine":
        concrete = (
            "forge.backend.solidcraft",
            "forge.backend.mitcad",
            "forge.backend.stub_connector",
            "forge.backend.transport",
            "forge.backend.mcp_session",
        )
        if any(
            name == "forge" or name.startswith(frontend + concrete) for name in names
        ):
            raise ValueError(
                f"Engine test crosses frontend/concrete backend boundary: {path}"
            )
    elif owner == "unit.shared":
        if any(
            (name == "forge" or name.startswith("forge."))
            and not name.startswith("forge.shared")
            for name in names
        ):
            raise ValueError(f"Shared test crosses its owner boundary: {path}")


if __name__ == "__main__":
    main()
