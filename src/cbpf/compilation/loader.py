"""Execute one trusted model script with scoped automatic parameter binding."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol

from cbpf.compilation.parser import (
    explicit_instance_root_calls,
    imported_root_calls,
    module_writes,
    parse_model_bytes,
    root_component_call,
    root_function_call,
)
from cbpf.compilation.preprocessor import (
    BINDING_NAME,
    COMPONENT_ROOT_BINDING_NAME,
    IMPORTED_ROOT_BINDING_NAME,
    INSTANCE_ROOT_BINDING_NAME,
    ROOT_BINDING_NAME,
    preprocess_model,
)
from cbpf.compilation.root_parameter_binding import (
    bind_root_arguments,
    is_imported_root_function,
    register_declaration,
)
from cbpf.frontend.components.parameters import (
    is_component_factory,
    select_component_root,
)
from cbpf.frontend.parameters import (
    Parameter,
    bind_parameter,
    track_num_reads,
    track_parameter_declarations,
)
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR
from cbpf.shared.diagnostics import ForgeError

if TYPE_CHECKING:
    from pathlib import Path


class WarningSink(Protocol):
    """Minimal warning interface shared by standalone and embedded adapters."""

    def warning(self, message: object, *args: object) -> None:
        """Receive a diagnostic without requiring Python logging."""


@dataclass(frozen=True)
class LoadedSource:
    """Script namespace and diagnostics inputs, isolated to this load."""

    namespace: dict[str, object]
    declarations: dict[str, Parameter]
    num_reads: set[str]
    authored_parameters: tuple[ParameterIR, ...] = ()

    def report_parameters(self, model: ModelIR, logger: WarningSink) -> None:
        """Report declarations that have no or only partial native dependencies."""
        native = {item.name for item in model.parameters}
        for name in sorted(self.declarations.keys() - native - self.num_reads):
            logger.warning("Unused parameter %s; not published.", name)
        for name in sorted(self.num_reads):
            if name in native:
                logger.warning(
                    "Parameter %s also read via num(); partial dependency.", name
                )
            else:
                logger.warning(
                    "Parameter %s read via num(); no native dependency.", name
                )


def load_source(path: Path) -> LoadedSource:
    """Parse, preprocess and execute trusted Python with original line numbers."""
    return load_source_bytes(path.read_bytes(), str(path))


def load_source_bytes(data: str | bytes, filename: str) -> LoadedSource:
    """Execute trusted in-memory source using the shared parameter preprocessor."""
    tree = parse_model_bytes(data, filename)
    writes = module_writes(tree)
    declarations: dict[str, Parameter] = {}
    module_declarations: dict[str, Parameter] = {}
    root = root_function_call(tree, filename)
    component_root = root_component_call(tree, filename)
    imported_roots = imported_root_calls(tree)
    instance_roots = explicit_instance_root_calls(tree)

    def bind(name: str, value: object) -> object:
        result = bind_parameter(name, value)
        if isinstance(result, Parameter):
            register_declaration(declarations, result)
            if declarations.get(name) is not result:
                return result
            if len(writes.get(name, [])) > 1:
                error = ForgeError(
                    "PARAMETER_REASSIGNMENT",
                    f"Parameter {name!r} must have one module declaration.",
                    "model_load",
                )
                error.locate(filename, writes[name][1])
                raise error
            module_declarations[name] = result
        return result

    def bind_root(
        function: Callable[..., object], /, *args: object, **kwargs: object
    ) -> object:
        return bind_root_arguments(function, args, kwargs, declarations)

    def bind_component_root(
        factory: Callable[..., object], /, *args: object, **kwargs: object
    ) -> object:
        with select_component_root(
            factory, lambda parameter: register_declaration(declarations, parameter)
        ):
            return factory(*args, **kwargs)

    def bind_imported_root(
        factory: Callable[..., object],
        line: int,
        ambiguous: bool,
        /,
        *args: object,
        **kwargs: object,
    ) -> object:
        component = is_component_factory(factory)
        if not component and not is_imported_root_function(factory):
            return factory(*args, **kwargs)
        if ambiguous:
            error = ForgeError(
                "AMBIGUOUS_MODEL_ROOT",
                "The explicit model and its root declaration must not be rebound.",
                "model_load",
            )
            error.locate(filename, line)
            raise error
        if component:
            return bind_component_root(factory, *args, **kwargs)
        return bind_root(factory, *args, **kwargs)

    def bind_instance_root(
        factory: Callable[..., object],
        line: int,
        ambiguous: bool,
        /,
        *args: object,
        **kwargs: object,
    ) -> object:
        if not is_component_factory(factory):
            return factory(*args, **kwargs)
        return bind_imported_root(factory, line, ambiguous, *args, **kwargs)

    namespace: dict[str, object] = {
        "__name__": "<run_path>",
        "__file__": filename,
        "__package__": "",
        BINDING_NAME: bind,
        ROOT_BINDING_NAME: bind_root,
        COMPONENT_ROOT_BINDING_NAME: bind_component_root,
        IMPORTED_ROOT_BINDING_NAME: bind_imported_root,
        INSTANCE_ROOT_BINDING_NAME: bind_instance_root,
    }
    code = compile(
        preprocess_model(tree, root, component_root, imported_roots, instance_roots),
        filename,
        "exec",
    )
    with track_num_reads() as reads, track_parameter_declarations() as authored:
        exec(code, namespace)
    for name, declaration in module_declarations.items():
        if namespace.get(name) is not declaration:
            raise ForgeError(
                "PARAMETER_REASSIGNMENT",
                f"Parameter {name!r} was rebound during model execution.",
                "model_load",
            )
    namespace.pop(BINDING_NAME, None)
    namespace.pop(ROOT_BINDING_NAME, None)
    namespace.pop(COMPONENT_ROOT_BINDING_NAME, None)
    namespace.pop(IMPORTED_ROOT_BINDING_NAME, None)
    namespace.pop(INSTANCE_ROOT_BINDING_NAME, None)
    return LoadedSource(namespace, declarations, reads, tuple(authored))
