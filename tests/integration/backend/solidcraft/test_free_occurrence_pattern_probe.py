"""Distinguish free linked placements from an editable occurrence pattern."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_free_occurrence_pattern_retains_only_initial_placements(
    native_case, native_session, native_query
):
    """Given: A pattern request on a later linked occurrence.
    When: Save and edit the requested count, spacing and definition height.
    Then: The free placement remains fixed, but shared geometry still edits.

    This measures the documented fallback independently. The failed editable
    pattern oracle remains separate and unchanged.
    """
    output, command = native_case("free_occurrence_pattern")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    block = ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom")
    part = ComponentIR("Part", (block,))
    sibling = OccurrenceIR(part, "Sibling")
    pose = PlacementIR(sibling, "at", (0, 50, 0))
    model = ModelIR((part, sibling, pose))
    component_id = None
    ids = set()
    centers = {(0, 0, 0), (0, 50, 0), (15, 50, 0)}

    def verify(backend, h):
        tree = native_query(backend, "component.list", {})
        nodes = {entry["id"]: entry for entry in tree["components"]}
        assert set(nodes) == {0, component_id}
        assert nodes[0]["bodies"] == []
        part_node = nodes[component_id]
        assert part_node["bodies"] == ["Block"]
        placements = part_node["occurrences"]
        assert {entry["id"] for entry in placements} == ids
        actual = {tuple(entry["transform"][3][:3]) for entry in placements}
        assert actual == centers
        bodies = backend.measure()
        assert len(bodies) == 3
        observed = set()
        for body in bodies:
            assert body.closed
            x, y = (
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum[:2], body.maximum[:2], strict=True)
            )
            assert (x, y, 0) in centers
            observed.add((x, y, 0))
            assert body.minimum == pytest.approx((x - 3, y - 2, 0))
            assert body.maximum == pytest.approx((x + 3, y + 2, h))
            assert body.volume_mm3 == pytest.approx(24 * h)
        assert observed == centers

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        for key, value, unit in (
            ("count_n", 2, ""),
            ("pitch_mm", 15, "mm"),
        ):
            native_query(
                backend,
                "parameters.add",
                {"name": key, "expression": value, "unit": unit},
            )
        result = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                "occurrences": [[linked.occurrence]],
                "dir1": [1, 0, 0],
                "count1": "count_n",
                "spacing1": "pitch_mm",
                "name": "OccurrenceRow",
            },
        )
        assert result.get("feature") is None
        assert "placed once" in result["warning"]
        (copy,) = result["occurrences"]
        ids = {definition.occurrence, linked.occurrence, copy}
        assert len(ids) == 3
        verify(backend, 4)
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend, 4)
        h = 4
        for key, value in (
            ("count_n", 4),
            ("pitch_mm", 18),
            ("height_mm", 6),
            ("count_n", 1),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], edit
            if key == "height_mm":
                h = value
            verify(backend, h)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend, h)
