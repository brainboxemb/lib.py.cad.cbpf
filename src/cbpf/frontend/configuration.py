"""Normalize final-model configuration authoring to typed neutral intent."""

from cbpf.frontend.features.feature import Feature
from cbpf.frontend.parameters import Parameter
from cbpf.ir.configuration import (
    Cell,
    Column,
    ConfigurationIR,
    DriveIR,
    SuppressionSwitchIR,
    invalid_configuration,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import ShapeIR
from cbpf.ir.sheet_metal import is_optional_sheet_cut


def configuration(
    active: str,
    columns: tuple[Parameter | Feature, ...],
    rows: dict[str, tuple[Cell, ...]],
    drives: dict[str, tuple[Parameter, Cell]] | None,
) -> ConfigurationIR:
    """Convert exact authored handles; do not resolve native names here."""
    if not isinstance(columns, (tuple, list)):
        raise invalid_configuration("Expected ordered configuration columns.")
    normalized: list[Column] = []
    for column in columns:
        if isinstance(column, Parameter) and isinstance(column.ir, ParameterIR):
            normalized.append(column.ir)
        elif isinstance(column, Feature):
            normalized.append(column._configuration_target())
        else:
            raise invalid_configuration("Expected Parameter or completed Feature.")
    if not isinstance(rows, dict) or not isinstance(drives, (dict, type(None))):
        raise invalid_configuration("Expected mappings for rows and drives.")
    if any(not isinstance(cells, (tuple, list)) for cells in rows.values()):
        raise invalid_configuration("Expected ordered row cells.")
    rules = []
    for name, pair in (drives or {}).items():
        if not isinstance(pair, (tuple, list)) or len(pair) != 2:
            raise invalid_configuration("Expected (Parameter, value) drive pair.")
        parameter, value = pair
        if not isinstance(parameter, Parameter) or not isinstance(
            parameter.ir, ParameterIR
        ):
            raise invalid_configuration("Expected a Parameter drive target.")
        rules.append(DriveIR(name, parameter.ir, value))
    return ConfigurationIR(
        active,
        tuple(normalized),
        tuple((name, tuple(cells)) for name, cells in rows.items()),
        tuple(rules),
    )


def suppression_configuration(
    target: ShapeIR, parameter: Parameter, below: float
) -> ConfigurationIR:
    """Use a native nominal row as bookkeeping for one automatic cut switch."""
    if not isinstance(target, ShapeIR) or not isinstance(parameter, Parameter):
        raise invalid_configuration("Expected an applied cut and editable Parameter.")
    declaration = parameter.ir
    if not isinstance(declaration, ParameterIR) or not isinstance(
        declaration.expression, LiteralIR
    ):
        raise invalid_configuration("Expected an editable input for suppression.")
    suppressed = (
        is_optional_sheet_cut(target)
        and type(below) in (int, float)
        and declaration.expression.value < below
    )
    return ConfigurationIR(
        "Default",
        (declaration, target),
        (("Default", (declaration.expression.value, suppressed)),),
        switches=(SuppressionSwitchIR(target, declaration, below),),
    )
