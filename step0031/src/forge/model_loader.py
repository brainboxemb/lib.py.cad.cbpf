"""Execute one trusted model script with scoped automatic parameter binding."""

import logging
from dataclasses import dataclass
from pathlib import Path

from forge.frontend.parameters import Parameter, bind_parameter, track_num_reads
from forge.ir.model import ModelIR
from forge.model_parser import module_writes, parse_model
from forge.model_preprocessor import BINDING_NAME, preprocess_model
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
            declarations[name] = result
        return result

    namespace: dict[str, object] = {
        "__name__": "<run_path>",
        "__file__": str(path),
        "__package__": "",
        BINDING_NAME: bind,
    }
    code = compile(preprocess_model(tree), str(path), "exec")
    with track_num_reads() as reads:
        exec(code, namespace)
    for name, declaration in declarations.items():
        if namespace.get(name) is not declaration:
            raise ForgeError(
                "PARAMETER_REASSIGNMENT",
                f"Parameter {name!r} was rebound during model execution.",
                "model_load",
            )
    namespace.pop(BINDING_NAME, None)
    return LoadedSource(namespace, declarations, reads)
