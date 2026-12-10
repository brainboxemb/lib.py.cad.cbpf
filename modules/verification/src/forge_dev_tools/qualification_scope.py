"""Explicit native qualification inventory, independent of exploratory selection."""

from pathlib import Path
from typing import Any

import yaml

from forge_dev_tools.layout import test_config_path
from forge_dev_tools.test_layout import layered, native_modules


def load_scope(step: Path) -> dict[str, frozenset[str]] | None:
    """Require a complete, disjoint inventory for an opted-in snapshot."""
    path = test_config_path(step, "qualification.yml")
    if not path.is_file():
        return None
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    names = ("primary", "extended", "retired")
    if (
        not isinstance(data, dict)
        or set(data) not in ({"schema", *names}, {"schema", *names, "legacy"})
        or data["schema"] not in {1, 2}
    ):
        raise ValueError("Invalid native qualification inventory")
    if "legacy" in data and data["schema"] != 2:
        raise ValueError("Legacy migration inventory requires schema 2")
    groups: dict[str, frozenset[str]] = {}
    seen: set[str] = set()
    for name in names:
        files = data[name]
        if (
            not isinstance(files, list)
            or any(not isinstance(file, str) for file in files)
            or len(files) != len(set(files))
            or seen.intersection(files)
        ):
            raise ValueError(f"Invalid or overlapping native {name} inventory")
        groups[name] = frozenset(files)
        seen.update(files)
    modules = native_modules(step)
    actual = set(modules)
    if seen != actual:
        raise ValueError(f"Unmapped native qualification modules: {seen ^ actual}")
    if not groups["primary"] or not groups["extended"]:
        raise ValueError("Primary and extended native scopes must be nonempty")
    if layered(step):
        legacy = data.get("legacy", [])
        actual_legacy = {
            name
            for name, path in modules.items()
            if path.parent.name == "native_legacy"
        }
        if (
            not isinstance(legacy, list)
            or any(not isinstance(name, str) for name in legacy)
            or len(legacy) != len(set(legacy))
            or set(legacy) != actual_legacy
        ):
            raise ValueError("Legacy migration inventory differs from native modules")
        expected = {
            name: (
                "extended"
                if path.parent.name == "extended"
                else "retired"
                if path.parent.name == "retired"
                else "primary"
            )
            for name, path in modules.items()
            if name not in actual_legacy
        }
        if any(
            expected[name] != group
            for group, files in groups.items()
            for name in files
            if name in expected
        ):
            raise ValueError("Native directory and qualification scope disagree")
    return groups


def scoped_modules(inventory: dict[str, frozenset[str]], scope: str) -> frozenset[str]:
    """Resolve a declared scope; retired modules never qualify."""
    if scope == "all":
        return inventory["primary"] | inventory["extended"]
    if scope not in {"primary", "extended"}:
        raise ValueError(f"Invalid native qualification scope: {scope}")
    return inventory[scope]


def proof_scope(inventory: dict[str, frozenset[str]], proof: dict[str, Any]) -> str:
    """Require each composition proof to belong to one non-retired scope."""
    modules = {
        node.split("::", 1)[0].rsplit(".", 1)[-1] + ".py" for node in proof["tests"]
    }
    for name in ("primary", "extended"):
        if modules and modules <= inventory[name]:
            return name
    raise ValueError("Composition proof crosses scopes or uses retired tests")
