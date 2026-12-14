"""Distinguish copied feature parameters from shared design parameters."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_independent_component_clone_replays(
    native_case, native_session, native_query
):
    """Given: A part with a local dimension dependency and a design parameter.
    When: Paste a new definition and independently edit its feature inputs.
    Then: Preserve independent history and the explicit shared design parameter.
    """
    output, command = native_case("independent_component_clone")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    part = ComponentIR(
        "Part", (ShapeIR(BoxIR(2, 3, height), name="Block", anchor="bottom"),)
    )
    model = ModelIR((part,))
    part_id = clone_id = source_occurrence = clone_occurrence = None
    source_length = source_width = clone_length = clone_width = None
    source_feature = clone_feature = None
    lengths = [2, 2]
    h = 4

    def rows(backend):
        response = native_query(backend, "parameters.list", {"filter": "feature"})
        assert response["cycles"] == []
        return {row["name"]: row for row in response["parameters"]}

    def change(backend, name, expression):
        response = native_query(
            backend, "parameters.change", {"name": name, "expression": expression}
        )
        assert response["errors"] == []

    def verify(backend):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == 2
        for body, x, length in zip(measured, (0, 30), lengths, strict=True):
            assert body.closed
            assert body.minimum == pytest.approx((x - length / 2, -length, 0))
            assert body.maximum == pytest.approx((x + length / 2, length, h))
            assert body.volume_mm3 == pytest.approx(2 * length * length * h)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, part_id, clone_id}
        assert not nodes[0]["bodies"]
        for definition_id, occurrence_id, x in (
            (part_id, source_occurrence, 0),
            (clone_id, clone_occurrence, 30),
        ):
            definition = nodes[definition_id]
            assert definition["parent"] == 0
            assert len(definition["bodies"]) == 1
            (placement,) = definition["occurrences"]
            assert placement["id"] == occurrence_id
            assert placement["transform"][3][:3] == pytest.approx((x, 0, 0))
        assert nodes[part_id]["bodies"] != nodes[clone_id]["bodies"]
        assert {item["id"] for item in nodes[0]["children"]} == {
            source_occurrence,
            clone_occurrence,
        }
        assert source_feature != clone_feature
        for feature in (source_feature, clone_feature):
            assert native_query(backend, "timeline.inspect", {"feature": feature})
        current = rows(backend)
        for length, width, value in zip(
            (source_length, clone_length),
            (source_width, clone_width),
            lengths,
            strict=True,
        ):
            assert current[length]["value"] == pytest.approx(value)
            assert current[width]["value"] == pytest.approx(2 * value)
            assert current[width]["uses"] == [length]
        shared = [
            row for row in current.values() if row["uses"] == ["height_mm"]
        ]
        assert len(shared) == 2
        assert all(row["value"] == pytest.approx(h) for row in shared)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        part_id = definition.component
        source_occurrence = definition.occurrence
        initial = rows(backend)
        (source_length,) = (
            name for name, row in initial.items() if row["value"] == 2
        )
        (source_width,) = (
            name for name, row in initial.items() if row["value"] == 3
        )
        users = native_query(backend, "parameters.users", {"name": source_length})
        (source_feature,) = {entry["feature"] for entry in users["drives"]}
        change(backend, source_width, f"{source_length} * 2")
        copied = native_query(
            backend,
            "component.paste_new",
            {
                "component": part_id,
                "occurrence": source_occurrence,
                "path": [source_occurrence],
                "translate": [30, 0, 0],
            },
        )
        clone_id = copied["component"]
        clone_occurrence = copied["occurrence"]
        assert clone_id != part_id and clone_occurrence != source_occurrence
        assert copied["components"] == copied["bodies"] == 1
        assert copied["frozen_bodies"] == []
        (clone_feature,) = copied["features"]
        current = rows(backend)
        new_names = current.keys() - initial.keys()
        (clone_length,) = (
            name for name in new_names if current[name]["value"] == 2
        )
        (clone_width,) = (
            name for name in new_names if current[name]["uses"] == [clone_length]
        )
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for name, value, index in (
            (source_length, 3, 0),
            (clone_length, 4, 1),
            ("height_mm", 6, None),
        ):
            change(backend, name, value)
            if index is None:
                h = value
            else:
                lengths[index] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
