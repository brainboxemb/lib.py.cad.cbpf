"""Direct SolidCraft table, suppression and independent parameter-drive proof."""

import json

import pytest

_ROWS = {"Small": (60, True), "Medium": (80, True), "Large": (100, False)}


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
