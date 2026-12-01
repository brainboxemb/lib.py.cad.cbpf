"""Prepare automatic parameter bindings without executing model code."""

import ast

from forge.model_parser import parameter_candidates

BINDING_NAME = "_forge_bind_parameter"


def preprocess_model(tree: ast.Module) -> ast.Module:
    """Wrap each candidate RHS once, retaining its original source location.

    Ordinary functions, classes and control-flow blocks are not traversed.
    The model loader supplies the runtime binding under BINDING_NAME.
    """
    for node in parameter_candidates(tree):
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        assert isinstance(target, ast.Name)
        assert node.value is not None
        call = ast.Call(
            func=ast.Name(id=BINDING_NAME, ctx=ast.Load()),
            args=[ast.Constant(value=target.id), node.value],
            keywords=[],
        )
        node.value = ast.copy_location(call, node.value)
    return ast.fix_missing_locations(tree)
