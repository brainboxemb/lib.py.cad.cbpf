"""Context-local root collection and component ownership."""

from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field

from cbpf.shared.diagnostics import ForgeError


@dataclass
class AuthoringScope:
    """Roots and shared identity records for one authored owner."""

    roots: dict[int, object] = field(default_factory=dict)
    owners: dict[int, tuple[object, object]] = field(default_factory=dict)
    component: bool = False
    definitions: dict[tuple[object, ...], object] = field(default_factory=dict)


_SCOPE: ContextVar[AuthoringScope | None] = ContextVar("scope", default=None)


@contextmanager
def collect_roots() -> Iterator[dict[int, object]]:
    """Collect roots only for the lifetime of one model script."""
    scope = AuthoringScope()
    token = _SCOPE.set(scope)
    try:
        yield scope.roots
    finally:
        _SCOPE.reset(token)


@contextmanager
def collect_component() -> Iterator[dict[int, object]]:
    """Collect independent local roots; restore the surrounding owner."""
    parent = _SCOPE.get()
    scope = AuthoringScope(owners=parent.owners if parent else {}, component=True)
    token = _SCOPE.set(scope)
    try:
        yield scope.roots
    finally:
        _SCOPE.reset(token)


def find_definition(key: tuple[object, ...]) -> object | None:
    """Find a completed reusable definition only in the active owner."""
    scope = _SCOPE.get()
    return None if scope is None else scope.definitions.get(key)


def remember_definition(key: tuple[object, ...], definition: object) -> None:
    """Remember a completed local definition for subsequent explicit instances."""
    scope = _SCOPE.get()
    if scope is not None:
        require_copy_source(definition)
        scope.definitions[key] = definition


def require_owned(*objects: object) -> None:
    """Reject geometry authored in another owner."""
    scope = _SCOPE.get()
    if scope is None:
        return
    for obj in objects:
        record = scope.owners.get(id(obj))
        if (record is not None and record[1] is not scope) or (
            record is None and scope.component
        ):
            raise ForgeError(
                "CROSS_COMPONENT_REFERENCE",
                "Geometry must be authored and used in the same component.",
                "model_definition",
            )


def require_body_copy_source(source: object) -> None:
    """Require a current authored source when copying inside an owner."""
    require_owned(source)
    scope = _SCOPE.get()
    if scope is not None and scope.roots.get(id(source)) is not source:
        raise ForgeError(
            "INVALID_BODY_COPY",
            "Copy requires a current body root in the active owner.",
            "model_definition",
        )


def require_copy_source(source: object) -> None:
    """Allow copies only of an earlier root in the active design scope."""
    if getattr(source, "_exploded_views", ()):
        raise ForgeError(
            "INVALID_EXPLODED_VIEW",
            "Compose and copy before declaring final exploded views.",
            "model_definition",
        )
    scope = _SCOPE.get()
    if scope is not None and (scope.roots.get(id(source)) is not source):
        raise ForgeError(
            "INVALID_OCCURRENCE_SOURCE",
            "Copy a completed component or occurrence in the active owner.",
            "model_definition",
        )


def active_owner_roots(*, required: bool = True) -> tuple[object, ...]:
    """Return an immutable snapshot of the current ordered authoring scope."""
    scope = _SCOPE.get()
    if scope is None:
        if not required:
            return ()
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Relative placement requires an active design owner.",
            "model_definition",
        )
    return tuple(scope.roots.values())


def require_material_roots(
    *operands: object, operation: str, code: str
) -> tuple[object, ...]:
    """Require exact current operands and return the other active roots."""
    require_application(*operands)
    scope = _SCOPE.get()
    if scope is None:
        return ()
    if any(scope.roots.get(id(obj)) is not obj for obj in operands):
        raise ForgeError(
            code,
            f"{operation} requires current body roots in the active owner.",
            "model_definition",
        )
    consumed = {id(obj) for obj in operands}
    return tuple(obj for key, obj in scope.roots.items() if key not in consumed)


def require_root_occurrence_pattern(source: object) -> None:
    """Require a completed source in the current design root."""
    scope = _SCOPE.get()
    if scope is None or scope.component or scope.roots.get(id(source)) is not source:
        raise ForgeError(
            "INVALID_OCCURRENCE_PATTERN",
            "Pattern a completed component in the design root.",
            "model_definition",
        )
    require_application(source)


def register_placement(target: object, action: object) -> None:
    """Append an action targeting a completed root of this model."""
    scope = _SCOPE.get()
    if scope is None or scope.roots.get(id(target)) is not target:
        raise ForgeError(
            "INVALID_PLACEMENT_TARGET",
            "Place a completed occurrence in the active owner.",
            "model_definition",
        )
    register(action)


def require_final_configuration(
    target: object, *, allow_local_sheet: bool = False
) -> None:
    """Configure a final root; only an automatic sheet switch may be local."""
    scope = _SCOPE.get()
    if scope is not None and (
        (scope.component and not allow_local_sheet)
        or scope.roots.get(id(target)) is not target
    ):
        raise ForgeError(
            "INVALID_CONFIGURATION",
            "Configure the final document root.",
            "model_definition",
        )


def require_final_parameter_edit(target: object) -> None:
    """Edit only a completed root, not geometry still being constructed."""
    scope = _SCOPE.get()
    if scope is not None and (
        scope.component or scope.roots.get(id(target)) is not target
    ):
        raise ForgeError(
            "INVALID_PARAMETER_EDIT", "Set the final model.", "model_definition"
        )


def require_final_drawing(target: object) -> None:
    """Allow drawing declarations only on a completed final-design root."""
    scope = _SCOPE.get()
    if scope is not None and (
        scope.component or scope.roots.get(id(target)) is not target
    ):
        raise ForgeError(
            "INVALID_DRAWING",
            "Declare drawings on a completed final document occurrence.",
            "model_definition",
        )


def require_final_exploded(targets: tuple[object, ...]) -> None:
    """Allow presentation only on completed document roots."""
    scope = _SCOPE.get()
    if scope is not None and (
        scope.component or any(scope.roots.get(id(obj)) is not obj for obj in targets)
    ):
        raise ForgeError(
            "INVALID_EXPLODED_VIEW",
            "Declare exploded views on the final assembly.",
            "model_definition",
        )


def require_application(*operands: object) -> None:
    """Preflight ownership and configured roots without changing the scope."""
    if _SCOPE.get() is not None:
        require_owned(*operands)
        if any(
            getattr(operand, "_configuration", None) is not None for operand in operands
        ):
            raise ForgeError(
                "INVALID_CONFIGURATION",
                "Configure after geometry is complete.",
                "model_definition",
            )
        if any(getattr(operand, "_parameter_edits", ()) for operand in operands):
            raise ForgeError(
                "INVALID_PARAMETER_EDIT",
                "Set parameters after geometry is complete.",
                "model_definition",
            )


def track_owned(obj: object, *, support: object | None = None) -> None:
    """Record a non-root identity without creating independent geometry."""
    scope = _SCOPE.get()
    if scope is not None:
        if support is not None:
            require_owned(support)
        if id(obj) in scope.owners:
            require_owned(obj)
        scope.owners[id(obj)] = (obj, scope)


@contextmanager
def atomic_registration() -> Iterator[None]:
    """Restore the existing ordered scope in place if application commit fails."""
    scope = _SCOPE.get()
    if scope is None:
        yield
        return
    roots, owners = scope.roots.copy(), scope.owners.copy()
    definitions = scope.definitions.copy()
    try:
        yield
    except BaseException:
        scope.roots.clear()
        scope.roots.update(roots)
        scope.owners.clear()
        scope.owners.update(owners)
        scope.definitions.clear()
        scope.definitions.update(definitions)
        raise


def register(result: object, *operands: object, intent: object | None = None) -> None:
    """Replace consumed roots by identity and retain their owner records."""
    scope = _SCOPE.get()
    if scope is not None:
        require_application(*operands)
        for operand in operands:
            scope.roots.pop(id(operand), None)
        scope.roots[id(result)] = result
        scope.owners[id(result)] = (result, scope)
        if intent is not None:
            scope.owners[id(intent)] = (intent, scope)
