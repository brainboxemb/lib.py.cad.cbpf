"""Prepare automatic parameter bindings without executing model code."""

import ast

from cbpf.compilation.parser import (
    dimensioned_constant_candidates,
    parameter_candidates,
)

BINDING_NAME = "_forge_bind_parameter"
ROOT_BINDING_NAME = "_forge_bind_root"
COMPONENT_ROOT_BINDING_NAME = "_forge_bind_component_root"
IMPORTED_ROOT_BINDING_NAME = "_forge_bind_imported_root"
INSTANCE_ROOT_BINDING_NAME = "_forge_bind_instance_root"


def preprocess_model(
    tree: ast.Module,
    root_call: ast.Call | None = None,
    component_call: ast.Call | None = None,
    imported_calls: tuple[tuple[ast.Call, int, bool], ...] = (),
    instance_calls: tuple[tuple[ast.Call, int, bool], ...] = (),
) -> ast.Module:
    """Wrap each candidate RHS once, retaining its original source location.

    Ordinary functions, classes and control-flow blocks are not traversed.
    The model loader supplies the runtime binding under BINDING_NAME.
    """
    for selected, binding in (
        (root_call, ROOT_BINDING_NAME),
        (component_call, COMPONENT_ROOT_BINDING_NAME),
    ):
        if selected is not None:
            function = selected.func
            selected.func = ast.copy_location(
                ast.Name(id=binding, ctx=ast.Load()), function
            )
            selected.args.insert(0, function)
    instance_ids = {id(selected) for selected, _, _ in instance_calls}
    ordinary = tuple(item for item in imported_calls if id(item[0]) not in instance_ids)
    for selected, line, ambiguous in (*ordinary, *instance_calls):
        if selected is root_call or selected is component_call:
            continue
        function = selected.func
        selected.func = ast.copy_location(
            ast.Name(
                id=INSTANCE_ROOT_BINDING_NAME
                if id(selected) in instance_ids
                else IMPORTED_ROOT_BINDING_NAME,
                ctx=ast.Load(),
            ),
            function,
        )
        selected.args[:0] = [
            function,
            ast.Constant(value=line),
            ast.Constant(value=ambiguous),
        ]
    for node in (*parameter_candidates(tree), *dimensioned_constant_candidates(tree)):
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
