"""Measure existing component and occurrence ownership across empty results."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BooleanIR


@pytest.mark.parametrize("initial_depth", [5, 10])
def test_linked_component_empty_result_replays(
    initial_depth, native_case, native_session, native_query
):
    """Given: A component with a scalar cut and an independently placed link.
    When: Save and edit the cut through full consumption and restoration.
    Then: Both occurrence identities and their shared definition stay intact.

    A root sentinel intersects the cutter but is not a material operand.
    Compare an initially empty component with one that becomes empty.
    """
    output, command = native_case(f"linked_empty_component_{initial_depth}")
    design = output / "model.sc"
    depth = ParameterIR("cut_depth_mm", LiteralIR(initial_depth), "mm")
    stock = ShapeIR(BoxIR(5, 5, 10), position=(2.5, 2.5, 5), name="Stock")
    tool = ShapeIR(BoxIR(7, 7, depth), position=(2.5, 2.5, 0), anchor="bottom")
    cut = ShapeIR(BooleanIR(stock, tool, "cut"))
    part = ComponentIR("Part", (cut,))
    link = OccurrenceIR(part, "Linked")
    sentinel = ShapeIR(BoxIR(2, 2, 4), position=(5.5, 2.5, 2), name="Sentinel")
    model = ModelIR((sentinel, part, link, PlacementIR(link, "at", (30, 0, 0))))
    component_id = None
    occurrence_ids = set()

    def verify(backend, height):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        expected = [((4.5, 1.5, 0), (6.5, 3.5, 4), 16)]
        if height < 10:
            expected.extend(
                ((x, 0, height), (x + 5, 5, 10), 25 * (10 - height))
                for x in (0, 30)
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
        assert len(definition["bodies"]) == int(height < 10)
        if height < 10:
            assert definition["bodies"] == ["Stock"]
        occurrences = {
            entry["id"]: entry["transform"] for entry in definition["occurrences"]
        }
        assert set(occurrences) == occurrence_ids
        poses = sorted(tuple(matrix[3][:3]) for matrix in occurrences.values())
        assert poses == [(0, 0, 0), (30, 0, 0)]
        assert {entry["id"] for entry in nodes[0]["children"]} == occurrence_ids

    with native_session(output, command, role="build") as backend:
        authored = model.to_dict()
        result = backend.execute(model)
        assert model.to_dict() == authored
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        occurrence_ids = {definition.occurrence, linked.occurrence}
        assert len(occurrence_ids) == 2 and linked.component == component_id
        expected = {"Sentinel"} if initial_depth == 10 else {"Sentinel", "Stock"}
        assert set(result.created_bodies) == expected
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
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, height)
