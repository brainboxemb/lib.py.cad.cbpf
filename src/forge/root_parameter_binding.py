"""Bind only the explicitly selected function-root signature."""

import inspect
from collections.abc import Callable

from forge.frontend.parameters import Parameter, bind_parameter
from forge.ir.parameter import ParameterIR
from forge.shared.diagnostics import ForgeError


def bind_root_arguments(
    function: Callable[..., object],
    args: tuple[object, ...],
    kwargs: dict[str, object],
    declarations: dict[str, Parameter],
) -> object:
    """Bind root inputs once and call the original ordinary Python function."""
    signature = inspect.signature(function)
    if any(
        item.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD)
        for item in signature.parameters.values()
    ):
        raise ForgeError(
            "ROOT_VARIADIC_ARGUMENTS",
            "A parameterized model root needs explicitly named arguments.",
            "model_load",
        )
    try:
        bound = signature.bind(*args, **kwargs)
    except TypeError as error:
        raise ForgeError("ROOT_ARGUMENTS_INVALID", str(error), "model_load") from error
    bound.apply_defaults()
    for name, value in bound.arguments.items():
        if name.startswith("_") or name.isupper():
            continue
        result = value if isinstance(value, Parameter) else bind_parameter(name, value)
        if isinstance(result, Parameter):
            register_declaration(declarations, result)
        bound.arguments[name] = result
    return function(*bound.args, **bound.kwargs)


def is_imported_root_function(function: object) -> bool:
    """Recognize plain Python root functions without binding Forge API calls."""
    return (
        inspect.isfunction(function)
        and (function.__module__ or "").partition(".")[0] != "forge"
        and not hasattr(function, "__wrapped__")
    )


def register_declaration(
    declarations: dict[str, Parameter], parameter: Parameter
) -> None:
    """Reject distinct declarations that would claim the same native name."""
    assert isinstance(parameter.ir, ParameterIR)
    name = parameter.ir.name
    previous = declarations.get(name)
    if previous is not None and previous is not parameter:
        raise ForgeError("PARAMETER_NAME_CONFLICT", name, "model_definition")
    declarations[name] = parameter
