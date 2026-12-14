"""Distinguish copied feature parameters from shared design parameters."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, OccurrenceIR, PlacementIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_independent_component_clone_replays(native_case, native_session, native_query):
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
        shared = [row for row in current.values() if row["uses"] == ["height_mm"]]
        assert len(shared) == 2
        assert all(row["value"] == pytest.approx(h) for row in shared)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        part_id = definition.component
        source_occurrence = definition.occurrence
        initial = rows(backend)
        (source_length,) = (name for name, row in initial.items() if row["value"] == 2)
        (source_width,) = (name for name, row in initial.items() if row["value"] == 3)
        users = native_query(backend, "parameters.users", {"name": source_length})
        (source_feature,) = {entry["id"] for entry in users["drives"]}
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
        (clone_length,) = (name for name in new_names if current[name]["value"] == 2)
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


def test_independent_assembly_clone_preserves_internal_sharing(
    native_case, native_session, native_query
):
    """Given: A child definition placed twice inside one assembly.
    When: Clone the assembly and edit each distinct child history.
    Then: Preserve sharing inside each assembly, with independent definitions.
    """
    output, command = native_case("independent_assembly_clone")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    child = ComponentIR(
        "Child", (ShapeIR(BoxIR(2, 3, height), name="Block", anchor="bottom"),)
    )
    sibling = OccurrenceIR(child, "Sibling")
    assembly = ComponentIR(
        "Assembly",
        (child, sibling, PlacementIR(sibling, "at", (0, 20, 0))),
        assembly=True,
    )
    model = ModelIR((assembly,))
    source_parent = source_child = source_root = None
    clone_parent = clone_child = clone_root = None
    source_ids = set()
    clone_ids = set()
    source_length = clone_length = None
    lengths = [2, 2]

    def nodes(backend):
        return {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }

    def rows(backend):
        response = native_query(backend, "parameters.list", {"filter": "feature"})
        assert response["cycles"] == []
        return {row["name"]: row for row in response["parameters"]}

    def verify(backend):
        expected = []
        for x, length in zip((0, 60), lengths, strict=True):
            for y in (0, 20):
                expected.append(
                    (
                        (x - length / 2, y - 1.5, 0),
                        (x + length / 2, y + 1.5, 4),
                        12 * length,
                    )
                )
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)

        current = nodes(backend)
        assert set(current) == {
            0,
            source_parent,
            source_child,
            clone_parent,
            clone_child,
        }
        assert not current[0]["bodies"]
        assert {item["id"] for item in current[0]["children"]} == {
            source_root,
            clone_root,
        }
        for parent, child_id, root, ids, x in (
            (source_parent, source_child, source_root, source_ids, 0),
            (clone_parent, clone_child, clone_root, clone_ids, 60),
        ):
            assert current[parent]["parent"] == 0
            assert not current[parent]["bodies"]
            (parent_placement,) = current[parent]["occurrences"]
            assert parent_placement["id"] == root
            assert parent_placement["transform"][3][:3] == pytest.approx((x, 0, 0))
            assert current[child_id]["parent"] == parent
            assert len(current[child_id]["bodies"]) == 1
            assert len(current[child_id]["features"]) == 1
            placements = current[child_id]["occurrences"]
            assert len(placements) == 2
            assert {item["id"] for item in placements} == ids
            assert {item["id"] for item in current[parent]["children"]} == ids
            assert all(item["parent"] == parent for item in placements)
            centers = sorted(tuple(item["transform"][3][:3]) for item in placements)
            assert centers[0] == pytest.approx((0, 0, 0))
            assert centers[1] == pytest.approx((0, 20, 0))
        assert source_ids.isdisjoint(clone_ids)
        assert current[source_child]["bodies"] != current[clone_child]["bodies"]
        assert current[source_child]["features"] != current[clone_child]["features"]
        current_rows = rows(backend)
        assert current_rows[source_length]["value"] == pytest.approx(lengths[0])
        assert current_rows[clone_length]["value"] == pytest.approx(lengths[1])

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        source_parent = definitions["Assembly"].component
        source_root = definitions["Assembly"].occurrence
        source_child = definitions["Child"].component
        (linked,) = result.created_occurrences
        assert linked.component == source_child
        source_ids = {definitions["Child"].occurrence, linked.occurrence}
        current = nodes(backend)
        (feature_name,) = current[source_child]["features"]
        (source_length,) = (
            name
            for name, row in rows(backend).items()
            if row["feature"] == feature_name and row["value"] == 2
        )
        copied = native_query(
            backend,
            "component.paste_new",
            {
                "component": source_parent,
                "occurrence": source_root,
                "path": [source_root],
                "translate": [60, 0, 0],
            },
        )
        assert copied["components"] == 2 and copied["bodies"] == 1
        assert copied["frozen_bodies"] == []
        clone_parent = copied["component"]
        clone_root = copied["occurrence"]
        current = nodes(backend)
        (clone_child,) = (
            entry["id"] for entry in current.values() if entry["parent"] == clone_parent
        )
        clone_ids = {item["id"] for item in current[clone_child]["occurrences"]}
        (clone_feature_name,) = current[clone_child]["features"]
        (clone_length,) = (
            name
            for name, row in rows(backend).items()
            if row["feature"] == clone_feature_name and row["value"] == 2
        )
        assert source_length != clone_length
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for index, name, value in ((0, source_length, 3), (1, clone_length, 5)):
            edit = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert edit["errors"] == []
            lengths[index] = value
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


def test_clone_reports_frozen_transferred_body(
    native_case, native_session, native_query
):
    """Given: A body transferred into a component from an external feature.
    When: Clone the component and edit the original feature.
    Then: Report the frozen body and retain its independent geometric snapshot.
    """
    output, command = native_case("clone_frozen_transferred_body")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    model = ModelIR((ShapeIR(BoxIR(2, 3, height), name="Outside", anchor="bottom"),))
    part_id = clone_id = part_occurrence = clone_occurrence = None
    h = 4

    def verify(backend):
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == 2
        for body, x, depth in zip(measured, (0, 30), (h, 4), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx((x - 1, -1.5, 0), abs=1e-5)
            assert body.maximum == pytest.approx((x + 1, 1.5, depth), abs=1e-5)
            assert body.volume_mm3 == pytest.approx(6 * depth, abs=1e-5)
        nodes = {
            entry["id"]: entry
            for entry in native_query(backend, "component.list", {})["components"]
        }
        assert set(nodes) == {0, part_id, clone_id}
        assert not nodes[0]["bodies"]
        assert nodes[part_id]["bodies"] == ["Outside"]
        assert len(nodes[clone_id]["bodies"]) == 1
        assert nodes[clone_id]["bodies"] != nodes[part_id]["bodies"]
        for component, occurrence, x in (
            (part_id, part_occurrence, 0),
            (clone_id, clone_occurrence, 30),
        ):
            assert nodes[component]["parent"] == 0
            (placement,) = nodes[component]["occurrences"]
            assert placement["id"] == occurrence
            assert placement["transform"][3][:3] == pytest.approx((x, 0, 0))
        assert {item["id"] for item in nodes[0]["children"]} == {
            part_occurrence,
            clone_occurrence,
        }

    with native_session(output, command, role="build") as backend:
        backend.execute(model)
        part = native_query(
            backend,
            "component.create",
            {"name": "Transferred", "parent": 0, "activate": False},
        )
        part_id = part["component"]
        part_occurrence = part["occurrence"]
        transferred = native_query(
            backend,
            "component.move_bodies",
            {"component": part_id, "bodies": ["Outside"]},
        )
        assert transferred["component"] == part_id
        assert transferred["bodies"] == ["Outside"]
        copied = native_query(
            backend,
            "component.paste_new",
            {
                "component": part_id,
                "occurrence": part_occurrence,
                "path": [part_occurrence],
                "translate": [30, 0, 0],
            },
        )
        clone_id = copied["component"]
        clone_occurrence = copied["occurrence"]
        assert clone_id != part_id and clone_occurrence != part_occurrence
        assert copied["components"] == copied["bodies"] == 1
        assert copied["frozen_bodies"] == ["Outside"]
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for h in (6, 2, 4):
            edit = native_query(
                backend, "parameters.change", {"name": "height_mm", "expression": h}
            )
            assert edit["errors"] == []
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
