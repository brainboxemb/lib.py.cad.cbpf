"""Measure linked cross-owner copies in local and world placement frames."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, OccurrenceIR, PlacementIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("in_place", [False, True])
def test_cross_owner_linked_copy_replays(
    in_place, native_case, native_session, native_query
):
    """Given: A part and an independently transformed destination assembly.
    When: Copy the exact source occurrence into the destination.
    Then: Preserve the chosen placement frame, definition and saved edit history.
    """
    output, command = native_case(f"cross_owner_linked_copy_{in_place}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    part = ComponentIR(
        "Part", (ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom"),)
    )
    sentinel = ComponentIR(
        "Sentinel",
        (ShapeIR(BoxIR(2, 2, 2), name="Witness", anchor="bottom"),),
    )
    destination = ComponentIR(
        "Destination",
        (sentinel, PlacementIR(sentinel, "at", (0, 40, 0))),
        assembly=True,
    )
    model = ModelIR(
        (
            part,
            PlacementIR(part, "at", (10, 0, 0)),
            destination,
            PlacementIR(destination, "at", (100, 0, 0), rotation=(0, 0, 90)),
        )
    )
    part_id = parent_id = sentinel_id = None
    source_id = parent_occurrence = sentinel_occurrence = copy_id = None
    h = 4

    def verify(backend):
        expected = [
            ((7, -2, 0), (13, 2, h), 24 * h),
            ((59, -1, 0), (61, 1, 2), 8),
        ]
        if in_place:
            expected.append(((7, 18, 0), (13, 22, h), 24 * h))
            local_center = (20, 90, 0)
        else:
            expected.append(((78, 7, 0), (82, 13, h), 24 * h))
            local_center = (10, 20, 0)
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
        assert set(nodes) == {0, part_id, parent_id, sentinel_id}
        assert not nodes[0]["bodies"] and not nodes[parent_id]["bodies"]
        definition = nodes[part_id]
        assert definition["parent"] == 0
        assert definition["bodies"] == ["Block"]
        assert nodes[sentinel_id]["parent"] == parent_id
        assert nodes[sentinel_id]["bodies"] == ["Witness"]
        assert {item["id"] for item in nodes[0]["children"]} == {
            source_id,
            parent_occurrence,
        }
        assert {item["id"] for item in nodes[parent_id]["children"]} == {
            sentinel_occurrence,
            copy_id,
        }
        placements = {item["id"]: item for item in definition["occurrences"]}
        assert set(placements) == {source_id, copy_id}
        source = placements[source_id]
        copied = placements[copy_id]
        assert source["parent"] == 0 and copied["parent"] == parent_id
        assert source["transform"][3][:3] == pytest.approx((10, 0, 0))
        assert copied["transform"][3][:3] == pytest.approx(local_center, abs=1e-6)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        part_id = definitions["Part"].component
        source_id = definitions["Part"].occurrence
        parent_id = definitions["Destination"].component
        parent_occurrence = definitions["Destination"].occurrence
        sentinel_id = definitions["Sentinel"].component
        sentinel_occurrence = definitions["Sentinel"].occurrence
        params = {
            "occurrence": source_id,
            "path": [source_id],
            "parent": parent_id,
            "translate": [0, 20, 0],
            "in_place": in_place,
        }
        if in_place:
            params["parent_path"] = [parent_occurrence]
        copied = native_query(backend, "occurrence.copy", params)
        assert copied["component"] == part_id
        copy_id = copied["occurrence"]
        assert type(copy_id) is int and copy_id not in {
            source_id,
            parent_occurrence,
            sentinel_occurrence,
        }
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


def test_cross_owner_copy_into_shared_destination(
    native_case, native_session, native_query
):
    """Given: Two differently transformed occurrences of a destination assembly.
    When: Copy a part into the exact second destination path in world coordinates.
    Then: Create one shared child with the correct local and both world poses.
    """
    output, command = native_case("cross_owner_shared_destination")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    part = ComponentIR(
        "Part", (ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom"),)
    )
    sentinel = ComponentIR(
        "Sentinel",
        (ShapeIR(BoxIR(2, 2, 2), name="Witness", anchor="bottom"),),
    )
    destination = ComponentIR(
        "Destination",
        (sentinel, PlacementIR(sentinel, "at", (0, 40, 0))),
        assembly=True,
    )
    second = OccurrenceIR(destination, "Second", inherit_pose=False)
    model = ModelIR(
        (
            part,
            PlacementIR(part, "at", (10, 0, 0)),
            destination,
            PlacementIR(destination, "at", (100, 0, 0), rotation=(0, 0, 90)),
            second,
            PlacementIR(second, "at", (200, 0, 0), rotation=(0, 0, -90)),
        )
    )
    part_id = parent_id = sentinel_id = None
    source_id = first_id = second_id = sentinel_occurrence = copy_id = None
    h = 4

    def verify(backend):
        expected = [
            ((7, -2, 0), (13, 2, h), 24 * h),
            ((7, 18, 0), (13, 22, h), 24 * h),
            ((287, -22, 0), (293, -18, h), 24 * h),
            ((59, -1, 0), (61, 1, 2), 8),
            ((239, -1, 0), (241, 1, 2), 8),
        ]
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
        assert set(nodes) == {0, part_id, parent_id, sentinel_id}
        assert not nodes[0]["bodies"] and not nodes[parent_id]["bodies"]
        assert nodes[part_id]["bodies"] == ["Block"]
        assert nodes[sentinel_id]["bodies"] == ["Witness"]
        assert nodes[part_id]["parent"] == 0
        assert nodes[sentinel_id]["parent"] == parent_id
        assert {item["id"] for item in nodes[0]["children"]} == {
            source_id,
            first_id,
            second_id,
        }
        assert {item["id"] for item in nodes[parent_id]["children"]} == {
            sentinel_occurrence,
            copy_id,
        }
        parents = {item["id"]: item for item in nodes[parent_id]["occurrences"]}
        assert set(parents) == {first_id, second_id}
        assert parents[first_id]["transform"][3][:3] == pytest.approx((100, 0, 0))
        assert parents[second_id]["transform"][3][:3] == pytest.approx((200, 0, 0))
        placements = {item["id"]: item for item in nodes[part_id]["occurrences"]}
        assert set(placements) == {source_id, copy_id}
        assert placements[source_id]["parent"] == 0
        assert placements[copy_id]["parent"] == parent_id
        assert placements[source_id]["transform"][3][:3] == pytest.approx((10, 0, 0))
        assert placements[copy_id]["transform"][3][:3] == pytest.approx(
            (-20, -190, 0), abs=1e-6
        )
        (witness,) = nodes[sentinel_id]["occurrences"]
        assert witness["id"] == sentinel_occurrence

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        part_id = definitions["Part"].component
        source_id = definitions["Part"].occurrence
        parent_id = definitions["Destination"].component
        first_id = definitions["Destination"].occurrence
        sentinel_id = definitions["Sentinel"].component
        sentinel_occurrence = definitions["Sentinel"].occurrence
        (linked,) = result.created_occurrences
        assert linked.component == parent_id
        second_id = linked.occurrence
        copied = native_query(
            backend,
            "occurrence.copy",
            {
                "occurrence": source_id,
                "path": [source_id],
                "parent": parent_id,
                "parent_path": [second_id],
                "translate": [0, 20, 0],
                "in_place": True,
            },
        )
        assert copied["component"] == part_id
        copy_id = copied["occurrence"]
        assert type(copy_id) is int and copy_id not in {
            source_id,
            first_id,
            second_id,
            sentinel_occurrence,
        }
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


def test_cross_owner_material_copy_preserves_source_frame(
    native_case, native_session, native_query
):
    """Given: A source and destination with different rotated owner frames.
    When: Copy one body across owners and edit the source history and placement.
    Then: Preserve the captured frame, source dependency and new body ownership.
    """
    output, command = native_case("cross_owner_material_copy")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    source = ComponentIR(
        "Source", (ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom"),)
    )
    destination = ComponentIR(
        "Destination",
        (
            ShapeIR(
                BoxIR(2, 2, 2),
                position=(0, 40, 0),
                anchor="bottom",
                name="Witness",
            ),
        ),
    )
    model = ModelIR(
        (
            source,
            PlacementIR(source, "at", (10, 0, 0), rotation=(0, 0, 90)),
            destination,
            PlacementIR(destination, "at", (100, 0, 0), rotation=(0, 0, -90)),
        )
    )
    source_id = source_occurrence = destination_id = destination_occurrence = None
    copied_body = copied_feature = copied_name = None
    h = 4
    source_x = 10

    def verify(backend):
        expected = [
            ((source_x - 2, -3, 0), (source_x + 2, 3, h), 24 * h),
            ((8, 17, 0), (12, 23, h), 24 * h),
            ((139, -1, 0), (141, 1, 2), 8),
        ]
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
        assert set(nodes) == {0, source_id, destination_id}
        assert not nodes[0]["bodies"]
        assert nodes[source_id]["bodies"] == ["Block"]
        assert set(nodes[destination_id]["bodies"]) == {"Witness", copied_body}
        assert copied_name in nodes[destination_id]["features"]
        assert copied_name not in nodes[source_id]["features"]
        assert {item["id"] for item in nodes[0]["children"]} == {
            source_occurrence,
            destination_occurrence,
        }
        for component, occurrence, x in (
            (source_id, source_occurrence, source_x),
            (destination_id, destination_occurrence, 100),
        ):
            assert nodes[component]["parent"] == 0
            (placement,) = nodes[component]["occurrences"]
            assert placement["id"] == occurrence
            assert placement["transform"][3][:3] == pytest.approx((x, 0, 0))
        assert (
            native_query(backend, "timeline.inspect", {"feature": copied_feature})[
                "name"
            ]
            == copied_name
        )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        source_id = definitions["Source"].component
        source_occurrence = definitions["Source"].occurrence
        destination_id = definitions["Destination"].component
        destination_occurrence = definitions["Destination"].occurrence
        active = native_query(
            backend,
            "component.activate",
            {
                "component": destination_id,
                "occurrence": destination_occurrence,
                "path": [destination_occurrence],
            },
        )
        assert active["active"] == destination_id
        copied = native_query(
            backend,
            "solid.move",
            {"bodies": ["Block"], "copy": True, "translate": [0, 20, 0]},
        )
        (copied_body,) = copied["created_bodies"]
        assert copied_body not in {"Block", "Witness"}
        copied_feature = copied["feature"]
        assert type(copied_feature) is int
        copied_name = native_query(
            backend, "timeline.inspect", {"feature": copied_feature}
        )["name"]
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
        native_query(
            backend,
            "occurrence.move",
            {
                "occurrence": source_occurrence,
                "path": [source_occurrence],
                "translate": [5, 0, 0],
                "space": "world",
                "move_grounded": True,
            },
        )
        source_x = 15
        verify(backend)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        h = 6
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": h}
        )
        assert edit["errors"] == []
        verify(backend)


def test_material_copy_of_two_placements_of_one_definition(
    native_case, native_session, native_query
):
    """Given: Two world placements of one material definition.
    When: Copy both placed bodies in one operation into the root.
    Then: Preserve both exact source frames and shared material dependencies.
    """
    output, command = native_case("material_copy_two_placed_sources")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    part = ComponentIR(
        "Part", (ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom"),)
    )
    second = OccurrenceIR(part, "Second", inherit_pose=False)
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
    model = ModelIR(
        (
            witness,
            part,
            PlacementIR(part, "at", (10, 0, 0), rotation=(0, 0, 90)),
            second,
            PlacementIR(second, "at", (50, 0, 0)),
        )
    )
    component_id = first_id = second_id = None
    features = {}
    copied_names = set()
    h = 4
    second_x = 50

    def bounds(x, y, rotated):
        dx, dy = (2, 3) if rotated else (3, 2)
        return (x - dx, y - dy, 0), (x + dx, y + dy, h)

    def verify(backend):
        expected = [
            (*bounds(10, 0, True), 24 * h),
            (*bounds(second_x, 0, False), 24 * h),
            (*bounds(10, 20, True), 24 * h),
            (*bounds(50, 20, False), 24 * h),
            ((99, -1, -1), (101, 1, 1), 8),
        ]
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
        assert set(nodes) == {0, component_id}
        assert set(nodes[0]["bodies"]) == {"Witness", *copied_names}
        assert nodes[component_id]["bodies"] == ["Block"]
        assert nodes[component_id]["parent"] == 0
        assert {item["id"] for item in nodes[0]["children"]} == {first_id, second_id}
        placements = {item["id"]: item for item in nodes[component_id]["occurrences"]}
        assert set(placements) == {first_id, second_id}
        assert placements[first_id]["transform"][3][:3] == pytest.approx((10, 0, 0))
        assert placements[second_id]["transform"][3][:3] == pytest.approx(
            (second_x, 0, 0)
        )
        assert set(features.values()) <= set(nodes[0]["features"])
        assert set(features.values()).isdisjoint(nodes[component_id]["features"])
        for identity, name in features.items():
            assert (
                native_query(backend, "timeline.inspect", {"feature": identity})["name"]
                == name
            )
        observed = set()
        for name in copied_names:
            history = native_query(backend, "model.body_features", {"body": name})
            (entry,) = history["bodies"]
            assert entry["body"] == name
            (identity,) = {item["id"] for item in entry["features"]} & features.keys()
            assert identity not in observed
            observed.add(identity)
        assert observed == features.keys()

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        first_id = definition.occurrence
        second_id = linked.occurrence
        assert linked.component == component_id
        measured = backend.measure()
        names = []
        for occurrence, x, rotated in ((first_id, 10, True), (second_id, 50, False)):
            properties = native_query(
                backend,
                "occurrence.properties",
                {"occurrence": occurrence, "path": [occurrence]},
            )
            assert properties["path"] == [occurrence]
            (source,) = properties["bodies"]
            assert source["component"] == component_id
            assert source["path"] == [occurrence]
            lo, hi = bounds(x, 0, rotated)
            assert source["bbox"]["min"] == pytest.approx(lo)
            assert source["bbox"]["max"] == pytest.approx(hi)
            (name,) = (
                body.name
                for body in measured
                if body.minimum == pytest.approx(lo)
                and body.maximum == pytest.approx(hi)
            )
            names.append(name)
        assert len(set(names)) == 2
        copied = native_query(
            backend,
            "solid.move",
            {"bodies": names, "copy": True, "translate": [0, 20, 0]},
        )
        copied_names = set(copied["created_bodies"])
        assert len(copied_names) == len(copied["created_bodies"]) == 2
        assert copied_names.isdisjoint({"Witness", "Block", *names})
        identities = copied["features"]
        assert len(identities) == len(set(identities)) == 2
        assert all(type(identity) is int for identity in identities)
        assert copied["feature"] == identities[0]
        features = {
            identity: native_query(backend, "timeline.inspect", {"feature": identity})[
                "name"
            ]
            for identity in identities
        }
        assert len(set(features.values())) == 2
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        h = 6
        edit = native_query(
            backend, "parameters.change", {"name": "height_mm", "expression": h}
        )
        assert edit["errors"] == []
        verify(backend)
        native_query(
            backend,
            "occurrence.move",
            {
                "occurrence": second_id,
                "path": [second_id],
                "translate": [10, 0, 0],
                "space": "world",
                "move_grounded": True,
            },
        )
        second_x = 60
        verify(backend)
        backend.save(design)
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for h in (2, 4):
            edit = native_query(
                backend, "parameters.change", {"name": "height_mm", "expression": h}
            )
            assert edit["errors"] == []
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)


def test_exact_nested_body_path_with_coincident_placements(
    native_case, native_session, native_query
):
    """Given: Two coincident placements of one assembly containing one child.
    When: Resolve their exact child paths before and after a parent move.
    Then: Distinguish world body names without geometry or name heuristics.
    """
    output, command = native_case("exact_nested_body_path")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    child = ComponentIR(
        "Child", (ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom"),)
    )
    assembly = ComponentIR("Assembly", (child,), assembly=True)
    second = OccurrenceIR(assembly, "Second", inherit_pose=False)
    witness = ShapeIR(BoxIR(2, 2, 2), position=(100, 0, 0), name="Witness")
    model = ModelIR((witness, assembly, second))
    parent_id = child_id = first_id = second_id = child_occurrence = None
    copied_name = copied_feature = None
    h = 4
    second_x = 0

    def resolve(backend):
        paths = [[first_id, child_occurrence], [second_id, child_occurrence]]
        native_query(
            backend, "select.set", {"items": [{"type": "body", "name": "Witness"}]}
        )
        prior = native_query(backend, "selection.get", {"detail": False})
        try:
            native_query(
                backend,
                "select.set",
                {"items": [{"type": "occurrence", "path": path} for path in paths]},
            )
            selected = native_query(backend, "selection.get", {"detail": True})
            assert selected["count"] == len(selected["items"]) == 2
            by_path = {}
            for item in selected["items"]:
                assert item["type"] == "occurrence"
                assert item["component"]["id"] == child_id
                (name,) = item["bodies"]
                by_path[tuple(item["path"])] = name
            assert set(by_path) == {tuple(path) for path in paths}
            assert len(set(by_path.values())) == 2
            native_query(
                backend,
                "select.set",
                {
                    "items": [
                        {"type": "body", "name": name} for name in by_path.values()
                    ]
                },
            )
            selected = native_query(backend, "selection.get", {"detail": True})
            assert selected["count"] == len(selected["items"]) == 2
            for item in selected["items"]:
                path = tuple(item["occurrence_path"])
                assert item["component"]["id"] == child_id
                assert item.get("source_body", item["name"]) == "Block"
                assert item["name"] == by_path[path]
            return by_path
        finally:
            native_query(
                backend,
                "select.set",
                {"items": [{"type": "body", "name": "Witness"}]},
            )
            assert native_query(backend, "selection.get", {"detail": False}) == prior

    def verify(backend):
        expected = [
            ((-3, -2, 0), (3, 2, h), 24 * h),
            ((second_x - 3, -2, 0), (second_x + 3, 2, h), 24 * h),
            ((99, -1, -1), (101, 1, 1), 8),
        ]
        if copied_name is not None:
            expected.append(((27, 18, 0), (33, 22, h), 24 * h))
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
        assert set(nodes) == {0, parent_id, child_id}
        assert not nodes[parent_id]["bodies"]
        assert nodes[child_id]["bodies"] == ["Block"]
        assert nodes[child_id]["parent"] == parent_id
        assert {item["id"] for item in nodes[0]["children"]} == {first_id, second_id}
        assert {item["id"] for item in nodes[parent_id]["children"]} == {
            child_occurrence
        }
        (placement,) = nodes[child_id]["occurrences"]
        assert placement["id"] == child_occurrence
        assert placement["parent"] == parent_id
        if copied_name is None:
            assert nodes[0]["bodies"] == ["Witness"]
        else:
            assert set(nodes[0]["bodies"]) == {"Witness", copied_name}
            history = native_query(
                backend, "model.body_features", {"body": copied_name}
            )
            (entry,) = history["bodies"]
            assert copied_feature in {item["id"] for item in entry["features"]}

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        definitions = {item.name: item for item in result.created_components}
        parent_id = definitions["Assembly"].component
        first_id = definitions["Assembly"].occurrence
        child_id = definitions["Child"].component
        child_occurrence = definitions["Child"].occurrence
        (linked,) = result.created_occurrences
        assert linked.component == parent_id
        second_id = linked.occurrence
        verify(backend)
        resolve(backend)
        native_query(
            backend,
            "occurrence.move",
            {
                "occurrence": second_id,
                "path": [second_id],
                "translate": [30, 0, 0],
                "space": "world",
                "move_grounded": True,
            },
        )
        second_x = 30
        verify(backend)
        names = resolve(backend)
        copied = native_query(
            backend,
            "solid.move",
            {
                "bodies": [names[(second_id, child_occurrence)]],
                "copy": True,
                "translate": [0, 20, 0],
            },
        )
        (copied_name,) = copied["created_bodies"]
        assert copied_name not in {"Witness", "Block", *names.values()}
        copied_feature = copied["feature"]
        assert type(copied_feature) is int
        verify(backend)
        backend.save(design)

    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        resolve(backend)
        for h in (6, 2, 4):
            edit = native_query(
                backend, "parameters.change", {"name": "height_mm", "expression": h}
            )
            assert edit["errors"] == []
            verify(backend)
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            verify(backend)
            resolve(backend)
