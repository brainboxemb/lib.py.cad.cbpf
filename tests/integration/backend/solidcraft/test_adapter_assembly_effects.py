"""Measure effects on previously placed components around two operations."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, Shape3DIR
from cbpf.ir.component import OccurrenceIR, PlacementIR
from cbpf.ir.extrude import ExtrudeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR
from cbpf.ir.sheet_metal import SheetBaseIR, SheetRuleIR
from cbpf.ir.sketch import Rectangle2DIR, SketchIR
from cbpf.shared.geometry import Plane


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


@pytest.mark.verifies(
    "VER-SOLPAT-GROUP-RECTANGULAR", id="TEST-ASSEMBLY-CUT-ROW-REBUILD"
)
@pytest.mark.parametrize("prior", ["rename", "material"])
def test_cut_row_after_completed_definitions(
    prior, native_case, native_session, native_query
):
    """Given: Earlier component bodies with renamed or assigned properties.
    When: Apply a parameter-driven cut row in the next component.
    Then: The earlier material and component histories stay unchanged.
    """
    _exercise_rebuild("pattern", prior, native_case, native_session, native_query)


@pytest.mark.verifies(
    "VER-SC-SHEET-COMPONENT-EDIT", id="TEST-ASSEMBLY-SHEET-BASE-REBUILD"
)
@pytest.mark.parametrize("prior", ["rename", "material"])
def test_sheet_after_completed_definitions(
    prior, native_case, native_session, native_query
):
    """Given: Earlier component bodies with renamed or assigned properties.
    When: Create a sheet base after activating a different component.
    Then: The earlier material and component histories stay unchanged.
    """
    _exercise_rebuild("sheet", prior, native_case, native_session, native_query)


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
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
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
    nodes = {
        node["id"]: node for node in query(backend, "component.list", {})["components"]
    }
    assert nodes[owner]["bodies"] == [target]


def _exercise_rebuild(kind, prior, native_case, native_session, query):
    output, command = native_case(f"assembly_rebuild_{kind}_{prior}")
    with native_session(output, command, role="build") as backend:
        query(
            backend,
            "parameters.add",
            {"name": "pitch_mm", "expression": 20, "unit": "mm"},
        )
        root = query(
            backend,
            "component.create",
            {"name": "Fixture", "parent": 0, "grounded": False},
        )["component"]
        group = query(
            backend,
            "component.create",
            {"name": "Previous", "parent": root, "grounded": False},
        )["component"]
        if prior == "material":
            query(
                backend,
                "material.create",
                {"name": "MDF", "density_g_cm3": 0.7, "color": "#C8A46A"},
            )
        previous = []
        for index in range(2):
            part = query(
                backend,
                "component.create",
                {"name": f"Witness part {index}", "parent": group},
            )
            if prior == "rename":
                (solid,) = query(
                    backend,
                    "solid.cylinder",
                    {
                        "diameter": 8,
                        "height": 5,
                        "axis": "Y",
                        "base": [100 + 20 * index, 0, 0],
                        "body_name": "Cylinder",
                    },
                )["created_bodies"]
                query(
                    backend,
                    "solid.cylinder",
                    {
                        "diameter": 4,
                        "height": 7,
                        "axis": "Y",
                        "base": [100 + 20 * index, -1, 0],
                        "operation": "cut",
                        "targets": [solid],
                    },
                )
                name = f"Witness{index}"
                query(backend, "body.rename", {"body": solid, "name": name})
            else:
                (name,) = query(
                    backend,
                    "solid.box",
                    {
                        "length": 6,
                        "width": 4,
                        "height": 3,
                        "corner": [100 + 20 * index, 0, 0],
                        "body_name": "Box",
                    },
                )["created_bodies"]
                query(backend, "material.assign", {"bodies": [name], "material": "MDF"})
            previous.append((part["component"], name))
            query(backend, "component.activate", {"component": group})
        query(backend, "component.activate", {"component": root})
        group = query(
            backend,
            "component.create",
            {"name": "Current", "parent": root, "grounded": False},
        )["component"]
        owner = query(backend, "component.create", {"name": "Part", "parent": group})[
            "component"
        ]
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
                {
                    "p0": [-14, "-pitch_mm / 2 - 3 mm"],
                    "p1": [-10, "-pitch_mm / 2 + 3 mm"],
                },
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
            arguments = {
                "features": [cut["name"]],
                "dir1": [0, 1, 0],
                "count1": 2,
                "spacing1": "pitch_mm",
                "alignment": "right",
            }
            operation = "solid.pattern.rectangular"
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
                "sketch.rectangle.center",
                {"center": [0, 10], "corner": [20, 20]},
            )
            query(backend, "sketch.finish", {})
            arguments = {"type": "base", "sketch": sketch, "rule": "Rail rule"}
            operation = "sheet.flange"
        before = {body.name: body for body in backend.measure()}
        histories = {
            entry["body"]: entry["features"]
            for entry in query(backend, "model.body_features", {})["bodies"]
        }
        identities = [identity for identity, _ in previous]
        ownership = _witness_inventory(backend, query, identities)
        response = query(backend, operation, arguments)
        after = {body.name: body for body in backend.measure()}
        after_histories = {
            entry["body"]: entry["features"]
            for entry in query(backend, "model.body_features", {})["bodies"]
        }
        print(f"ASSEMBLY REBUILD {kind} {prior}: {response}", flush=True)
        for _, name in previous:
            assert after[name] == before[name]
            assert histories[name] == after_histories[name]
        assert _witness_inventory(backend, query, identities) == ownership
        target = "Plate" if kind == "pattern" else response["created_bodies"][0]
        assert after[target].closed
        assert after[target].volume_mm3 == pytest.approx(
            11760 if kind == "pattern" else 1600
        )
        assert response["feature"] in {item["id"] for item in after_histories[target]}
        nodes = query(backend, "component.list", {})["components"]
        assert next(node["bodies"] for node in nodes if node["id"] == owner) == [target]


@pytest.mark.verifies(
    "VER-SOLPAT-GROUP-RECTANGULAR",
    "VER-SC-SHEET-COMPONENT-EDIT",
    id="TEST-ADAPTER-ASSEMBLY-COMPLETED-EFFECTS",
)
@pytest.mark.parametrize("kind", ["pattern", "sheet"])
def test_adapter_completed_definition_effects(
    kind, native_case, native_session, native_query
):
    """Given: A nested group and a later solid or sheet component.
    When: Execute the neutral model and edit its saved parameters.
    Then: Preserve the earlier definitions and linked occurrence geometry.
    """
    output, command = native_case(f"adapter_completed_effects_{kind}")
    design = output / "model.sc"
    offset = ParameterIR("witness_offset_mm", LiteralIR(100), "mm")
    pitch = ParameterIR("pitch_mm", LiteralIR(20), "mm")
    depth = ParameterIR("sheet_depth_mm", LiteralIR(20), "mm")
    part = ComponentIR(
        "Hardware", (Shape3DIR(BoxIR(6, 4, 3), anchor="bottom", name="Witness"),)
    )
    linked = OccurrenceIR(part, "Linked", inherit_pose=False)
    group = ComponentIR(
        "Previous",
        (
            part,
            linked,
            PlacementIR(part, "at", (offset, 0, 0)),
            PlacementIR(linked, "at", (offset, 10, 0)),
        ),
        assembly=True,
    )
    if kind == "pattern":
        plate = Shape3DIR(BoxIR(60, 40, 5), anchor="bottom", name="Plate")
        groove = SketchIR(
            "Groove", Plane.XY, (Rectangle2DIR(4, 6, (-12, -10)),), offset=-1
        )
        cut = Shape3DIR(BooleanIR(plate, Shape3DIR(ExtrudeIR(groove, 7)), "cut"))
        target = Shape3DIR(
            BodyPatternIR(
                cut,
                "rectangular",
                (1, 2),
                (10, pitch),
                (1, 0, 0),
                (0, 1, 0),
                alignment=("start", "start"),
                reversed=(False, False),
                operation_refs=(0,),
            )
        )
    else:
        target = Shape3DIR(
            SheetBaseIR(
                SketchIR("Blank", Plane.XY, (Rectangle2DIR(40, depth),)),
                SheetRuleIR("Rail rule", 2, 2),
            ),
            name="Sheet",
        )
    current = ComponentIR("Current", (target,))
    assembly = ComponentIR("Fixture", (group, current), assembly=True)

    def verify(backend, x, spacing, length):
        stock, first, second = sorted(backend.measure(), key=lambda b: b.minimum)
        assert all(body.closed for body in (stock, first, second))
        for body, y in ((first, 0), (second, 10)):
            assert body.minimum == pytest.approx((x - 3, y - 2, 0), abs=1e-5)
            assert body.maximum == pytest.approx((x + 3, y + 2, 3), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(72)
        if kind == "pattern":
            assert stock.volume_mm3 == pytest.approx(11760, abs=1e-4)
            assert stock.minimum == pytest.approx((-30, -20, 0), abs=1e-5)
            assert stock.maximum == pytest.approx((30, 20, 5), abs=1e-5)
            hits = native_query(
                backend,
                "view.pick",
                {
                    "bodies": [stock.name],
                    "clouds": False,
                    "rays": [
                        {"origin": [-12, y, 20], "dir": [0, 0, -1]}
                        for y in (-10, -10 + spacing, 0)
                    ],
                },
            )["hits"]
            assert hits[0] is None and hits[1] is None
            assert hits[2]["point"] == pytest.approx((-12, 0, 5), abs=1e-5)
        else:
            assert stock.minimum == pytest.approx((-20, -length / 2, 0), abs=1e-5)
            assert stock.maximum == pytest.approx((20, length / 2, 2), abs=1e-5)
            assert stock.volume_mm3 == pytest.approx(80 * length, abs=1e-4)
        nodes = native_query(backend, "component.list", {})["components"]
        hardware = next(node for node in nodes if node["name"] == "Hardware")
        assert hardware["bodies"] == ["Witness"]
        assert len(hardware["occurrences"]) == 2
        assert sorted(
            tuple(item["transform"][3][:3]) for item in hardware["occurrences"]
        ) == [(x, 0, 0), (x, 10, 0)]
        owner = next(node for node in nodes if node["name"] == "Current")
        assert owner["bodies"] == [stock.name]

    with native_session(output, command, role="build") as backend:
        backend.execute(ModelIR((assembly,)))
        verify(backend, 100, 20, 20)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 100, 20, 20)
        edits = [("witness_offset_mm", 110)]
        edits.append(("pitch_mm", 15) if kind == "pattern" else ("sheet_depth_mm", 24))
        for name, value in edits:
            result = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert result["errors"] == [], result
        verify(backend, 110, 15, 24)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 110, 15, 24)
