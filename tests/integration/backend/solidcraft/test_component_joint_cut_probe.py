"""Probe component-local fixed participation across linked occurrences."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR


@pytest.mark.parametrize("initial_depth", [5, 10])
def test_component_joint_cut_replay(
    initial_depth, native_case, native_session, native_query
):
    """Given: A linked component containing two independent material bodies.
    When: Apply one component-local cut and edit through complete consumption.
    Then: Preserve definition, occurrence identity, placement and root material.
    """
    output, command = native_case(f"component_joint_cut_{initial_depth}")
    design = output / "model.sc"
    a = ShapeIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="A")
    b = ShapeIR(BoxIR(5, 5, 10), position=(12.5, 2.5, 5), name="B")
    sentinel = ShapeIR(BoxIR(5, 5, 10), position=(32.5, 2.5, 5), name="Sentinel")
    part = ComponentIR("Part", (a, b))
    link = OccurrenceIR(part, "Linked")
    model = ModelIR((sentinel, part, link, PlacementIR(link, "at", (60, 0, 0))))
    component_id = None
    occurrence_ids = set()

    def verify(backend, height):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        expected = [((30, 0, 0), (35, 5, 10), 250)]
        if height < 10:
            expected.extend(
                ((x, 0, height), (x + 5, 5, 10), 25 * (10 - height))
                for x in (0, 10, 60, 70)
            )
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo)
            assert body.maximum == pytest.approx(hi)
            assert body.volume_mm3 == pytest.approx(volume)
        tree = native_query(backend, "component.list", {})
        nodes = {entry["id"]: entry for entry in tree["components"]}
        assert set(nodes) == {0, component_id}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component_id]
        assert definition["parent"] == 0
        assert set(definition["bodies"]) == ({"A", "B"} if height < 10 else set())
        occurrences = {
            entry["id"]: entry["transform"] for entry in definition["occurrences"]
        }
        assert set(occurrences) == occurrence_ids
        poses = sorted(tuple(matrix[3][:3]) for matrix in occurrences.values())
        assert poses == [(0, 0, 0), (60, 0, 0)]
        assert {entry["id"] for entry in nodes[0]["children"]} == occurrence_ids

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        occurrence_ids = {definition.occurrence, linked.occurrence}
        assert len(occurrence_ids) == 2 and linked.component == component_id
        verify(backend, 0)
        native_query(backend, "component.activate", {"component": component_id})
        native_query(
            backend,
            "parameters.add",
            {"name": "cut_depth_mm", "expression": initial_depth, "unit": "mm"},
        )
        native_query(backend, "sketch.create", {"plane": "XY", "name": "Cutters"})
        for x in (0, 10, 30):
            native_query(
                backend,
                "sketch.rectangle.two_point",
                {"p0": [x - 1, -1], "p1": [x + 6, 6]},
            )
        native_query(backend, "sketch.finish", {})
        cut = native_query(
            backend,
            "solid.extrude",
            {
                "sketch": "Cutters",
                "profiles": "all",
                "distance": "cut_depth_mm",
                "operation": "cut",
                "targets": ["B", "A"],
            },
        )
        assert set(cut["removed_bodies"]) == (
            {"A", "B"} if initial_depth == 10 else set()
        )
        assert set(cut["changed_bodies"]) == (
            {"A", "B"} if initial_depth < 10 else set()
        )
        assert cut["created_bodies"] == []
        feature = cut["feature"]
        name = native_query(backend, "timeline.inspect", {"feature": feature})["name"]
        native_query(backend, "component.activate", {"component": 0})
        verify(backend, initial_depth)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, initial_depth)
        for height in (10, 5, 2, 10, 5):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "cut_depth_mm", "expression": height},
            )
            assert edit["errors"] == [], edit
            verify(backend, height)
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == name
            )
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)
