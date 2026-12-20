"""Compile trusted Forge model sources independently of application I/O."""

from __future__ import annotations

import re

from cbpf.compilation.loader import LoadedSource, WarningSink, load_source_bytes
from cbpf.frontend.authoring import collect_roots
from cbpf.frontend.components.component import (
    Assembly,
    Component,
    Occurrence,
    OccurrencePattern,
    ordered_occurrence_roots,
)
from cbpf.frontend.parameters import Parameter
from cbpf.frontend.shapes.shape import Shape
from cbpf.frontend.shapes.shape3d import Shape3D
from cbpf.frontend.sketches.sketch import Sketch
from cbpf.ir.component import JointIR, PlacementIR, validate_owner
from cbpf.ir.drawing import DrawingIR
from cbpf.ir.exploded_view import invalid_exploded
from cbpf.ir.model import ModelIR
from cbpf.ir.parameter import ParameterIR, parameter_references
from cbpf.ir.parameter_edits import invalid_edit
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.shape import SplitIR, SplitSideIR, split_history
from cbpf.shared.diagnostics import ForgeError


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
        if isinstance(obj, (Shape3D, Component)) and obj._configuration is not None
    ]
    if configured and (
        len(configured) != 1
        or sum(not isinstance(obj, (PlacementIR, JointIR)) for obj in roots.values())
        != 1
        or ("model" in namespace and namespace["model"] is not configured[0])
    ):
        raise ForgeError(
            "INVALID_CONFIGURATION",
            "Select one configured final design.",
            "model_definition",
        )
    configuration = configured[0]._configuration if configured else None
    edited = [
        obj
        for obj in roots.values()
        if isinstance(obj, (Shape3D, Component)) and obj._parameter_edits
    ]
    if edited and (
        len(edited) != 1
        or sum(not isinstance(obj, (PlacementIR, JointIR)) for obj in roots.values())
        != 1
        or ("model" in namespace and namespace["model"] is not edited[0])
    ):
        raise invalid_edit("Select one final design for parameter edits.")
    parameter_edits = edited[0]._parameter_edits if edited else ()
    view_models = {
        id(obj): obj
        for obj in (*namespace.values(), *roots.values())
        if isinstance(obj, Assembly) and obj._exploded_views
    }
    selected = namespace.get("model")
    if view_models and (
        len(view_models) != 1 or view_models.get(id(selected)) is not selected
    ):
        raise invalid_exploded("Select the final view-bearing assembly as model.")
    views = selected._exploded_views if isinstance(selected, Assembly) else ()
    active = selected._active_exploded_view if isinstance(selected, Assembly) else None
    patterns = tuple(
        obj.to_ir() for obj in roots.values() if isinstance(obj, OccurrencePattern)
    )
    if patterns:
        ordered = tuple(
            obj if isinstance(obj, (PlacementIR, JointIR)) else obj.to_ir()
            for obj in roots.values()
            if isinstance(
                obj, (Component, Occurrence, OccurrencePattern, PlacementIR, JointIR)
            )
        )
        validate_owner(ordered)
    if "model" not in namespace and roots:
        result = ModelIR(
            tuple(
                obj if isinstance(obj, (PlacementIR, JointIR)) else obj.to_ir()
                for obj in roots.values()
                if isinstance(
                    obj,
                    (
                        Shape,
                        Sketch,
                        Component,
                        Occurrence,
                        OccurrencePattern,
                        PlacementIR,
                        JointIR,
                    ),
                )
            ),
            configuration=configuration,
            parameter_edits=parameter_edits,
            drawings=_drawings(tuple(roots.values())),
        )
        _validate_edit_scope(result, loaded)
        if logger is not None:
            loaded.report_parameters(result, logger)
        return result
    if "model" not in namespace:
        raise ForgeError(
            "MODEL_MISSING",
            "Create a 2D shape, 3D shape, Sketch or Component object in the model script.",
            "model_load",
        )
    model = namespace["model"]
    if isinstance(model, Assembly) and model._members is not None:
        result = ModelIR(
            ordered_occurrence_roots(roots.values(), selected=model._members),
            configuration=configuration,
            parameter_edits=parameter_edits,
            drawings=_drawings(model._members),
            exploded_views=views,
            active_exploded_view=active,
        )
        _validate_edit_scope(result, loaded)
        if logger is not None:
            loaded.report_parameters(result, logger)
        return result
    if isinstance(model, OccurrencePattern):
        if roots.get(id(model)) is not model:
            raise ForgeError(
                "INVALID_OCCURRENCE_PATTERN",
                "Select a current pattern root.",
                "model_load",
            )
        pattern_intent = model.to_ir()
        if any(
            isinstance(obj, JointIR)
            and (
                obj.parent is pattern_intent.source
                or obj.child is pattern_intent.source
            )
            for obj in roots.values()
        ):
            raise ForgeError(
                "INVALID_OCCURRENCE_PATTERN",
                "An attached occurrence cannot be a terminal pattern source.",
                "model_load",
            )
        pattern_actions = tuple(
            obj
            for obj in roots.values()
            if isinstance(obj, PlacementIR) and obj.target is pattern_intent.source
        )
        sources = tuple(
            obj
            for obj in roots.values()
            if isinstance(obj, Component) and obj.to_ir() is pattern_intent.source
        )
        result = ModelIR(
            (pattern_intent.source, *pattern_actions, pattern_intent),
            drawings=_drawings(sources),
        )
        _validate_edit_scope(result, loaded)
        if logger is not None:
            loaded.report_parameters(result, logger)
        return result
    if isinstance(model, Occurrence):
        raise ForgeError(
            "INVALID_OCCURRENCE_SOURCE",
            "Select the component or use implicit roots for linked copies.",
            "model_load",
        )
    if not isinstance(model, (Shape, Sketch, Component)):
        raise ForgeError(
            "MODEL_INVALID_TYPE",
            "The variable model must contain a 2D shape, 3D shape, Sketch or Component object.",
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
    if isinstance(model, Shape3D) and isinstance(model.to_ir().geometry, SplitIR):
        for root in roots.values():
            if isinstance(root, Shape3D):
                side = split_history(root.to_ir())
                if isinstance(side, SplitSideIR) and side.producer is intent:
                    raise ForgeError(
                        "INVALID_SPLIT",
                        "Select current Split roles, not the consumed partition.",
                        "model_load",
                    )
    if any(
        isinstance(obj, JointIR) and (obj.parent is intent or obj.child is intent)
        for obj in roots.values()
    ):
        raise ForgeError(
            "INVALID_JOINT", "Select both attached occurrences.", "model_load"
        )
    actions = tuple(
        obj
        for obj in roots.values()
        if isinstance(obj, PlacementIR) and obj.target is intent
    )
    result = ModelIR(
        (intent, *actions),
        configuration=configuration,
        drawings=_drawings((model,)),
        parameter_edits=parameter_edits,
        exploded_views=views,
        active_exploded_view=active,
    )
    _validate_edit_scope(result, loaded)
    if logger is not None:
        loaded.report_parameters(result, logger)
    return result


def _validate_edit_scope(model: ModelIR, loaded: LoadedSource) -> None:
    if not model.parameter_edits:
        return
    geometry: dict[str, ParameterIR] = {}
    resolve_parameters(model.objects, sources=geometry)
    allowed = {id(value) for value in geometry.values()}
    allowed.update(id(value.ir) for value in loaded.declarations.values())
    allowed.update(id(value) for value in loaded.authored_parameters)
    allowed.update(
        id(value.ir)
        for value in loaded.namespace.values()
        if isinstance(value, Parameter)
    )
    for edit in model.parameter_edits:
        for _, value in edit.changes:
            for reference in parameter_references(value):
                if id(reference) not in allowed:
                    raise invalid_edit(
                        f"Foreign parameter reference: {reference.name}."
                    )


def _drawings(roots: tuple[object, ...]) -> tuple[DrawingIR, ...]:
    return tuple(
        drawing
        for root in roots
        if isinstance(root, (Component, Occurrence))
        for drawing in root._drawings
    )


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
    elif isinstance(error, ImportError) and error.name == "cbpf":
        match = re.match(r"cannot import name '([^']+)' from 'cbpf'", str(error))
        if match and line is not None:
            symbol = match.group(1)
            code = "API_SYMBOL_UNAVAILABLE"
            message = f"{symbol} is not available in the current Forge API."
            details["symbol"] = symbol
    diagnostic = ForgeError(code, message, "model_load", details=details)
    diagnostic.locate(filename, line, column)
    return diagnostic
