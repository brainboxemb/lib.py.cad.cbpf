"""Neutral document configuration, independent of geometry execution."""

import math
from dataclasses import dataclass

from forge.ir.component import ComponentIR, PlacementIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.ir.shape import BooleanIR, HoleIR, ShapeIR
from forge.shared.diagnostics import ForgeError

Cell = int | float | str | bool
Column = ParameterIR | ShapeIR


@dataclass(frozen=True)
class DriveIR:
    """One independent checkbox overrides one configured parameter."""

    name: str
    parameter: ParameterIR
    value: Cell


@dataclass(frozen=True)
class ConfigurationIR:
    """Ordered final-document rows and independent drives."""

    active: str
    columns: tuple[Column, ...]
    rows: tuple[tuple[str, tuple[Cell, ...]], ...]
    drives: tuple[DriveIR, ...] = ()

    def __post_init__(self) -> None:
        """Validate table structure before any backend interaction."""
        if not self.columns or not self.rows:
            raise invalid_configuration("Expected configuration columns and rows.")
        keys = tuple(
            ("parameter", column.name)
            if isinstance(column, ParameterIR)
            else ("feature", id(column))
            for column in self.columns
        )
        for column in self.columns:
            column_key(column)
        if len(set(keys)) != len(keys):
            raise invalid_configuration("Duplicate configuration column.")
        names = [name for name, _ in self.rows]
        if (
            not all(valid_name(name) for name in names)
            or len(set(names)) != len(names)
            or self.active not in names
        ):
            raise invalid_configuration(
                "Expected unique rows and a declared active row."
            )
        for _, cells in self.rows:
            if len(cells) != len(self.columns):
                raise invalid_configuration("Wrong configuration cell count.")
            for column, cell in zip(self.columns, cells, strict=True):
                if isinstance(column, ParameterIR):
                    validate_value(cell)
                elif type(cell) is not bool:
                    raise invalid_configuration("Suppression cells must be bool.")
        driven: set[str] = set()
        drive_names: set[str] = set()
        for drive in self.drives:
            if (
                not valid_name(drive.name)
                or drive.name in drive_names
                or not isinstance(drive.parameter, ParameterIR)
                or drive.parameter.name in driven
                or not any(column is drive.parameter for column in self.columns)
            ):
                raise invalid_configuration(
                    "Expected a unique drive on a parameter column."
                )
            validate_value(drive.value)
            driven.add(drive.parameter.name)
            drive_names.add(drive.name)

    def validate(
        self, objects: tuple[object, ...], sources: dict[str, ParameterIR]
    ) -> None:
        """Require a final design and exact reachable authored column identities."""
        roots = tuple(obj for obj in objects if not isinstance(obj, PlacementIR))
        if len(roots) != 1 or not isinstance(roots[0], (ShapeIR, ComponentIR)):
            raise invalid_configuration("Configure one final body or component.")
        features = feature_paths(objects)
        for column in self.columns:
            if isinstance(column, ParameterIR):
                if sources.get(column.name) is not column or not isinstance(
                    column.expression, LiteralIR
                ):
                    raise invalid_configuration("Expected an editable model parameter.")
            elif id(column) not in features:
                raise invalid_configuration("Expected one exact named history feature.")

    def to_dict(self, objects: tuple[object, ...] = ()) -> dict[str, object]:
        """Serialize authored owner paths and cells, never native identities."""
        features = feature_paths(objects)
        return {
            "active": self.active,
            "columns": [
                features.get(id(column), column_key(column)) for column in self.columns
            ],
            "rows": {name: list(cells) for name, cells in self.rows},
            "drives": [
                {
                    "name": drive.name,
                    "parameter": drive.parameter.name,
                    "value": drive.value,
                }
                for drive in self.drives
            ],
        }


def local_features(objects: tuple[object, ...]) -> tuple[ShapeIR, ...]:
    """Collect named material history operations of the current definition."""
    result = []
    for obj in objects:
        if not isinstance(obj, ShapeIR):
            continue
        current = obj
        while True:
            if current.feature_name is not None:
                result.append(current)
            geometry = current.geometry
            source = (
                geometry.left
                if isinstance(geometry, BooleanIR)
                else getattr(geometry, "source", None)
            )
            if not isinstance(source, ShapeIR):
                break
            current = source
    return tuple(result)


def feature_paths(
    objects: tuple[object, ...], owner: tuple[int, ...] = ()
) -> dict[int, str]:
    """Bind exact unique history identities to stable authored definition paths."""
    result = {}
    local = local_features(objects)
    for shape in local:
        name = shape.feature_name
        if sum(item.feature_name == name for item in local) == 1:
            prefix = "/".join(str(index) for index in owner)
            result[id(shape)] = f"feature:{prefix + ':' if prefix else ''}{name}"
    for index, obj in enumerate(objects):
        if isinstance(obj, ComponentIR):
            result.update(feature_paths(obj.objects, (*owner, index)))
    return result


def column_key(column: Column) -> str:
    """Return a stable semantic column key."""
    if isinstance(column, ParameterIR):
        return f"parameter:{column.name}"
    if (
        isinstance(column, ShapeIR)
        and column.feature_name is not None
        and (
            isinstance(column.geometry, HoleIR)
            or (
                isinstance(column.geometry, BooleanIR)
                and column.geometry.operation == "cut"
            )
        )
    ):
        return f"feature:{column.feature_name}"
    raise invalid_configuration("Expected a parameter or named history feature.")


def valid_name(value: object) -> bool:
    """Require a nonempty exact name."""
    return isinstance(value, str) and bool(value) and value == value.strip()


def validate_value(value: Cell) -> None:
    """Accept finite numbers and authored expression text, not booleans."""
    if isinstance(value, str) and value.strip():
        return
    if (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    ):
        return
    raise invalid_configuration(
        "Parameter cells require a finite number or expression."
    )


def invalid_configuration(message: str) -> ForgeError:
    """Return one actionable model-definition error."""
    return ForgeError("INVALID_CONFIGURATION", message, "model_definition")
