"""Apply a final configuration using observed native history bindings."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from cbpf.backend import BodyMeasurement
from cbpf.backend.solidcraft.commands.command import Command
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.results import ValidatedTransition, feature_identity
from cbpf.backend.solidcraft.translators.parameters import native_scalar
from cbpf.ir.configuration import Cell, ConfigurationIR
from cbpf.ir.parameter import ParameterIR
from cbpf.shared.diagnostics import ForgeError


@dataclass(frozen=True)
class ConfigurationCommand(Command):
    """One native configuration request, retained in execution evidence."""

    name: str
    params: dict[str, object]

    def to_dict(self) -> dict[str, object]:
        """Return the native request."""
        return {"command": self.name, "params": self.params}


def apply_configuration(
    config: ConfigurationIR,
    parameters: tuple[ParameterIR, ...],
    names: dict[int, tuple[int, str]],
    send: Callable[[ConfigurationCommand], dict[str, Any]],
) -> None:
    """Create one table, apply rules and activate the requested native row."""
    _verify_fixed_switches(config, names, send)
    if not config.columns:
        # Fixed drivers retain native history without a configuration table.
        return
    units = {parameter.name: parameter.unit or "" for parameter in parameters}
    params = []
    features = []
    keys = []
    targets: dict[str, dict[str, object]] = {}
    for column in config.columns:
        if isinstance(column, ParameterIR):
            params.append(column.name)
            keys.append(f"param:{column.name}")
            targets[keys[-1]] = {"param": column.name}
        else:
            binding = names.get(id(column))
            if binding is None:
                raise _invalid("Missing native feature binding.")
            identity, name = binding
            if name in features or sum(item[1] == name for item in names.values()) != 1:
                raise _invalid("Repeated native feature name.")
            observed = send(ConfigurationCommand("timeline.inspect", {"feature": name}))
            if observed.get("id") != identity:
                raise _invalid(
                    "Native feature name did not resolve to the authored identity."
                )
            features.append(name)
            keys.append(f"suppress:{name}")
            targets[keys[-1]] = {"suppress": identity}
    options: dict[str, object] = {}
    if params:
        options["params"] = params
    if features:
        options["features"] = features
    send(ConfigurationCommand("config.configure", options))
    table = send(ConfigurationCommand("config.table", {}))
    if set(table.get("columns", [])) != set(keys):
        raise _invalid("Native table columns differ from the authored configuration.")
    first = config.rows[0][0]
    if first != "Default":
        send(ConfigurationCommand("config.row", {"name": "Default", "rename": first}))
    expected_rows = {}
    for row, cells in config.rows:
        values = {
            key: _expression(cell, units[column.name])
            if isinstance(column, ParameterIR)
            else ("true" if cell else "false")
            for column, key, cell in zip(config.columns, keys, cells, strict=True)
        }
        expected_rows[row] = values
        send(ConfigurationCommand("config.row", {"name": row, "values": values}))
    expected_rules = []
    for index, drive in enumerate(config.drives):
        rule = {
            "id": f"drive_{index}",
            "name": drive.name,
            "enabled": False,
            "condition": {"type": "always"},
            "effect": {
                "type": "drive_parameter",
                "parameter": drive.parameter.name,
                "expression": _expression(drive.value, units[drive.parameter.name]),
            },
        }
        expected_rules.append(rule)
        send(ConfigurationCommand("config.rule", {"rule": rule}))
    switch_rules = []
    for index, switch in enumerate(config.switches):
        if not isinstance(switch.parameter, ParameterIR):
            continue
        identity, _ = names[id(switch.feature)]
        threshold = _expression(switch.below, units[switch.parameter.name])
        if switch.count_expression is not None:
            count = native_scalar(switch.count_expression, "")
            driver = switch.parameter.name
            one = _expression(1, units[driver])
            # Rules compare a named parameter to an expression. Reuse an
            # authored dependency as the operand, not a new user parameter.
            threshold = f"if({count}, {driver}, {driver} + max(abs({driver}), {one}))"
        for operator, suppressed in (("lt", True), ("ge", False)):
            identifier = f"switch_{index}_{operator}"
            switch_rules.append(
                {
                    "id": identifier,
                    "name": identifier,
                    "enabled": True,
                    "condition": {
                        "type": "parameter",
                        "parameter": switch.parameter.name,
                        "operator": operator,
                        "expression": threshold,
                    },
                    "effect": {
                        "type": "drive_suppression",
                        "feature": identity,
                        "value": suppressed,
                    },
                }
            )
    if switch_rules:
        send(ConfigurationCommand("config.rule", {"rules": switch_rules}))
        expected_rules.extend(switch_rules)
    active = send(ConfigurationCommand("config.activate", {"row": config.active}))
    if (
        active.get("errors") != []
        or active.get("active") != config.active
        or active.get("matches") is not True
    ):
        raise _invalid(f"Configuration activation failed: {active.get('errors')}.")
    table = send(ConfigurationCommand("config.table", {}))
    if (
        table.get("active") != config.active
        or table.get("matches") is not True
        or [row["name"] for row in table.get("rows", [])]
        != [row for row, _ in config.rows]
        or [rule["name"] for rule in table.get("rules", [])]
        != [rule["name"] for rule in expected_rules]
        or {row["name"]: row["values"] for row in table.get("rows", [])}
        != expected_rows
        or [
            {key: value for key, value in rule.items() if key != "length_unit"}
            for rule in table.get("rules", [])
        ]
        != expected_rules
        or {target["key"]: target["target"] for target in table.get("targets", [])}
        != targets
    ):
        raise _invalid(
            f"Native configuration state differs from authored intent: "
            f"{table!r}; expected rows {expected_rows!r}, rules {expected_rules!r}."
        )
    _verify_fixed_switches(config, names, send)


def record_suppressed_extrusion(
    command: ExtrudeCommand,
    name: str,
    send: Callable[[ConfigurationCommand], dict[str, Any]],
    measure: Callable[[], tuple[BodyMeasurement, ...]],
) -> tuple[dict[str, Any], ValidatedTransition]:
    """Record an initially absent flat cut without first cutting short stock."""
    if (
        command.operation != "cut"
        or command.target is None
        or command.sketch is None
        or command.direction != "negative"
        or command.distance is None
        or command.distance2 is not None
        or command.through_all
        or command.through_all2
        or command.to_next
        or command.to_plane is not None
        or command.to_plane2 is not None
        or command.from_plane is not None
        or command.start_offset != 0
        or command.taper != 0
        or command.points
        or command.profiles
        or command.body_name is not None
    ):
        raise _invalid("Unsupported initially suppressed sheet extrusion.")
    distance = (
        command.distance
        if isinstance(command.distance, str)
        else f"{command.distance} mm"
    )
    before = measure()
    response = send(
        ConfigurationCommand(
            "timeline.add",
            {
                "feature": {
                    "type": "extrude",
                    "name": name,
                    "suppressed": True,
                    "sketch": command.sketch,
                    "profiles": {"type": "all"},
                    "extent": {"distance": distance, "direction": "negative"},
                    "operation": "cut",
                    "targets": [command.target],
                }
            },
        )
    )
    identity = feature_identity(response, "Missing initially suppressed cut identity.")
    observed = send(ConfigurationCommand("timeline.inspect", {"feature": identity}))
    if (
        response.get("error") is not None
        or observed.get("id") != identity
        or observed.get("name") != response.get("name")
        or observed.get("error") is not None
        or observed.get("suppressed") is not True
        or command.target not in {body.name for body in before}
        or measure() != before
    ):
        raise _invalid("Initially suppressed cut changed its receiver or failed.")
    # Native timeline.add has its own reply contract, not the normal solid
    # mutation arrays. The unchanged measured receiver is the observed result.
    return response, ValidatedTransition(
        (command.target,), (command.target,), None, None
    )


def _verify_fixed_switches(
    config: ConfigurationIR,
    names: dict[int, tuple[int, str]],
    send: Callable[[ConfigurationCommand], dict[str, Any]],
) -> None:
    for switch in config.switches:
        if isinstance(switch.parameter, ParameterIR):
            continue
        binding = names.get(id(switch.feature))
        if binding is None:
            raise _invalid("Missing native fixed cut binding.")
        identity, name = binding
        observed = send(ConfigurationCommand("timeline.inspect", {"feature": identity}))
        if (
            observed.get("id") != identity
            or observed.get("name") != name
            or observed.get("error") is not None
            or observed.get("suppressed") is not switch.initially_suppressed
        ):
            raise _invalid("Native fixed cut state differs from authored intent.")


def _expression(value: Cell, unit: str) -> str:
    if isinstance(value, str):
        return value
    return f"{value} {unit}".rstrip()


def _invalid(message: str) -> ForgeError:
    return ForgeError("BACKEND_CONFIGURATION_FAILED", message, "backend_execution")
