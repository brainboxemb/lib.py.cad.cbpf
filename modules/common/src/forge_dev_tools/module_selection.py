"""Resolve package owners and their local dependency closure."""

import re
import tomllib
from dataclasses import dataclass
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Any

import yaml

from forge_dev_tools.build_request import read_module_policy, validate_module_request


@dataclass(frozen=True)
class Module:
    """Installed Python owner and its local dependencies."""

    id: str
    impact: str
    watch: tuple[str, ...]
    dependencies: tuple[str, ...]
    pytest: bool


def load_modules(root: Path) -> dict[str, Module]:
    """Read ownership metadata and derive dependencies from package metadata."""
    records: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
    for folder in sorted((root / "modules").iterdir()):
        if not folder.is_dir():
            continue
        if not re.fullmatch(r"[a-z][a-z0-9-]*", folder.name):
            raise ValueError(f"Invalid module directory: {folder.name}")
        metadata = yaml.safe_load((folder / "ci.yml").read_text(encoding="utf-8"))
        project = tomllib.loads(
            (folder / "pyproject.toml").read_text(encoding="utf-8")
        )["project"]
        if (
            not isinstance(metadata, dict)
            or metadata.get("schema") != 1
            or metadata.get("id") != folder.name
            or metadata.get("kind") != "python"
            or metadata.get("impact") not in {"self", "full"}
            or project["name"] != f"forge-dev-{folder.name}"
        ):
            raise ValueError(f"Invalid ownership metadata: {folder}")
        records[folder.name] = (metadata, project)
    if not records:
        raise ValueError("No independent modules found")
    modules = {}
    for name, (metadata, project) in records.items():
        watch = metadata.get("watch", [])
        if not isinstance(watch, list) or not all(
            isinstance(path, str)
            and path
            and not path.startswith("/")
            and ".." not in Path(path).parts
            for path in watch
        ):
            raise ValueError(f"Invalid watch paths for {name}")
        dependencies = set()
        for requirement in project.get("dependencies", []):
            match = re.match(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", requirement)
            if match is None:
                raise ValueError(f"Invalid requirement: {requirement}")
            distribution = re.sub(r"[-_.]+", "-", match.group().lower())
            if distribution == "forge-dev":
                raise ValueError(f"Module {name} depends on the product package")
            if distribution.startswith("forge-dev-"):
                owner = distribution.removeprefix("forge-dev-")
                if owner not in records:
                    raise ValueError(f"Unknown local dependency {owner} of {name}")
                dependencies.add(owner)
        modules[name] = Module(
            name,
            metadata["impact"],
            tuple(watch),
            tuple(sorted(dependencies)),
            "test" in project.get("optional-dependencies", {}),
        )
    for name in modules:
        dependency_closure(modules, name)
    return modules


def select_modules(
    modules: dict[str, Module], paths: tuple[str, ...] | None
) -> tuple[str, ...]:
    """Select owners and reverse dependencies, conservatively for unknown paths."""
    if paths is None:
        return tuple(sorted(modules))
    selected: set[str] = set()
    for path in paths:
        if path.endswith(".md"):
            continue
        owners = [
            module
            for module in modules.values()
            if path.startswith(f"modules/{module.id}/")
            or any(fnmatchcase(path, pattern) for pattern in module.watch)
        ]
        # Known product changes are qualified by the primary runner. Explicit
        # watches take priority; unfamiliar infrastructure still selects all.
        if not owners and (
            path == "step.txt" or path.startswith(("src/", "tests/", "examples/"))
        ):
            continue
        if not owners or any(module.impact == "full" for module in owners):
            return tuple(sorted(modules))
        selected.update(module.id for module in owners)
    return tuple(
        sorted(
            name
            for name in modules
            if name in selected
            or selected.intersection(dependency_closure(modules, name))
        )
    )


def manual_selection(modules: dict[str, Module], name: str) -> tuple[str, ...]:
    """Select exactly the requested owner tests, or all owners."""
    if name == "all":
        return tuple(sorted(modules))
    if name not in modules:
        raise ValueError(f"Unknown requested module: {name}")
    return (name,)


def execution_matrix(
    modules: dict[str, Module],
    selected: tuple[str, ...],
    *,
    mode: str = "installed",
    suite_owners: tuple[str, ...] | None = None,
    static_owners: tuple[str, ...] = (),
) -> list[dict[str, str]]:
    """Provide each job its independent dependency closure and test mode."""
    if mode not in {"source", "installed"}:
        raise ValueError(f"Unknown module test mode: {mode}")
    result = []
    for name in selected:
        module = modules[name]
        packages = [f"./modules/{dep}" for dep in dependency_closure(modules, name)]
        suite = suite_owners is None or name in suite_owners
        packages.append(
            f"./modules/{name}" + ("[test]" if module.pytest and suite else "")
        )
        result.append(
            {
                "module": name,
                "packages": " ".join(packages),
                "runner": "pytest" if module.pytest else "unittest",
                "mode": mode,
                **(
                    {
                        "suite": str(suite).lower(),
                        "static": str(name in static_owners).lower(),
                    }
                    if suite_owners is not None
                    else {}
                ),
            }
        )
    return result


def dependency_closure(modules: dict[str, Module], name: str) -> tuple[str, ...]:
    """Return local dependency owners in deterministic installation order."""
    resolved: dict[str, None] = {}
    visiting: set[str] = set()

    def visit(owner: str) -> None:
        if owner in visiting:
            raise ValueError(f"Cyclic local module dependency at {owner}")
        if owner in resolved:
            return
        visiting.add(owner)
        for dependency in modules[owner].dependencies:
            visit(dependency)
        visiting.remove(owner)
        resolved[owner] = None

    visit(name)
    return tuple(owner for owner in resolved if owner != name)


def resolve_module_request(
    modules: dict[str, Module], request: object, paths: tuple[str, ...] | None = None
) -> tuple[str, ...]:
    """Resolve explicit owners or the existing affected-owner policy."""
    validate_module_request(request)
    if request == "all":
        return tuple(sorted(modules))
    if request == "auto":
        impact = None if paths is None else tuple(p for p in paths if p != "build.yml")
        return select_modules(modules, impact)
    assert isinstance(request, list)
    if any(name not in modules for name in request):
        raise ValueError("Unknown requested module")
    return tuple(sorted(request))


def resolve_policy_modules(
    modules: dict[str, Module],
    config: dict[str, Any],
    mode: str,
    paths: tuple[str, ...] | None = None,
) -> tuple[str, ...]:
    """Resolve mandatory and affected owners with the common selection rules."""
    policy = read_module_policy(config, mode)
    required = resolve_module_request(modules, policy["required"])
    affected = (
        resolve_module_request(modules, "auto", paths) if policy["affected"] else ()
    )
    return tuple(sorted(set(required) | set(affected)))


def resolve_static_owners(
    modules: dict[str, Module],
    config: dict[str, Any],
    mode: str,
    suite_owners: tuple[str, ...],
) -> tuple[str, ...]:
    """Preserve mandatory static coverage without selecting extra test suites."""
    policy = read_module_policy(config, mode)
    static = resolve_module_request(modules, policy["static"])
    if mode == "draft":
        return tuple(owner for owner in static if owner in suite_owners)
    return static
