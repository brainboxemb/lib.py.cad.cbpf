"""Bind component instances without changing class or occurrence identity."""

import inspect
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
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
    if _uses_fields(cls):
        values = _field_arguments(cls, args, kwargs)
        instance = cls()
        for name, value in values.items():
            setattr(instance, name, _bind_value(name, value, declare))
        return instance

    if declare is None:
        return cls(*args, **kwargs)
    bound = _constructor_arguments(cls, args, kwargs)
    for name, value in bound.arguments.items():
        bound.arguments[name] = _bind_value(name, value, declare)
    return cls(*bound.args, **bound.kwargs)


def instance_arguments(
    cls: type, args: tuple[object, ...], kwargs: dict[str, object]
) -> tuple[object, ...]:
    """Canonical reusable arguments with exact literal types and symbolic identity."""
    values = (
        _field_arguments(cls, args, kwargs)
        if _uses_fields(cls)
        else _constructor_arguments(cls, args, kwargs).arguments
    )
    return tuple((name, _argument_key(value)) for name, value in values.items())


@dataclass(frozen=True, eq=False)
class _Identity:
    value: object

    def __hash__(self) -> int:
        return id(self.value)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, _Identity) and self.value is other.value


def _argument_key(value: object) -> object:
    if isinstance(value, Expression):
        return _Identity(value.ir)
    if isinstance(value, Enum):
        return _Identity(value)
    if type(value) is float:
        return (float, value.hex())
    if value is None or type(value) in (bool, int, str):
        return (type(value), value)
    if type(value) is tuple:
        return (tuple, tuple(_argument_key(item) for item in value))
    raise ForgeError(
        "INSTANCE_ARGUMENT_UNSUPPORTED",
        "Use immutable scalar, enum, tuple or symbolic instance parameters.",
        "model_definition",
    )


def _uses_fields(cls: type) -> bool:
    return (
        inspect.getattr_static(cls, "__init__") is object.__init__
        and inspect.getattr_static(cls, "__new__") is object.__new__
    )


def _field_arguments(
    cls: type, args: tuple[object, ...], kwargs: dict[str, object]
) -> dict[str, object]:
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
    return values


def _constructor_arguments(
    cls: type, args: tuple[object, ...], kwargs: dict[str, object]
) -> inspect.BoundArguments:
    signature = inspect.signature(cls)
    if any(
        item.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD)
        for item in signature.parameters.values()
    ):
        raise ForgeError(
            "ROOT_VARIADIC_ARGUMENTS",
            "A parameterized component root or instance needs named "
            "constructor arguments.",
            "model_definition",
        )
    try:
        bound = signature.bind(*args, **kwargs)
    except TypeError as error:
        raise ForgeError(
            "COMPONENT_ARGUMENTS_INVALID", str(error), "model_definition"
        ) from error
    bound.apply_defaults()
    return bound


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
