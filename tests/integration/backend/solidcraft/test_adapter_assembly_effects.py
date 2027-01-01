"""Measure effects on previously placed components around two operations."""

import pytest


@pytest.mark.verifies(
    "VER-SOLPAT-GROUP-RECTANGULAR", id="TEST-ASSEMBLY-CUT-ROW-EFFECTS"
)
def test_cut_row_component_effects(native_case, native_session, native_query):
    """Given: A completed nested assembly with linked placed solids.
    When: Cut and repeat a rectangular groove in a different component.
    Then: Preserve the previous solids, placements and editable groove geometry.
    """
    _exercise_effects("pattern", native_case, native_session, native_query)


@pytest.mark.verifies(
    "VER-SC-SHEET-COMPONENT-EDIT", id="TEST-ASSEMBLY-SHEET-BASE-EFFECTS"
)
def test_sheet_base_component_effects(native_case, native_session, native_query):
    """Given: A completed nested assembly with linked placed solids.
    When: Create a sheet base in a different component.
    Then: Preserve the previous solids, placements and editable sheet geometry.
    """
    _exercise_effects("sheet", native_case, native_session, native_query)


def _exercise_effects(kind, native_case, native_session, query):
    output, command = native_case(f"assembly_effects_{kind}")
    design = output / "model.sc"
    with native_session(output, command, role="build") as backend:
        for name, value in (
            ("witness_offset_mm", 100),
            ("pitch_mm", 20),
            ("sheet_depth_mm", 20),
        ):
            query(
                backend,
                "parameters.add",
                {"name": name, "expression": value, "unit": "mm"},
            )
        parent = query(
            backend,
            "component.create",
            {"name": "Earlier group", "parent": 0, "grounded": False},
        )["component"]
        witnesses = []
        for index, name in enumerate(("Hardware A", "Hardware B")):
            part = query(
                backend,
                "component.create",
                {"name": name, "parent": parent, "grounded": False},
            )
            solid = f"Witness{index}"
            query(
                backend,
                "solid.box",
                {
                    "length": 6,
                    "width": 4,
                    "height": 3,
                    "corner": [0, 0, 0],
                    "body_name": solid,
                },
            )
            copy = query(
                backend,
                "occurrence.copy",
                {"occurrence": part["occurrence"], "parent": parent},
            )
            for identity, y in (
                (part["occurrence"], 20 * index),
                (copy["occurrence"], 20 * index + 10),
            ):
                query(
                    backend,
                    "occurrence.move",
                    {
                        "occurrence": identity,
                        "translate": ["witness_offset_mm", y, 0],
                        "capture": True,
                    },
                )
            witnesses.append(part["component"])
            query(backend, "component.activate", {"component": parent})
        query(backend, "component.activate", {"component": 0})
        owner = query(
            backend,
            "component.create",
            {"name": "Target part", "parent": 0, "grounded": False},
        )["component"]
        if kind == "pattern":
            query(
                backend,
                "solid.box",
                {
                    "length": 60,
                    "width": 40,
                    "height": 5,
                    "corner": [-30, -20, 0],
                    "body_name": "Plate",
                },
            )
            sketch = query(
                backend,
                "sketch.create",
                {"name": "Groove", "plane": "XY", "offset": -1},
            )["sketch"]
            query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [-14, -13], "p1": [-10, -7]},
            )
            query(backend, "sketch.finish", {})
            (tool,) = query(
                backend,
                "solid.extrude",
                {"sketch": sketch, "distance": 7, "operation": "new"},
            )["created_bodies"]
            cut = query(
                backend,
                "solid.combine",
                {
                    "target": "Plate",
                    "tools": [tool],
                    "operation": "cut",
                    "keep_tools": False,
                },
            )
            before = _witness_inventory(backend, query, witnesses)
            response = query(
                backend,
                "solid.pattern.rectangular",
                {
                    "features": [cut["name"]],
                    "dir1": [0, 1, 0],
                    "count1": 2,
                    "spacing1": "pitch_mm",
                    "alignment": "right",
                },
            )
            assert response["created_bodies"] == []
            assert response["removed_bodies"] == []
            target = "Plate"
        else:
            query(
                backend,
                "sheet.manage_rules",
                {
                    "name": "Rail rule",
                    "thickness": 2,
                    "bend_radius": 2,
                    "k_factor": 0.5,
                    "active": True,
                },
            )
            sketch = query(
                backend, "sketch.create", {"name": "Rail blank", "plane": "XY"}
            )["sketch"]
            query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [-20, 0], "p1": [20, "sheet_depth_mm"]},
            )
            query(backend, "sketch.finish", {})
            before = _witness_inventory(backend, query, witnesses)
            response = query(
                backend,
                "sheet.flange",
                {"type": "base", "sketch": sketch, "rule": "Rail rule"},
            )
            (target,) = response["created_bodies"]
            assert response["removed_bodies"] == []
        print(f"ASSEMBLY EFFECT {kind}: {response}", flush=True)
        assert _witness_inventory(backend, query, witnesses) == before
        _verify(backend, query, owner, target, kind, 100, 20, 20)
        backend.save(design)
    with native_session(output, command, "reopen-session.json", role="verify") as backend:
        query(backend, "doc.open", {"path": str(design)})
        _verify(backend, query, owner, target, kind, 100, 20, 20)
        for name, value in (
            ("witness_offset_mm", 110),
            ("pitch_mm", 15),
            ("sheet_depth_mm", 24),
        ):
            result = query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
        _verify(backend, query, owner, target, kind, 110, 15, 24)
        backend.save(design)
        query(backend, "doc.open", {"path": str(design)})
        _verify(backend, query, owner, target, kind, 110, 15, 24)


def _witness_inventory(backend, query, witnesses):
    nodes = query(backend, "component.list", {})["components"]
    return {
        node["id"]: (node["parent"], node["bodies"], node["occurrences"])
        for node in nodes
        if node["id"] in witnesses
    }


def _verify(backend, query, owner, target, kind, offset, pitch, depth):
    measured = sorted(backend.measure(), key=lambda body: body.minimum)
    assert len(measured) == 5
    stock, *hardware = measured
    assert stock.closed
    if kind == "pattern":
        assert stock.minimum == pytest.approx((-30, -20, 0), abs=1e-5)
        assert stock.maximum == pytest.approx((30, 20, 5), abs=1e-5)
        assert stock.volume_mm3 == pytest.approx(11760, abs=1e-4)
        hits = query(
            backend,
            "view.pick",
            {
                "bodies": [target],
                "clouds": False,
                "rays": [
                    {"origin": [-12, y, 20], "dir": [0, 0, -1]}
                    for y in (-10, -10 + pitch, 0)
                ],
            },
        )["hits"]
        assert hits[0] is None and hits[1] is None
        assert hits[2]["point"] == pytest.approx((-12, 0, 5), abs=1e-5)
    else:
        assert stock.minimum == pytest.approx((-20, 0, 0), abs=1e-5)
        assert stock.maximum == pytest.approx((20, depth, 2), abs=1e-5)
        assert stock.volume_mm3 == pytest.approx(80 * depth, abs=1e-4)
    for body, y in zip(hardware, (0, 10, 20, 30), strict=True):
        assert body.closed and body.volume_mm3 == pytest.approx(72)
        assert body.minimum == pytest.approx((offset, y, 0), abs=1e-5)
        assert body.maximum == pytest.approx((offset + 6, y + 4, 3), abs=1e-5)
    nodes = {node["id"]: node for node in query(backend, "component.list", {})["components"]}
    assert nodes[owner]["bodies"] == [target]
