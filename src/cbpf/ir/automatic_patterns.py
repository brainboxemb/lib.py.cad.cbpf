"""Resolve an opted-in linear row to the existing exclusive cut switch."""

from dataclasses import fields, is_dataclass

from cbpf.ir.component import ComponentIR
from cbpf.ir.configuration import (
    ConfigurationIR,
    SuppressionSwitchIR,
    invalid_configuration,
)
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.operations.history import receiver_history
from cbpf.ir.parameter_edits import parameter_references
from cbpf.ir.scalar import LiteralIR, ScalarIR
from cbpf.ir.shape import BooleanIR, ShapeIR
from cbpf.ir.sheet_metal import is_optional_sheet_cut, valid_sheet_history
from cbpf.ir.sketch import SketchIR
from cbpf.ir.sketch_pattern import RectangularPatternIR


def automatic_pattern_configuration(
    objects: tuple[object, ...], config: ConfigurationIR | None
) -> ConfigurationIR | None:
    """Bind all opt-ins at the final owner; never split authored geometry."""
    targets: dict[int, list[ShapeIR]] = {}

    def collect(roots: tuple[object, ...]) -> None:
        for root in roots:
            if isinstance(root, ComponentIR):
                collect(root.objects)
            elif isinstance(root, ShapeIR):
                for target in receiver_history(root):
                    geometry = target.geometry
                    if (
                        isinstance(geometry, BooleanIR)
                        and geometry.operation == "cut"
                        and isinstance(geometry.right.geometry, ExtrudeIR)
                        and isinstance(geometry.right.geometry.source, SketchIR)
                        and any(
                            isinstance(p, RectangularPatternIR) and p.auto_suppress
                            for p in geometry.right.geometry.source.patterns
                        )
                        and (
                            target is root
                            or (
                                is_optional_sheet_cut(target)
                                and valid_sheet_history(root)
                            )
                        )
                    ):
                        targets.setdefault(id(geometry.right.geometry), []).append(
                            target
                        )

    collect(objects)
    switches: list[SuppressionSwitchIR] = []
    seen: set[int] = set()
    bound: set[int] = set()

    def visit(value: object, parent: object = None) -> None:
        if isinstance(value, SketchIR):
            opted = [
                p
                for p in value.patterns
                if isinstance(p, RectangularPatternIR) and p.auto_suppress
            ]
            if opted:
                candidates = targets.get(id(parent), [])
                if (
                    not isinstance(parent, ExtrudeIR)
                    or len(candidates) != 1
                    or parent.profiles is not None
                    or len(value.entities) != 1
                    or len(value.patterns) != 1
                    or opted[0].source.index != 0
                ):
                    raise invalid_configuration(
                        "Automatic pattern suppression requires an exclusive "
                        "final or pre-fold cut of one linear row."
                    )
                target = candidates[0]
                if id(parent) in bound:
                    return
                bound.add(id(parent))
                count = opted[0].count
                if isinstance(count, ScalarIR):
                    drivers = [
                        item
                        for item in parameter_references(count)
                        if isinstance(item.expression, LiteralIR)
                    ]
                    if drivers:
                        switches.append(
                            SuppressionSwitchIR(target, drivers[0], 0, count)
                        )
        if id(value) in seen or isinstance(value, ScalarIR):
            return
        seen.add(id(value))
        if isinstance(value, tuple):
            for item in value:
                visit(item, parent)
        elif is_dataclass(value) and not isinstance(value, type):
            for item in fields(value):
                visit(getattr(value, item.name), value)

    visit(objects)
    if not switches:
        if config is not None and any(
            switch.count_expression is not None for switch in config.switches
        ):
            raise invalid_configuration("Expected an opted-in pattern for its switch.")
        return config
    if config is not None:
        if not config.switches:
            raise invalid_configuration(
                "Cannot combine automatic pattern suppression and manual configuration."
            )
        # Local backend planning can construct a ModelIR from an already
        # resolved definition. An exact automatically derived switch is idempotent.
        for switch in config.switches:
            match = next(
                (item for item in switches if item.feature is switch.feature), None
            )
            if match is None:
                if switch.count_expression is not None:
                    raise invalid_configuration(
                        "Expected an opted-in pattern for its switch."
                    )
                switches.append(switch)
            elif (
                match.parameter is not switch.parameter
                or match.count_expression is not switch.count_expression
            ):
                raise invalid_configuration("Conflicting automatic cut switches.")
    return ConfigurationIR.automatic(tuple(switches))
