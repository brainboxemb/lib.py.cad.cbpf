"""Parse trusted Python model source without executing it."""

import ast
from pathlib import Path


def parse_model(path: Path) -> ast.Module:
    """Parse the original source with its filename for Python diagnostics."""
    return ast.parse(path.read_bytes(), filename=str(path))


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
