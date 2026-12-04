"""Normalize final-model configuration authoring to typed neutral intent."""

from forge.frontend.features.feature import Feature
from forge.frontend.parameters import Parameter
from forge.ir.configuration import (
    Cell,
    Column,
    ConfigurationIR,
    DriveIR,
    invalid_configuration,
)
from forge.ir.parameter import ParameterIR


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
