"""Bind component instances without changing class or occurrence identity."""

import inspect
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from enum import Enum
from types import FunctionType
from typing import Any

from forge.frontend.parameters import Expression, Parameter, bind_parameter
from forge.shared.diagnostics import ForgeError

Declaration = Callable[[Parameter], None]
_ROOT: ContextVar[tuple[object, Declaration] | None] = ContextVar(
    "component_root", default=None
)


def mark_component_factory(factory: object) -> None:
    """Mark the exact decorated callable, not a wrapper copying its attributes."""
    setattr(factory, "_forge_component_factory", factory)


def is_component_factory(factory: object) -> bool:
    """Recognize only a genuine component factory without invoking user code."""
    return (
        isinstance(factory, FunctionType)
        and getattr(factory, "_forge_component_factory", None) is factory
    )


@contextmanager
def select_component_root(factory: object, declare: Declaration) -> Iterator[None]:
    """Mark exactly one explicit standalone call during trusted source loading."""
    token = _ROOT.set((factory, declare))
    try:
        yield
    finally:
        _ROOT.reset(token)


def take_root_binding(factory: object) -> Declaration | None:
    """Consume only the selected factory's binding, never its nested children."""
    selected = _ROOT.get()
    if selected is None or selected[0] is not factory:
        return None
    _ROOT.set(None)
    return selected[1]


def instantiate_component(
    cls: type,
    args: tuple[object, ...],
    kwargs: dict[str, object],
    declare: Declaration | None,
) -> Any:
    """Construct once using a normal constructor or plain inherited fields."""
    if (
        inspect.getattr_static(cls, "__init__") is object.__init__
        and inspect.getattr_static(cls, "__new__") is object.__new__
    ):
        values = _class_fields(cls)
        names = tuple(values)
        if len(args) > len(names):
            raise ForgeError(
                "COMPONENT_ARGUMENTS_INVALID",
                "Too many positional component field values.",
                "model_definition",
            )
        assigned = set(names[: len(args)])
        values.update(zip(names, args))
        for name, value in kwargs.items():
            if name not in values or name in assigned:
                raise ForgeError(
                    "COMPONENT_ARGUMENTS_INVALID",
                    f"Unknown or repeated component field {name!r}.",
                    "model_definition",
                )
            values[name] = value
        instance = cls()
        for name, value in values.items():
            setattr(instance, name, _bind_value(name, value, declare))
        return instance

    if declare is None:
        return cls(*args, **kwargs)
    signature = inspect.signature(cls)
    if any(
        item.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD)
        for item in signature.parameters.values()
    ):
        raise ForgeError(
            "ROOT_VARIADIC_ARGUMENTS",
            "A parameterized component root needs named constructor arguments.",
            "model_definition",
        )
    try:
        bound = signature.bind(*args, **kwargs)
    except TypeError as error:
        raise ForgeError(
            "COMPONENT_ARGUMENTS_INVALID", str(error), "model_definition"
        ) from error
    bound.apply_defaults()
    for name, value in bound.arguments.items():
        bound.arguments[name] = _bind_value(name, value, declare)
    return cls(*bound.args, **bound.kwargs)


def _class_fields(cls: type) -> dict[str, object]:
    values: dict[str, object] = {}
    for base in reversed(cls.__mro__):
        if base is object:
            continue
        for name, value in vars(base).items():
            if name.startswith("__") or name.isupper() or name == "name":
                continue
            if value is None or isinstance(
                value, (int, float, str, tuple, Expression, Enum)
            ):
                values[name] = value
            else:
                values.pop(name, None)
    return values


def _bind_value(name: str, value: object, declare: Declaration | None) -> object:
    if declare is None or name.startswith("_") or name.isupper():
        return value
    result = value if isinstance(value, Expression) else bind_parameter(name, value)
    if isinstance(result, Parameter):
        declare(result)
    return result
