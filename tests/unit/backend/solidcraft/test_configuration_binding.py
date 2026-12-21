"""Backend-only configuration command and observation contract."""

from copy import deepcopy

import pytest

from cbpf.backend import BodyMeasurement
from cbpf.backend.solidcraft.commands.extrude import ExtrudeCommand
from cbpf.backend.solidcraft.configuration import (
    apply_configuration,
    record_suppressed_extrusion,
)
from cbpf.ir import BoxIR, Shape3DIR
from cbpf.ir.configuration import ConfigurationIR, DriveIR, SuppressionSwitchIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from cbpf.ir.sketch import Circle2DIR, Rectangle2DIR, SketchIR
from cbpf.shared.diagnostics import ForgeError
from cbpf.shared.geometry import Plane


@pytest.mark.parametrize(
    ("fault", "message", "count"),
    [
        (None, None, 10),
        ("missing-binding", "Missing native feature binding", 0),
        ("feature-id", "did not resolve to the authored identity", 1),
        ("columns", "Native table columns differ", 3),
        ("activation", "Configuration activation failed", 9),
        ("row-value", "Native configuration state differs", 10),
        ("rule-value", "Native configuration state differs", 10),
        ("target-id", "Native configuration state differs", 10),
    ],
)
@pytest.mark.verifies(
    "VER-CONFIG-SC-OBSERVED-BINDING",
    id="TEST-CONFIG-SC-OBSERVED-BINDING",
)
def test_configuration_observed_native_binding(fault, message, count):
    """Given: Neutral typed rows, a drive and a named cut with observed native ID.
    When: Apply against an exact scripted response or one altered observation.
    Then: The valid command sequence matches and mismatches fail explicitly.
    """
    size = ParameterIR("size_mm", LiteralIR(80), "mm")
    installed = ParameterIR("installed", LiteralIR(0), "")
    cut = Shape3DIR(
        BooleanIR(Shape3DIR(BoxIR(size, 20, 4)), Shape3DIR(BoxIR(4, 4, 10)), "cut"),
        feature_name="pin",
    )
    config = ConfigurationIR(
        "Medium",
        (size, installed, cut),
        (
            ("Small", (60, 0, True)),
            ("Medium", (80, 0, True)),
            ("Large", (100, 0, False)),
        ),
        (DriveIR("Installed", installed, 1),),
    )
    names = {id(cut): (17, "PanelPin")}
    columns = ["param:size_mm", "param:installed", "suppress:PanelPin"]
    rows = [
        {
            "name": name,
            "values": {
                "param:size_mm": width,
                "param:installed": "0",
                "suppress:PanelPin": suppressed,
            },
        }
        for name, width, suppressed in (
            ("Small", "60 mm", "true"),
            ("Medium", "80 mm", "true"),
            ("Large", "100 mm", "false"),
        )
    ]
    rule = {
        "id": "drive_0",
        "name": "Installed",
        "enabled": False,
        "condition": {"type": "always"},
        "effect": {
            "type": "drive_parameter",
            "parameter": "installed",
            "expression": "1",
        },
    }
    observed = {"id": 17}
    initial = {"columns": columns.copy()}
    activation = {"active": "Medium", "errors": [], "matches": True}
    final = {
        "active": "Medium",
        "matches": True,
        "rows": deepcopy(rows),
        "rules": [{**deepcopy(rule), "length_unit": "mm"}],
        "targets": [
            {"key": "param:size_mm", "target": {"param": "size_mm"}},
            {"key": "param:installed", "target": {"param": "installed"}},
            {"key": "suppress:PanelPin", "target": {"suppress": 17}},
        ],
    }
    if fault == "missing-binding":
        names.clear()
    elif fault == "feature-id":
        observed["id"] = 18
    elif fault == "columns":
        initial["columns"].pop()
    elif fault == "activation":
        activation["errors"] = ["recompute failed"]
    elif fault == "row-value":
        final["rows"][1]["values"]["param:size_mm"] = "81 mm"
    elif fault == "rule-value":
        final["rules"][0]["effect"]["expression"] = "2"
    elif fault == "target-id":
        final["targets"][-1]["target"]["suppress"] = 18
    script = [
        ("timeline.inspect", {"feature": "PanelPin"}, observed),
        (
            "config.configure",
            {"params": ["size_mm", "installed"], "features": ["PanelPin"]},
            {},
        ),
        ("config.table", {}, initial),
        ("config.row", {"name": "Default", "rename": "Small"}, {}),
        *(("config.row", row, {}) for row in rows),
        ("config.rule", {"rule": rule}, {}),
        ("config.activate", {"row": "Medium"}, activation),
        ("config.table", {}, final),
    ]
    calls = []

    def send(command):
        name, params, response = script[len(calls)]
        actual = command.to_dict()
        assert actual == {"command": name, "params": params}
        calls.append(actual)
        return response

    if message is None:
        apply_configuration(config, (size, installed), names, send)
    else:
        with pytest.raises(ForgeError, match=message) as caught:
            apply_configuration(config, (size, installed), names, send)
        assert caught.value.code == "BACKEND_CONFIGURATION_FAILED"
        assert caught.value.phase == "backend_execution"
    assert len(calls) == count


@pytest.mark.parametrize("fault", [None, "identity", "suppressed", "geometry"])
def test_initially_suppressed_extrusion_observed_contract(fault):
    """Given: A bound direct sheet extrusion that is absent at initial length.
    When: Record its native feature and observe the receiver before and after.
    Then: Retain the exact receiver only if native identity and geometry agree.
    """
    command = ExtrudeCommand(
        4, "negative", sketch=17, operation="cut", target="Sheet", all_profiles=True
    )
    body = BodyMeasurement("Sheet", True, 8000, (-40, -25, 0), (40, 25, 2))
    changed = BodyMeasurement("Sheet", True, 7990, (-40, -25, 0), (40, 25, 2))
    samples = iter(((body,), (changed,) if fault == "geometry" else (body,)))
    observed = {
        "id": 29 if fault == "identity" else 28,
        "name": "Optional",
        "error": None,
        "suppressed": fault != "suppressed",
    }
    script = iter(
        (
            (
                {
                    "command": "timeline.add",
                    "params": {
                        "feature": {
                            "type": "extrude",
                            "name": "Optional",
                            "suppressed": True,
                            "sketch": 17,
                            "profiles": {"type": "all"},
                            "extent": {"distance": "4 mm", "direction": "negative"},
                            "operation": "cut",
                            "targets": ["Sheet"],
                        }
                    },
                },
                {"feature": 28, "name": "Optional", "error": None},
            ),
            ({"command": "timeline.inspect", "params": {"feature": 28}}, observed),
        )
    )

    def send(command):
        expected, response = next(script)
        assert command.to_dict() == expected
        return response

    if fault is None:
        response, transition = record_suppressed_extrusion(
            command, "Optional", send, lambda: next(samples)
        )
        assert response["feature"] == 28
        assert transition.identities == transition.consumed == ("Sheet",)
    else:
        with pytest.raises(ForgeError, match="Initially suppressed cut"):
            record_suppressed_extrusion(
                command, "Optional", send, lambda: next(samples)
            )


@pytest.mark.parametrize("depth", [50, 100, 120])
@pytest.mark.verifies(
    "VER-CONFIG-SC-FIXED-SHEET-SWITCH",
    id="TEST-CONFIG-SC-FIXED-SHEET-SWITCH",
)
def test_fixed_sheet_switch_does_not_create_native_configuration(depth):
    """Given: A fixed numeric driver for an exact full-depth sheet cut.
    When: Verify the observed native feature binding.
    Then: Send only an identity observation, never a table or rule command.
    """
    blank = Shape3DIR(
        SheetBaseIR(
            SketchIR("Blank", Plane.XY, (Rectangle2DIR(80, depth),)),
            SheetRuleIR("Rule", 2, 2),
        )
    )
    sketch = SketchIR("Optional", Plane.XY, (Circle2DIR(4, (-15, 35)),), offset=2)
    cut = Shape3DIR(BooleanIR(blank, Shape3DIR(ExtrudeIR(sketch, -4)), "cut"))
    config = ConfigurationIR.automatic((SuppressionSwitchIR(cut, depth, 100),))
    calls = []

    def send(command):
        calls.append(command.to_dict())
        return {"id": 17, "name": "Cut", "error": None, "suppressed": depth < 100}

    apply_configuration(config, (), {id(cut): (17, "Cut")}, send)
    assert calls == [{"command": "timeline.inspect", "params": {"feature": 17}}]
    with pytest.raises(ForgeError, match="Missing native fixed cut binding"):
        apply_configuration(config, (), {}, send)

    def wrong_state(command):
        response = send(command)
        return {**response, "suppressed": not response["suppressed"]}

    with pytest.raises(ForgeError, match="Native fixed cut state differs"):
        apply_configuration(config, (), {id(cut): (17, "Cut")}, wrong_state)
