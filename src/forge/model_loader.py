"""Execute one trusted model script with scoped automatic parameter binding."""

import logging
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from forge.frontend.component_parameters import select_component_root
from forge.frontend.parameters import Parameter, bind_parameter, track_num_reads
from forge.ir.model import ModelIR
from forge.model_parser import (
    module_writes,
    parse_model,
    root_component_call,
    root_function_call,
)
from forge.model_preprocessor import (
    BINDING_NAME,
    COMPONENT_ROOT_BINDING_NAME,
    ROOT_BINDING_NAME,
    preprocess_model,
)
from forge.root_parameter_binding import bind_root_arguments, register_declaration
from forge.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class LoadedSource:
    """Script namespace and diagnostics inputs, isolated to this load."""

    namespace: dict[str, object]
    declarations: dict[str, Parameter]
    num_reads: set[str]

    def report_parameters(self, model: ModelIR, logger: logging.Logger) -> None:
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
    tree = parse_model(path)
    writes = module_writes(tree)
    declarations: dict[str, Parameter] = {}
    module_declarations: dict[str, Parameter] = {}
    root = root_function_call(tree, path)
    component_root = root_component_call(tree, path)

    def bind(name: str, value: object) -> object:
        result = bind_parameter(name, value)
        if isinstance(result, Parameter):
            if len(writes.get(name, [])) > 1:
                error = ForgeError(
                    "PARAMETER_REASSIGNMENT",
                    f"Parameter {name!r} must have one module declaration.",
                    "model_load",
                )
                error.locate(path, writes[name][1])
                raise error
            register_declaration(declarations, result)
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

    namespace: dict[str, object] = {
        "__name__": "<run_path>",
        "__file__": str(path),
        "__package__": "",
        BINDING_NAME: bind,
        ROOT_BINDING_NAME: bind_root,
        COMPONENT_ROOT_BINDING_NAME: bind_component_root,
    }
    code = compile(preprocess_model(tree, root, component_root), str(path), "exec")
    with track_num_reads() as reads:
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
    return LoadedSource(namespace, declarations, reads)
