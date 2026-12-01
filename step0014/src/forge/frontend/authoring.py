"""Context-local collection of independent authored geometry roots."""

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar

_ROOTS: ContextVar[dict[int, object] | None] = ContextVar("roots", default=None)


@contextmanager
def collect_roots() -> Iterator[dict[int, object]]:
    """Collect roots only for the lifetime of one model script."""
    roots: dict[int, object] = {}
    token = _ROOTS.set(roots)
    try:
        yield roots
    finally:
        _ROOTS.reset(token)


def register(result: object, *operands: object) -> None:
    """Replace consumed roots by identity, not by geometric equality."""
    roots = _ROOTS.get()
    if roots is not None:
        for operand in operands:
            roots.pop(id(operand), None)
        roots[id(result)] = result
