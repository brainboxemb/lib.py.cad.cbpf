"""Neutral document configuration, independent of geometry execution."""

import math
from dataclasses import dataclass

from cbpf.ir.component import ComponentIR, PlacementIR
from cbpf.ir.operations.history import (
    Relation,
    can_suppress,
    lineage_of,
    receiver_history,
)
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.parameter_edits import parameter_references
from cbpf.ir.primitives3d.box import BoxIR
from cbpf.ir.scalar import LiteralIR, ScalarIR
from cbpf.ir.shape import ShapeIR
from cbpf.ir.sheet_metal import is_optional_sheet_cut, valid_sheet_history
from cbpf.shared.diagnostics import ForgeError

Cell = int | float | str | bool
Column = ParameterIR | ShapeIR


@dataclass(frozen=True)
class DriveIR:
    """One independent checkbox overrides one configured parameter."""

    name: str
    parameter: ParameterIR
    value: Cell


@dataclass(frozen=True)
class SuppressionSwitchIR:
    """An applied cut switches off below a threshold or at logical count zero."""

    feature: ShapeIR
    parameter: ParameterIR | float
    below: float
    count_expression: ScalarIR | None = None

    @property
    def nominal_value(self) -> float:
        """Return the authored value in the threshold's declared unit."""
        if isinstance(self.parameter, ParameterIR):
            if not isinstance(self.parameter.expression, LiteralIR):
                raise invalid_configuration(
                    "Expected an editable input for suppression."
                )
            return self.parameter.expression.value
        return self.parameter

    @property
    def initially_suppressed(self) -> bool:
        """Return the exact nominal suppression state."""
        if self.count_expression is not None:
            return self.count_expression.evaluate() == 0
        return self.nominal_value < self.below


@dataclass(frozen=True)
class ConfigurationIR:
    """Ordered final-document rows and independent drives."""

    active: str
    columns: tuple[Column, ...]
    rows: tuple[tuple[str, tuple[Cell, ...]], ...]
    drives: tuple[DriveIR, ...] = ()
    switches: tuple[SuppressionSwitchIR, ...] = ()

    @classmethod
    def automatic(cls, switches: tuple[SuppressionSwitchIR, ...]) -> "ConfigurationIR":
        """Build one nominal table from exact editable declarations and cuts."""
        columns, cells = _nominal_columns(switches)
        return cls("Default", columns, (("Default", cells),), switches=switches)

    def __post_init__(self) -> None:
        """Validate table structure before any backend interaction."""
        if (not self.columns and not self.switches) or not self.rows:
            raise invalid_configuration("Expected configuration columns and rows.")
        keys = tuple(
            ("parameter", column.name)
            if isinstance(column, ParameterIR)
            else ("feature", id(column))
            for column in self.columns
        )
        for column in self.columns:
            column_key(column, automatic=self._automatic(column))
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

        if self.switches:
            if self.drives or len(self.rows) != 1 or self.active != "Default":
                raise invalid_configuration("Expected one nominal suppression row.")
            expected_columns, expected_cells = _nominal_columns(self.switches)
            if (
                len(self.columns) != len(expected_columns)
                or any(
                    column is not expected
                    for column, expected in zip(
                        self.columns, expected_columns, strict=True
                    )
                )
                or self.rows != (("Default", expected_cells),)
            ):
                raise invalid_configuration("Expected an active nominal cut and input.")

    def validate(
        self, objects: tuple[object, ...], sources: dict[str, ParameterIR]
    ) -> None:
        """Require a final design and exact reachable authored column identities."""
        roots = tuple(obj for obj in objects if not isinstance(obj, PlacementIR))
        if len(roots) != 1 or not isinstance(roots[0], (ShapeIR, ComponentIR)):
            raise invalid_configuration("Configure one final body or component.")
        for switch in self.switches:
            if (
                roots[0] is not switch.feature
                and _sheet_switch_path(roots, switch.feature) is None
            ):
                raise invalid_configuration(
                    "The optional cut must be the final ordinary solid operation "
                    "or an exact pre-fold sheet cut."
                )
        features = feature_paths(objects)
        creation_targets = _component_box_targets(objects)
        for column in self.columns:
            if isinstance(column, ParameterIR):
                if sources.get(column.name) is not column or not isinstance(
                    column.expression, LiteralIR
                ):
                    raise invalid_configuration("Expected an editable model parameter.")
            elif id(column) not in features and not self._automatic(column):
                raise invalid_configuration("Expected one exact named history feature.")
            elif (
                isinstance(column.geometry, BoxIR)
                and id(column) not in creation_targets
            ):
                raise invalid_configuration(
                    "A configured Box must be the sole direct body of a component."
                )

    def to_dict(self, objects: tuple[object, ...] = ()) -> dict[str, object]:
        """Serialize authored owner paths and cells, never native identities."""
        features = feature_paths(objects)
        for switch in self.switches:
            features[id(switch.feature)] = (
                _sheet_switch_path(objects, switch.feature) or "feature:@final"
            )
        result: dict[str, object] = {
            "active": self.active,
            "columns": [
                features.get(
                    id(column), column_key(column, automatic=self._automatic(column))
                )
                for column in self.columns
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
        if self.switches:
            result["switches"] = [
                _switch_dict(switch, features[id(switch.feature)])
                for switch in self.switches
            ]
        return result

    def _automatic(self, column: Column) -> bool:
        return any(
            isinstance(switch, SuppressionSwitchIR) and switch.feature is column
            for switch in self.switches
        )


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
            lineage = lineage_of(current)
            if lineage is None or lineage.relation in (Relation.ATTACH, Relation.ALIGN):
                break
            # Configuration locates authored definitions, not a feature seed on
            # the current native body. Preserve existing copy/mirror ancestry.
            current = lineage.receiver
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


def column_key(column: Column, *, automatic: bool = False) -> str:
    """Return a stable semantic column key."""
    if isinstance(column, ParameterIR):
        return f"parameter:{column.name}"
    if automatic and isinstance(column, ShapeIR) and can_suppress(column):
        return "feature:@final"
    if (
        isinstance(column, ShapeIR)
        and column.feature_name is not None
        and not automatic
        and (can_suppress(column) or isinstance(column.geometry, BoxIR))
    ):
        return f"feature:{column.feature_name}"
    raise invalid_configuration("Expected a parameter or named history feature.")


def _component_box_targets(objects: tuple[object, ...]) -> set[int]:
    """Collect direct single-Box component creation targets only."""
    targets: set[int] = set()
    for obj in objects:
        if isinstance(obj, ComponentIR):
            if len(obj.objects) == 1:
                child = obj.objects[0]
                if isinstance(child, ShapeIR) and isinstance(child.geometry, BoxIR):
                    targets.add(id(child))
            targets.update(_component_box_targets(obj.objects))
    return targets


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


def _switch_dict(switch: SuppressionSwitchIR, feature: str) -> dict[str, object]:
    result: dict[str, object] = {"feature": feature}
    if isinstance(switch.parameter, ParameterIR):
        result["parameter"] = switch.parameter.name
    else:
        result["value"] = switch.parameter
    if switch.count_expression is None:
        result["below"] = switch.below
    else:
        result["count"] = switch.count_expression.to_dict()
    return result


def _nominal_columns(
    switches: tuple[SuppressionSwitchIR, ...],
) -> tuple[tuple[Column, ...], tuple[Cell, ...]]:
    if not switches:
        raise invalid_configuration("Expected an automatic suppression switch.")
    columns: list[Column] = []
    cells: list[Cell] = []
    parameters: set[int] = set()
    targets: set[int] = set()
    for switch in switches:
        if (
            not isinstance(switch, SuppressionSwitchIR)
            or not isinstance(switch.feature, ShapeIR)
            or not can_suppress(switch.feature)
            or switch.feature.feature_suppressed
            or type(switch.below) not in (int, float)
            or not math.isfinite(switch.below)
            or id(switch.feature) in targets
        ):
            raise invalid_configuration("Expected a unique active nominal cut.")
        targets.add(id(switch.feature))
        sheet = is_optional_sheet_cut(switch.feature)
        parameter = switch.parameter
        count = switch.count_expression
        if count is not None and (
            not isinstance(count, ScalarIR)
            or not isinstance(parameter, ParameterIR)
            or not any(ref is parameter for ref in parameter_references(count))
            or not 1 <= count.evaluate() <= 500
            or count.evaluate() != int(count.evaluate())
        ):
            raise invalid_configuration("Expected a valid dependent pattern count.")
        if isinstance(parameter, ParameterIR):
            if not isinstance(parameter.expression, LiteralIR):
                raise invalid_configuration(
                    "Expected an editable input for suppression."
                )
            if not sheet and (switch.initially_suppressed or len(switches) != 1):
                raise invalid_configuration("Expected an active nominal cut and input.")
            if id(parameter) not in parameters:
                columns.append(parameter)
                cells.append(parameter.expression.value)
                parameters.add(id(parameter))
            columns.append(switch.feature)
            cells.append(switch.initially_suppressed)
        elif (
            not sheet
            or type(parameter) not in (int, float)
            or not math.isfinite(parameter)
        ):
            raise invalid_configuration("Expected a finite fixed sheet input.")
    return tuple(columns), tuple(cells)


def _sheet_switch_path(
    objects: tuple[object, ...], target: ShapeIR, owner: tuple[int, ...] = ()
) -> str | None:
    """Find an exact optional flat cut in one authored final sheet history."""
    if not is_optional_sheet_cut(target):
        return None
    matches = []
    for index, obj in enumerate(objects):
        path = (*owner, index)
        if isinstance(obj, ComponentIR):
            nested = _sheet_switch_path(obj.objects, target, path)
            if nested is not None:
                matches.append(nested)
        elif isinstance(obj, ShapeIR) and valid_sheet_history(obj):
            for offset, operation in enumerate(receiver_history(obj)):
                if operation is target:
                    prefix = "/".join(str(item) for item in path)
                    matches.append(f"feature:@sheet:{prefix}:{offset}")
    return matches[0] if len(matches) == 1 else None
