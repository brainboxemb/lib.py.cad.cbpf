"""Distinguish a managed definition pattern from an exact nested occurrence path."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, PlacementIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("selection", ["definition", "path"])
def test_nested_occurrence_pattern_in_transformed_parent(
    selection, native_case, native_session, native_query
):
    """Given: A part in a translated and rotated parent assembly.
    When: Pattern its definition or its exact nested occurrence path.
    Then: Preserve world direction and distinguish editable from free placements.
    """
    output, command = native_case(f"nested_occurrence_pattern_{selection}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    part = ComponentIR(
        "Part",
        (ShapeIR(BoxIR(6, 4, height), position=(10, 0, 0), anchor="bottom"),),
    )
    assembly = ComponentIR("Assembly", (part,), assembly=True)
    sentinel = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    model = ModelIR(
        (
            sentinel,
            assembly,
            PlacementIR(assembly, "at", (100, 0, 0), rotation=(0, 0, 90)),
        )
    )
    values = {"count_n": 2, "pitch_mm": 15, "height_mm": 4}
    part_id = assembly_id = parent_occurrence = seed = None
    local_body = None
    feature = None
    initial_ids = set()

    def verify(backend):
        count = values["count_n"] if selection == "definition" else 2
        pitch = values["pitch_mm"] if selection == "definition" else 15
        h = values["height_mm"]
        expected = [((-1, 99, 0), (1, 101, 2), 8)]
        expected.extend(
            ((98 + i * pitch, 7, 0), (102 + i * pitch, 13, h), 24 * h)
            for i in range(count)
        )
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, assembly_id, part_id}
        assert nodes[0]["bodies"] == ["Sentinel"]
        assert not nodes[assembly_id]["bodies"]
        definition = nodes[part_id]
        assert definition["parent"] == assembly_id
        assert definition["bodies"] == [local_body]
        placements = definition["occurrences"]
        ids = {item["id"] for item in placements}
        assert len(placements) == len(ids) == count
        assert seed in ids
        assert {item["id"] for item in nodes[0]["children"]} == {parent_occurrence}
        assert {item["id"] for item in nodes[assembly_id]["children"]} == ids
        # The parent's quarter turn maps a world X offset to local negative Y.
        actual = sorted(
            tuple(round(value, 6) for value in item["transform"][3][:3])
            for item in placements
        )
        assert actual == sorted((0, -i * pitch, 0) for i in range(count))
        if selection == "path":
            assert ids == initial_ids
        else:
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == "NestedRow"
            )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        part_id = definitions["Part"].component
        assembly_id = definitions["Assembly"].component
        parent_occurrence = definitions["Assembly"].occurrence
        seed = definitions["Part"].occurrence
        (local_body,) = definitions["Part"].bodies
        for key in ("count_n", "pitch_mm"):
            native_query(
                backend,
                "parameters.add",
                {
                    "name": key,
                    "expression": values[key],
                    "unit": "" if key == "count_n" else "mm",
                },
            )
        scope = (
            {"components": ["Part"]}
            if selection == "definition"
            else {"occurrences": [[parent_occurrence, seed]]}
        )
        pattern = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                **scope,
                "dir1": [1, 0, 0],
                "count1": "count_n",
                "spacing1": "pitch_mm",
                "name": "NestedRow",
            },
        )
        (copy,) = pattern["occurrences"]
        initial_ids = {seed, copy}
        feature = pattern.get("feature")
        if selection == "path":
            assert feature is None and "placed once" in pattern["warning"]
        else:
            assert type(feature) is int and feature >= 0
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("count_n", 4),
            ("pitch_mm", 18),
            ("height_mm", 6),
            ("count_n", 1),
            ("count_n", 2),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
