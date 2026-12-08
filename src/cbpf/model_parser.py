"""Parse trusted Python model source without executing it."""

from __future__ import annotations

import ast
from typing import TYPE_CHECKING

from cbpf.ir.parameter import unit_from_name
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from pathlib import Path


def parse_model(path: Path) -> ast.Module:
    """Parse the original source with its filename for Python diagnostics."""
    return parse_model_bytes(path.read_bytes(), str(path))


def parse_model_bytes(data: str | bytes, filename: str) -> ast.Module:
    """Parse trusted source bytes without accessing the physical filesystem."""
    return ast.parse(data, filename=filename)


def parameter_candidates(
    tree: ast.Module,
) -> tuple[ast.Assign | ast.AnnAssign, ...]:
    """Find direct, single-name public module assignments only."""
    candidates: list[ast.Assign | ast.AnnAssign] = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            target = node.target
        else:
            continue
        if (
            isinstance(target, ast.Name)
            and not target.id.startswith("_")
            and not target.id.isupper()
        ):
            assert isinstance(node, (ast.Assign, ast.AnnAssign))
            candidates.append(node)
    return tuple(candidates)


def dimensioned_constant_candidates(
    tree: ast.Module,
) -> tuple[ast.Assign | ast.AnnAssign, ...]:
    """Find uppercase direct module assignments with a dimensional suffix."""
    candidates: list[ast.Assign | ast.AnnAssign] = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            target = node.target
        else:
            continue
        if (
            isinstance(target, ast.Name)
            and not target.id.startswith("_")
            and target.id.isupper()
            and unit_from_name(target.id) not in (None, "")
        ):
            assert isinstance(node, (ast.Assign, ast.AnnAssign))
            candidates.append(node)
    return tuple(candidates)


def root_function_call(tree: ast.Module, path: Path | str) -> ast.Call | None:
    """Select an explicit model assignment to one local plain function."""
    functions = {
        node.name: node.lineno
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and not node.decorator_list
    }
    return _root_call(tree, path, functions)


def root_component_call(tree: ast.Module, path: Path | str) -> ast.Call | None:
    """Select a local @component or @assembly class assigned to model."""
    classes = {
        node.name: node.lineno
        for node in tree.body
        if isinstance(node, ast.ClassDef)
        and any(_component_decorator(item) for item in node.decorator_list)
    }
    return _root_call(tree, path, classes)


def imported_root_calls(
    tree: ast.Module,
) -> tuple[tuple[ast.Call, int, bool], ...]:
    """Find explicit imported roots; callable kind is checked at runtime."""
    imports = {
        alias.asname or alias.name.split(".")[0]
        for node in tree.body
        if isinstance(node, (ast.Import, ast.ImportFrom))
        for alias in node.names
        if alias.name != "*"
    }
    writes = module_writes(tree)
    candidates: list[tuple[ast.Call, int, bool]] = []
    for node in parameter_candidates(tree):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        if not isinstance(target, ast.Name) or target.id != "model":
            continue
        call = _root_base_call(node.value)
        if call is None:
            continue
        name = _import_base_name(call.func)
        if name is not None and name in imports:
            ambiguous = len(writes["model"]) != 1 or len(writes[name]) != 1
            candidates.append((call, node.lineno, ambiguous))
    return tuple(candidates)


def explicit_instance_root_calls(
    tree: ast.Module,
) -> tuple[tuple[ast.Call, int, bool], ...]:
    """Find explicit instance and property variant roots; verify identity at runtime."""
    writes = module_writes(tree)
    variant_methods = (
        "with_material",
        "with_appearance",
        "with_properties",
        "with_compensation",
    )
    variants = set()
    value: ast.expr | None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            value = node.value
        elif isinstance(node, ast.AnnAssign):
            target = node.target
            value = node.value
        else:
            continue
        if (
            isinstance(target, ast.Name)
            and isinstance(value, ast.Call)
            and isinstance(value.func, ast.Attribute)
            and value.func.attr in variant_methods
        ):
            variants.add(target.id)
    candidates: list[tuple[ast.Call, int, bool]] = []
    for node in parameter_candidates(tree):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        call = _root_base_call(node.value)
        if not isinstance(target, ast.Name) or target.id != "model" or call is None:
            continue
        if isinstance(call.func, ast.Attribute) and call.func.attr == "instance":
            receiver = call.func.value
        elif isinstance(call.func, ast.Name) and call.func.id in variants:
            receiver = call.func
        elif (
            isinstance(call.func, ast.Call)
            and isinstance(call.func.func, ast.Attribute)
            and call.func.func.attr in variant_methods
        ):
            receiver = call.func
        else:
            continue
        while isinstance(receiver, ast.Call) and isinstance(
            receiver.func, ast.Attribute
        ):
            if receiver.func.attr not in variant_methods:
                break
            receiver = receiver.func.value
        name = _import_base_name(receiver)
        ambiguous = len(writes["model"]) != 1 or (
            name is not None and len(writes.get(name, [])) > 1
        )
        candidates.append((call, node.lineno, ambiguous))
    return tuple(candidates)


def module_writes(tree: ast.Module) -> dict[str, list[int]]:
    """Locate writes in the module scope, including control-flow targets."""
    writes: dict[str, list[int]] = {}

    def visit(node: ast.AST) -> None:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            writes.setdefault(node.name, []).append(node.lineno)
            return
        if isinstance(
            node,
            (ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp),
        ):
            return
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            writes.setdefault(node.id, []).append(node.lineno)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                name = alias.asname or alias.name.split(".")[0]
                writes.setdefault(name, []).append(node.lineno)
        for child in ast.iter_child_nodes(node):
            visit(child)

    visit(tree)
    return writes


def _import_base_name(value: ast.expr) -> str | None:
    """Find the imported name at the base of a qualified callable."""
    while isinstance(value, ast.Attribute):
        value = value.value
    return value.id if isinstance(value, ast.Name) else None


def _root_base_call(value: ast.expr | None) -> ast.Call | None:
    """Unwrap only documented presentation methods on the explicit receiver."""
    while (
        isinstance(value, ast.Call)
        and isinstance(value.func, ast.Attribute)
        and value.func.attr in ("with_material", "with_appearance", "with_drawing")
    ):
        value = value.func.value
    return value if isinstance(value, ast.Call) else None


def _root_call(
    tree: ast.Module,
    path: Path | str,
    definitions: dict[str, int],
) -> ast.Call | None:
    writes = module_writes(tree)
    for node in parameter_candidates(tree):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        call = _root_base_call(node.value)
        if (
            not isinstance(target, ast.Name)
            or target.id != "model"
            or not isinstance(call, ast.Call)
            or not isinstance(call.func, ast.Name)
            or call.func.id not in definitions
        ):
            continue
        definition_line = definitions[call.func.id]
        if len(writes["model"]) != 1 or len(writes[call.func.id]) != 1:
            error = ForgeError(
                "AMBIGUOUS_MODEL_ROOT",
                "The explicit model and its root declaration must not be rebound.",
                "model_load",
            )
            error.locate(path, node.lineno)
            raise error
        if definition_line < node.lineno:
            return call
    return None


def _component_decorator(node: ast.expr) -> bool:
    target = node.func if isinstance(node, ast.Call) else node
    return isinstance(target, ast.Name) and target.id in ("component", "assembly")
