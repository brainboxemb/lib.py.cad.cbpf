"""Compile trusted Forge model sources independently of application I/O."""

from __future__ import annotations

import re

from forge.frontend.authoring import collect_roots
from forge.frontend.components.component import Assembly, Component, Occurrence
from forge.frontend.primitives2d.shape import Shape2D
from forge.frontend.primitives3d.shape import Shape
from forge.frontend.sketch import Sketch
from forge.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from forge.ir.model import ModelIR
from forge.model_loader import WarningSink, load_source_bytes
from forge.shared.diagnostics import ForgeError


def compile_model_source(
    data: str | bytes, filename: str, *, logger: WarningSink | None = None
) -> ModelIR:
    """Compile trusted source bytes using a logical diagnostic filename.

    Args:
        data: Python source text or bytes, including any encoding declaration.
        filename: Logical source name, not a path to resolve or open.
        logger: Optional destination for parameter diagnostics.

    Returns:
        Backend-independent model intent with the existing parameter semantics.
    """
    try:
        return _compile(data, filename, logger)
    except ForgeError as error:
        error.locate(filename, _source_line(filename, error))
        raise
    except Exception as error:
        raise _diagnostic(filename, error) from error


def _compile(data: str | bytes, filename: str, logger: WarningSink | None) -> ModelIR:
    with collect_roots() as roots:
        loaded = load_source_bytes(data, filename)
        namespace = loaded.namespace
    configured = [
        obj
        for obj in roots.values()
        if isinstance(obj, (Shape, Component)) and obj._configuration is not None
    ]
    if configured and (
        len(configured) != 1
        or sum(not isinstance(obj, PlacementIR) for obj in roots.values()) != 1
        or ("model" in namespace and namespace["model"] is not configured[0])
    ):
        raise ForgeError(
            "INVALID_CONFIGURATION",
            "Select one configured final design.",
            "model_definition",
        )
    configuration = configured[0]._configuration if configured else None
    if "model" not in namespace and roots:
        result = ModelIR(
            tuple(
                obj if isinstance(obj, PlacementIR) else obj.to_ir()
                for obj in roots.values()
                if isinstance(
                    obj,
                    (
                        Shape,
                        Shape2D,
                        Sketch,
                        Component,
                        Occurrence,
                        PlacementIR,
                    ),
                )
            ),
            configuration=configuration,
        )
        if logger is not None:
            loaded.report_parameters(result, logger)
        return result
    if "model" not in namespace:
        raise ForgeError(
            "MODEL_MISSING",
            "Create a Shape, Shape2D or Sketch object in the model script.",
            "model_load",
        )
    model = namespace["model"]
    if isinstance(model, Assembly) and model._members is not None:
        result = ModelIR(_assembly_objects(model, roots), configuration=configuration)
        if logger is not None:
            loaded.report_parameters(result, logger)
        return result
    if isinstance(model, Occurrence):
        raise ForgeError(
            "INVALID_OCCURRENCE_SOURCE",
            "Select the component or use implicit roots for linked copies.",
            "model_load",
        )
    if not isinstance(model, (Shape, Shape2D, Sketch, Component)):
        raise ForgeError(
            "MODEL_INVALID_TYPE",
            "The variable model must contain a Shape, Shape2D or Sketch object.",
            "model_load",
            details={"actual_type": type(model).__name__},
        )
    if isinstance(model, Component) and roots.get(id(model)) is not model:
        raise ForgeError(
            "INVALID_COMPONENT_CONTEXT",
            "Select a component in the design root, not an escaped child.",
            "model_load",
        )
    intent = model.to_ir()
    actions = tuple(
        obj
        for obj in roots.values()
        if isinstance(obj, PlacementIR) and obj.target is intent
    )
    result = ModelIR((intent, *actions), configuration=configuration)
    if logger is not None:
        loaded.report_parameters(result, logger)
    return result


def _assembly_objects(
    model: Assembly, roots: dict[int, object]
) -> tuple[ComponentIR | OccurrenceIR | PlacementIR, ...]:
    assert model._members is not None
    selected = {}
    for member in model._members:
        if roots.get(id(member)) is not member:
            raise ForgeError(
                "INVALID_ASSEMBLY_MEMBER",
                "Select assembly members in the active design root.",
                "model_load",
            )
        selected[id(member)] = member.to_ir()
    targets = {id(intent) for intent in selected.values()}
    objects: list[ComponentIR | OccurrenceIR | PlacementIR] = []
    for obj in roots.values():
        if id(obj) in selected:
            objects.append(selected[id(obj)])
        elif isinstance(obj, PlacementIR) and id(obj.target) in targets:
            objects.append(obj)
    return tuple(objects)


def _source_line(filename: str, error: Exception) -> int | None:
    trace = error.__traceback__
    line = None
    while trace is not None:
        if trace.tb_frame.f_code.co_filename == filename:
            line = trace.tb_lineno
        trace = trace.tb_next
    return line


def _diagnostic(filename: str, error: Exception) -> ForgeError:
    line = _source_line(filename, error)
    column = None
    code = "MODEL_EXECUTION_ERROR"
    message = f"{type(error).__name__}: {error}"
    details: dict[str, object] = {"exception_type": type(error).__name__}
    if isinstance(error, SyntaxError):
        code = "MODEL_SYNTAX_ERROR"
        if error.filename == filename:
            line = error.lineno
            column = error.offset
    elif isinstance(error, ImportError) and error.name == "forge":
        match = re.match(r"cannot import name '([^']+)' from 'forge'", str(error))
        if match and line is not None:
            symbol = match.group(1)
            code = "API_SYMBOL_UNAVAILABLE"
            message = f"{symbol} is not available in the current Forge API."
            details["symbol"] = symbol
    diagnostic = ForgeError(code, message, "model_load", details=details)
    diagnostic.locate(filename, line, column)
    return diagnostic
