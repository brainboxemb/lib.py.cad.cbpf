"""Backend-only configuration command and observation contract."""

from copy import deepcopy

import pytest

from forge.backend.solidcraft.configuration import apply_configuration
from forge.ir import BoxIR, ShapeIR
from forge.ir.configuration import ConfigurationIR, DriveIR
from forge.ir.parameter import ParameterIR
from forge.ir.scalar import LiteralIR
from forge.ir.shape import BooleanIR
from forge.shared.diagnostics import ForgeError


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
    cut = ShapeIR(
        BooleanIR(ShapeIR(BoxIR(size, 20, 4)), ShapeIR(BoxIR(4, 4, 10)), "cut"),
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
