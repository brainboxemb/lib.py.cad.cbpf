"""Direct SolidCraft table, suppression and independent parameter-drive proof."""

import json
import math

import pytest

_ROWS = {"Small": (60, True), "Medium": (80, True), "Large": (100, False)}


@pytest.mark.verifies("VER-CONFIG-SC-NATIVE-TABLE", id="TEST-CONFIG-SC-NATIVE-TABLE")
def test_native_configuration_combines_all_three_states(
    native_case, native_session, native_query
):
    """Given: A parametric plate, a named cut and an independent 0/1 input.
    When: Switch rows, toggle a drive, suppress/restore and save/reopen.
    Then: The same native history realizes the exact row and driven geometry.
    """
    output, command = native_case("native_configuration_combined")
    with native_session(output, command) as backend:
        query = native_query
        for name, value, unit in (("size_mm", 80, "mm"), ("installed", 0, "")):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": unit},
            )
        query(
            backend,
            "solid.box",
            {
                "length": "size_mm",
                "width": 20,
                "height": "4 mm + installed * 2 mm",
                "corner": ["-size_mm / 2", -10, 0],
                "body_name": "Plate",
            },
        )
        cut = query(
            backend,
            "solid.box",
            {
                "length": 4,
                "width": 4,
                "height": 10,
                "corner": [-2, -2, -1],
                "operation": "cut",
                "targets": ["Plate"],
                "name": "PanelPin",
            },
        )["feature"]
        name = query(backend, "timeline.inspect", {"feature": cut})["name"]
        assert name == "PanelPin"
        _measure(backend, 80, 0, False)
        for suppressed in (True, False, True):
            query(
                backend, "timeline.suppress", {"feature": cut, "suppressed": suppressed}
            )
            _measure(backend, 80, 0, suppressed)
        query(
            backend,
            "config.configure",
            {"params": ["size_mm", "installed"], "features": [name]},
        )
        table = query(backend, "config.table", {})
        key = f"suppress:{name}"
        assert set(table["columns"]) == {"param:size_mm", "param:installed", key}
        query(backend, "config.row", {"name": "Default", "rename": "Small"})
        for row, (size, suppressed) in _ROWS.items():
            query(
                backend,
                "config.row",
                {
                    "name": row,
                    "values": {
                        "param:size_mm": f"{size} mm",
                        "param:installed": "0",
                        key: "true" if suppressed else "false",
                    },
                },
            )
        _drive(backend, query, False)
        _activate(backend, query, "Medium", 0)
        _activate(backend, query, "Small", 0)
        _activate(backend, query, "Large", 0)
        _activate(backend, query, "Medium", 0)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        table = query(backend, "config.table", {})
        assert table["active"] == "Medium"
        assert not table["rules"][0]["enabled"]
        assert [row["name"] for row in table["rows"]] == list(_ROWS)
        _measure(backend, 80, 0, True)
        _drive(backend, query, True)
        _activate(backend, query, "Medium", 1)
        _activate(backend, query, "Small", 1)
        _activate(backend, query, "Large", 1)
        backend.save(output / "installed.sc")
    with native_session(output, command, "installed-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "installed.sc")})
        table = query(backend, "config.table", {})
        assert table["active"] == "Large"
        assert table["rules"][0]["enabled"]
        _measure(backend, 100, 1, False)
        _drive(backend, query, False)
        _activate(backend, query, "Large", 0)
        _activate(backend, query, "Medium", 0)
        table = query(backend, "config.table", {})
        assert table["matches"]
        assert query(backend, "timeline.inspect", {"feature": cut})["name"] == name
        (output / "restored-table.json").write_text(json.dumps(table, indent=2))
        backend.save(output / "restored.sc")


def _drive(backend, query, enabled):
    query(
        backend,
        "config.rule",
        {
            "rule": {
                "id": "installed_drive",
                "name": "Installed",
                "enabled": enabled,
                "condition": {"type": "always"},
                "effect": {
                    "type": "drive_parameter",
                    "parameter": "installed",
                    "expression": "1",
                },
            }
        },
    )


def _activate(backend, query, row, installed):
    result = query(backend, "config.activate", {"row": row})
    assert result["errors"] == [], result
    assert result["active"] == row
    assert result["matches"]
    size, suppressed = _ROWS[row]
    _measure(backend, size, installed, suppressed)


def _measure(backend, size, installed, suppressed):
    (body,) = backend.measure()
    height = 4 + 2 * installed
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-size / 2, -10, 0))
    assert body.maximum == pytest.approx((size / 2, 10, height))
    area = size * 20 - (0 if suppressed else 16)
    assert body.volume_mm3 == pytest.approx(area * height, abs=1e-5, rel=0)


@pytest.mark.verifies("VER-CONFIG-SC-NATIVE-CLAMP", id="TEST-CONFIG-SC-NATIVE-CLAMP")
def test_native_installed_drive_on_actual_clamp_ring(
    native_case, native_session, native_query
):
    """Given: The production four-arc clamp with native trigonometric expressions.
    When: Toggle the independent drive and reactivate the saved normal row.
    Then: The actual bore and opening change while one native body persists.
    """
    output, command = native_case("native_installed_clamp")
    with native_session(output, command) as backend:
        query = native_query
        for name, expression, unit in (
            ("installed", "0", ""),
            ("bore", "9.6 mm + installed * 0.4 mm", "mm"),
            ("opening", "90 deg + installed * 9 deg", "deg"),
            ("half_open", "opening / 2", "deg"),
            ("inner_r", "bore / 2", "mm"),
            ("outer_r", "inner_r + 2 mm", "mm"),
            ("mid_r", "(inner_r + outer_r) / 2", "mm"),
            ("outer_x", "outer_r * cos(half_open)", "mm"),
            ("outer_y", "outer_r * sin(half_open)", "mm"),
            ("inner_x", "inner_r * cos(half_open)", "mm"),
            ("inner_y", "inner_r * sin(half_open)", "mm"),
            ("lip_x", "mid_r * cos(half_open)", "mm"),
            ("lip_y", "mid_r * sin(half_open)", "mm"),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": expression, "unit": unit},
            )
        sketch = query(
            backend, "sketch.create", {"plane": "XY", "name": "ClampProfile"}
        )["sketch"]
        for center, start, end, clockwise in (
            ([0, 0], ["outer_x", "outer_y"], ["outer_x", "-outer_y"], False),
            (
                ["lip_x", "-lip_y"],
                ["outer_x", "-outer_y"],
                ["inner_x", "-inner_y"],
                False,
            ),
            ([0, 0], ["inner_x", "-inner_y"], ["inner_x", "inner_y"], True),
            (
                ["lip_x", "lip_y"],
                ["inner_x", "inner_y"],
                ["outer_x", "outer_y"],
                False,
            ),
        ):
            query(
                backend,
                "sketch.arc.center_point",
                {"center": center, "start": start, "end": end, "clockwise": clockwise},
            )
        query(backend, "sketch.finish", {})
        query(
            backend,
            "solid.extrude",
            {
                "sketch": sketch,
                "distance": 12,
                "operation": "new",
                "body_name": "Clamp",
            },
        )
        query(backend, "config.configure", {"params": ["installed"]})
        query(backend, "config.row", {"name": "Default", "rename": "Normal"})
        query(
            backend,
            "config.row",
            {"name": "Normal", "values": {"param:installed": "0"}},
        )
        _drive(backend, query, False)
        result = query(backend, "config.activate", {"row": "Normal"})
        assert result["errors"] == [] and result["matches"]
        _verify_clamp(backend, 0)
        backend.save(output / "model.sc")
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        for enabled in (True, False, True, False):
            _drive(backend, query, enabled)
            before = query(backend, "config.table", {})
            result = query(backend, "config.activate", {"row": "Normal"})
            assert result["errors"] == [] and result["matches"]
            _verify_clamp(backend, int(enabled))
            (output / f"rule-{enabled}.json").write_text(json.dumps(before, indent=2))
        backend.save(output / "restored.sc")


def _verify_clamp(backend, installed):
    (body,) = backend.measure()
    radius = (9.6 + installed * 0.4) / 2
    outer = radius + 2
    opening = math.radians(90 + installed * 9)
    area = (2 * math.pi - opening) * (outer**2 - radius**2) / 2 + math.pi
    assert body.closed and body.name == "Clamp"
    assert body.volume_mm3 == pytest.approx(area * 12, abs=1e-4, rel=0)
    assert body.minimum == pytest.approx((-outer, -outer, 0), abs=1e-5)
    assert body.maximum == pytest.approx(
        ((radius + 1) * math.cos(opening / 2) + 1, outer, 12), abs=1e-5
    )


@pytest.mark.verifies(
    "VER-CONFIG-SC-OPTIONAL-COMPONENTS",
    id="TEST-CONFIG-SC-OPTIONAL-COMPONENTS",
)
def test_native_optional_components(native_case, native_session, native_query):
    """Given: A screen and two independent plate components with named boxes.
    When: Suppress either or both box features using saved configuration rows.
    Then: The active physical geometry and default BOM match each row.
    """
    output, command = native_case("optional_components")
    query = native_query
    rows = {
        "Both": (False, False),
        "Front": (False, True),
        "Rear": (True, False),
        "None": (True, True),
    }
    parts = (
        ("Screen", 10, 0),
        ("FrontPlate", 2, 8),
        ("RearPlate", 2, -8),
    )
    features = {}
    placements = {}
    with native_session(output, command) as backend:
        for name, width, y in parts:
            part = query(backend, "component.create", {"name": name})
            placements[name] = part
            features[name] = query(
                backend,
                "solid.box",
                {
                    "length": 80,
                    "width": width,
                    "height": 50,
                    "corner": [-40, -width / 2, -25],
                    "body_name": f"{name}Body",
                    "name": f"{name}Box",
                },
            )["feature"]
            query(
                backend,
                "material.assign",
                {"bodies": [f"{name}Body"], "material": "Steel"},
            )
            query(backend, "component.activate", {"component": "root"})
            if y:
                query(
                    backend,
                    "occurrence.move",
                    {
                        "occurrence": part["occurrence"],
                        "translate": [0, y, 0],
                        "move_grounded": True,
                    },
                )
        columns = ["FrontPlateBox", "RearPlateBox"]
        query(backend, "config.configure", {"features": columns})
        keys = [f"suppress:{name}" for name in columns]
        assert query(backend, "config.table", {})["columns"] == keys
        query(backend, "config.row", {"name": "Default", "rename": "Both"})
        for row, states in rows.items():
            query(
                backend,
                "config.row",
                {
                    "name": row,
                    "values": {
                        key: str(state).lower()
                        for key, state in zip(keys, states, strict=True)
                    },
                },
            )
        for row in rows:
            _check_optional_row(
                backend, query, row, rows[row], parts, features, placements
            )
        backend.save(output / "model.sc")
    observations = []
    with native_session(output, command, "reopen-session.json") as backend:
        query(backend, "doc.open", {"path": str(output / "model.sc")})
        table = query(backend, "config.table", {})
        assert table["active"] == "None" and table["matches"]
        for row in ("None", "Rear", "Front", "Both"):
            observed = _check_optional_row(
                backend, query, row, rows[row], parts, features, placements
            )
            observations.append(observed)
            query(backend, "file.export_step", {"path": str(output / f"{row}.step")})
        backend.save(output / "restored.sc")
    for row, states in rows.items():
        with native_session(output, command, f"step-{row}.json") as backend:
            query(
                backend,
                "file.insert_step",
                {"path": str(output / f"{row}.step"), "flatten": True},
            )
            _check_optional_geometry(backend, parts, _active_parts(states))
    (output / "optional-rows.json").write_text(json.dumps(observations, indent=2))


def _check_optional_row(backend, query, row, states, parts, features, placements):
    result = query(backend, "config.activate", {"row": row})
    assert result["active"] == row and result["matches"]
    assert result["errors"] == []
    active = _active_parts(states)
    for name, suppressed in zip(("FrontPlate", "RearPlate"), states, strict=True):
        info = query(backend, "timeline.inspect", {"feature": features[name]})
        assert info["id"] == features[name]
        assert info["suppressed"] is suppressed

    total = _check_optional_geometry(backend, parts, active)
    mass = query(backend, "assembly.mass_properties", {"every_placement": True})
    physical = {
        item["occurrence"]: item["bodies"]
        for item in mass["occurrences"]
        if item["bodies"]
    }
    assert set(physical) == {placements[name]["occurrence"] for name in active}
    bom = query(backend, "assembly.bom", {"mass": True})
    assert {item["definition"]: item["count"] for item in bom["rows"]} == {
        name: 1 for name in active
    }
    assert bom["total_mass_g"] == pytest.approx(total * 7.85 / 1000)
    components = query(backend, "component.list", {})["components"]
    for name, part in placements.items():
        node = next(item for item in components if item["id"] == part["component"])
        assert node["bodies"] == ([f"{name}Body"] if name in active else [])
        assert {item["id"] for item in node["occurrences"]} == {part["occurrence"]}
    return {"row": row, "mass": mass, "bom": bom, "components": components}


def _active_parts(states):
    return {"Screen"} | {
        name
        for name, suppressed in zip(("FrontPlate", "RearPlate"), states, strict=True)
        if not suppressed
    }


def _check_optional_geometry(backend, parts, active):
    expected = sorted(
        ((-40, y - width / 2, -25), (40, y + width / 2, 25), 4000 * width)
        for name, width, y in parts
        if name in active
    )
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == len(expected)
    for body, (low, high, volume) in zip(measured, expected, strict=True):
        assert body.closed
        assert body.minimum == pytest.approx(low, abs=0.001, rel=0)
        assert body.maximum == pytest.approx(high, abs=0.001, rel=0)
        assert body.volume_mm3 == pytest.approx(volume, abs=0.001, rel=0)

    return sum(volume for _, _, volume in expected)
