"""Normalize final-model configuration authoring to typed neutral intent."""

from cbpf.frontend.features.feature import Feature
from cbpf.frontend.parameters import Expression, Parameter, Scalar
from cbpf.ir.configuration import (
    Cell,
    Column,
    ConfigurationIR,
    DriveIR,
    SuppressionSwitchIR,
    invalid_configuration,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import parameter_references
from cbpf.ir.parameter_units import resolve_parameters
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import ShapeIR
from cbpf.shared.diagnostics import ForgeError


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
    target: ShapeIR, parameter: Scalar, below: float
) -> ConfigurationIR:
    """Bind the exact editable declaration or fixed sheet length."""
    if not isinstance(target, ShapeIR):
        raise invalid_configuration("Expected an applied cut.")
    if isinstance(parameter, Parameter):
        declaration = parameter.ir
        if not isinstance(declaration, ParameterIR) or not isinstance(
            declaration.expression, LiteralIR
        ):
            raise invalid_configuration("Expected an editable input for suppression.")
        driver: ParameterIR | float = declaration
    elif isinstance(parameter, Expression):
        if parameter_references(parameter.ir):
            raise invalid_configuration(
                "Expected an editable input or fixed sheet value."
            )
        try:
            resolve_parameters((), extra_scalars=((parameter.ir, "mm"),))
            driver = parameter.ir.evaluate()
        except ForgeError as error:
            raise invalid_configuration(
                "Expected a finite fixed sheet length."
            ) from error
    elif type(parameter) in (int, float):
        driver = float(parameter)
    else:
        raise invalid_configuration("Expected an editable input or fixed sheet value.")
    return ConfigurationIR.automatic((SuppressionSwitchIR(target, driver, below),))
