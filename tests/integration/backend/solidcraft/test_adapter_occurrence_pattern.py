"""Verify managed occurrence patterns through the neutral SolidCraft adapter."""

import pytest

from cbpf.ir import BoxIR, ComponentIR, ModelIR, Shape3DIR
from cbpf.ir.component import OccurrenceIR, OccurrencePatternIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-REPLAY", id="TEST-OCCURRENCE-PATTERN-REPLAY"
)
@pytest.mark.parametrize("axis", [0, 1, 2, 3, 4])
@pytest.mark.parametrize("sign", [1, -1])
@pytest.mark.parametrize("initial_count,pitch_sign", [(1, 1), (2, 1), (2, -1)])
def test_root_occurrence_row_in_parent_axes(
    axis, sign, initial_count, pitch_sign, native_case, native_session, native_query
):
    """Given: A rotated first root placement, linked sibling and other definition.
    When: Repeat in a signed parent direction and edit saved dimensions and pose.
    Then: Retain the exact source, unrelated placements and measured geometry.
    """
    output, command = native_case(
        f"root_occurrence_{axis}_{sign}_{initial_count}_{pitch_sign}"
    )
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(20), "mm")
    part = ComponentIR(
        "Part", (Shape3DIR(BoxIR(6, 4, height), anchor="bottom", name="Block"),)
    )
    sibling = OccurrenceIR(part, "Sibling", inherit_pose=False)
    other = ComponentIR(
        "Other", (Shape3DIR(BoxIR(3, 5, 2), anchor="bottom", name="OtherBlock"),)
    )
    sentinel = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    directions = (
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 1),
        (3 / 5, 4 / 5, 0),
        (1 / 3, -2 / 3, 2 / 3),
    )
    direction = tuple(sign * value for value in directions[axis])
    count = ParameterIR("count_n", LiteralIR(initial_count), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(15 * pitch_sign), "mm")
    model = ModelIR(
        (
            sentinel,
            part,
            sibling,
            other,
            PlacementIR(part, "at", (offset, 5, 0), (0, 0, 90)),
            PlacementIR(sibling, "at", (0, 50, 0)),
            PlacementIR(other, "at", (150, 0, 0)),
            OccurrencePatternIR(part, count, pitch, direction),
        )
    )
    values = {
        "height_mm": 4,
        "offset_mm": 20,
        "count_n": initial_count,
        "pitch_mm": 15 * pitch_sign,
    }
    component = seed = sibling_id = other_component = other_id = feature = (
        feature_name
    ) = None

    def inventory(backend):
        entries = native_query(backend, "component.list", {})["components"]
        nodes = {entry["id"]: entry for entry in entries}
        assert len(entries) == len(nodes) == 3
        assert set(nodes) == {0, component, other_component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        observed = {}
        for identity, name in ((component, "Block"), (other_component, "OtherBlock")):
            node = nodes[identity]
            assert node["parent"] == 0 and node["bodies"] == [name]
            for item in node["occurrences"]:
                occurrence = item["id"]
                assert type(occurrence) is int and occurrence not in observed
                observed[occurrence] = (identity, item)
        children = [item["id"] for item in nodes[0]["children"]]
        assert len(children) == len(observed)
        assert set(children) == set(observed)
        return observed

    def stations():
        x = values["offset_mm"]
        count = values["count_n"]
        pitch = values["pitch_mm"]
        return sorted(
            tuple(
                base + i * pitch * d
                for base, d in zip((x, 5, 0), direction, strict=True)
            )
            for i in range(count)
        )

    def verify(backend):
        h = values["height_mm"]
        expected = [
            ((-1, 99, 0), (1, 101, 2), 8),
            ((-3, 48, 0), (3, 52, h), 24 * h),
            ((148.5, -2.5, 0), (151.5, 2.5, 2), 30),
        ]
        for x, y, z in stations():
            expected.append(((x - 2, y - 3, z), (x + 2, y + 3, z + h), 24 * h))
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
        observed = inventory(backend)
        assert {seed, sibling_id, other_id} <= set(observed)
        assert observed[other_id][0] == other_component
        assert observed[sibling_id][0] == component
        assert observed[sibling_id][1]["transform"][3][:3] == pytest.approx((0, 50, 0))
        assert observed[other_id][1]["transform"][3][:3] == pytest.approx((150, 0, 0))
        assert observed[seed][1]["transform"][3][:3] == pytest.approx(
            (values["offset_mm"], 5, 0)
        )
        actual = []
        for identity, (definition, item) in observed.items():
            if identity in {other_id, sibling_id}:
                continue
            assert definition == component
            transform = item["transform"]
            assert transform[0][:3] == pytest.approx((0, 1, 0), abs=1e-5)
            assert transform[1][:3] == pytest.approx((-1, 0, 0), abs=1e-5)
            assert transform[2][:3] == pytest.approx((0, 0, 1), abs=1e-5)
            actual.append(tuple(transform[3][:3]))
        assert len(actual) == len(stations())
        for point, expected_point in zip(sorted(actual), stations(), strict=True):
            assert point == pytest.approx(expected_point, abs=1e-5)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )
        return observed

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        parts = {item.name: item for item in result.created_components}
        component, seed = parts["Part"].component, parts["Part"].occurrence
        other_component, other_id = parts["Other"].component, parts["Other"].occurrence
        (linked,) = result.created_occurrences
        sibling_id = linked.occurrence
        assert linked.component == component
        (pattern,) = result.occurrence_patterns
        feature = pattern.feature
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name and feature in result.created_features
        assert (pattern.component, pattern.source, pattern.parent) == (
            component,
            seed,
            0,
        )
        after = verify(backend)
        added = pattern.generated_occurrences
        assert len(added) == len(set(added)) == initial_count - 1
        assert set(added) == set(after) - {seed, sibling_id, other_id}
        (wire,) = [
            command.to_dict()["params"]
            for command in backend.last_commands
            if command.to_dict()["command"] == "solid.pattern.rectangular"
        ]
        assert wire == {
            "occurrences": [[seed]],
            "dir1": pytest.approx(direction),
            "count1": "count_n",
            "spacing1": "pitch_mm",
        }
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value, reopen in (
            ("offset_mm", 35, False),
            ("count_n", 4, False),
            ("pitch_mm", 18, False),
            ("pitch_mm", -18, True),
            ("pitch_mm", 18, False),
            ("height_mm", 6, False),
            ("count_n", 1, True),
            ("offset_mm", -10, False),
            ("count_n", 3, True),
            ("offset_mm", 20, True),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            verify(backend)
            if reopen:
                backend.save(design)
                native_query(backend, "doc.open", {"path": str(design)})
                verify(backend)


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-REPLAY", id="TEST-OCCURRENCE-PATTERN-ASSEMBLY"
)
@pytest.mark.parametrize("initial_count", [1, 2])
def test_root_subassembly_pattern_preserves_nested_definitions(
    initial_count, native_case, native_session, native_query
):
    """Given: A rotated root assembly with two distinct leaf definitions.
    When: Repeat the entire root occurrence and change count, pitch and height.
    Then: Share the nested definitions without flattening or duplicating them.
    """
    output, command = native_case(f"root_subassembly_pattern_{initial_count}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(20), "mm")
    a = ComponentIR(
        "PartA", (Shape3DIR(BoxIR(6, 4, height), anchor="bottom", name="BlockA"),)
    )
    b = ComponentIR(
        "PartB", (Shape3DIR(BoxIR(3, 5, 2), anchor="bottom", name="BlockB"),)
    )
    group = ComponentIR(
        "Group", (a, b, PlacementIR(b, "at", (12, 0, 0))), assembly=True
    )
    sentinel = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    count = ParameterIR("count_n", LiteralIR(initial_count), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(15), "mm")
    model = ModelIR(
        (
            sentinel,
            group,
            PlacementIR(group, "at", (offset, 5, 0), (0, 0, 90)),
            OccurrencePatternIR(group, count, pitch, (1, 0, 0)),
        )
    )
    values = {
        "height_mm": 4,
        "offset_mm": 20,
        "count_n": initial_count,
        "pitch_mm": 15,
    }
    parts = {}
    feature = feature_name = None

    def inventory(backend):
        entries = native_query(backend, "component.list", {})["components"]
        nodes = {entry["id"]: entry for entry in entries}
        owner = parts["Group"]
        assert len(entries) == len(nodes) == 4
        assert set(nodes) == {0, *(part.component for part in parts.values())}
        assert nodes[0]["bodies"] == ["Sentinel"]
        group_node = nodes[owner.component]
        assert group_node["parent"] == 0 and group_node["bodies"] == []
        assert {item["id"] for item in group_node["children"]} == {
            parts["PartA"].occurrence,
            parts["PartB"].occurrence,
        }
        for name, position in (("PartA", (0, 0, 0)), ("PartB", (12, 0, 0))):
            part = parts[name]
            node = nodes[part.component]
            assert node["parent"] == owner.component
            assert node["bodies"] == list(part.bodies)
            (occurrence,) = node["occurrences"]
            assert occurrence["id"] == part.occurrence
            assert occurrence["transform"][3][:3] == pytest.approx(position)
        observed = {item["id"]: item for item in group_node["occurrences"]}
        assert len(observed) == len(group_node["occurrences"])
        assert {item["id"] for item in nodes[0]["children"]} == set(observed)
        return observed

    def verify(backend):
        h, x, count, pitch = (
            values[key] for key in ("height_mm", "offset_mm", "count_n", "pitch_mm")
        )
        expected = [((-1, 99, 0), (1, 101, 2), 8)]
        for i in range(count):
            center = x + i * pitch
            expected.extend(
                (
                    ((center - 2, 2, 0), (center + 2, 8, h), 24 * h),
                    ((center - 2.5, 15.5, 0), (center + 2.5, 18.5, 2), 30),
                )
            )
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume, abs=1e-5)
        observed = inventory(backend)
        seed = parts["Group"].occurrence
        assert observed[seed]["transform"][3][:3] == pytest.approx((x, 5, 0))
        assert len(observed) == count
        stations = []
        for occurrence in observed.values():
            transform = occurrence["transform"]
            assert transform[0][:3] == pytest.approx((0, 1, 0), abs=1e-5)
            assert transform[1][:3] == pytest.approx((-1, 0, 0), abs=1e-5)
            assert transform[3][1:3] == pytest.approx((5, 0))
            stations.append(transform[3][0])
        assert sorted(stations) == pytest.approx([x + i * pitch for i in range(count)])
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )
        return observed

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        parts = {item.name: item for item in result.created_components}
        assert set(parts) == {"Group", "PartA", "PartB"}
        seed = parts["Group"].occurrence
        (pattern,) = result.occurrence_patterns
        feature = pattern.feature
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name and feature in result.created_features
        assert not result.created_occurrences
        assert (pattern.component, pattern.source, pattern.parent) == (
            parts["Group"].component,
            seed,
            0,
        )
        after = verify(backend)
        added = pattern.generated_occurrences
        assert len(added) == len(set(added)) == initial_count - 1
        assert set(added) == set(after) - {seed}
        backend.save(design)
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        verify(backend)
        for key, value in (
            ("offset_mm", 35),
            ("count_n", 4),
            ("pitch_mm", 18),
            ("height_mm", 6),
            ("count_n", 1),
            ("count_n", 3),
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


@pytest.mark.verifies(
    "VER-OCCURRENCE-PATTERN-REPLAY", id="TEST-OCCURRENCE-PATTERN-IDENTITY"
)
def test_root_pattern_retained_member_identity(
    native_case, native_session, native_query
):
    """Given: A managed root occurrence pattern and a linked sibling.
    When: Edit count, pitch, source translation and definition height.
    Then: Retained stations preserve their exact occurrence identities.
    """
    output, command = native_case("root_pattern_member_identity")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    offset = ParameterIR("offset_mm", LiteralIR(20), "mm")
    part = ComponentIR(
        "Part", (Shape3DIR(BoxIR(6, 4, height), anchor="bottom", name="Block"),)
    )
    sibling = OccurrenceIR(part, "Sibling", inherit_pose=False)
    witness = Shape3DIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    count = ParameterIR("count_n", LiteralIR(2), "")
    pitch = ParameterIR("pitch_mm", LiteralIR(15), "mm")
    model = ModelIR(
        (
            witness,
            part,
            sibling,
            PlacementIR(part, "at", (offset, 5, 0), (0, 0, 90)),
            PlacementIR(sibling, "at", (0, 50, 0)),
            OccurrencePatternIR(part, count, pitch, (1, 0, 0)),
        )
    )
    values = {"height_mm": 4, "offset_mm": 20, "count_n": 2, "pitch_mm": 15}
    component = seed = sibling_id = feature = feature_name = None

    def verify(backend):
        h, x, count, pitch = (
            values[key] for key in ("height_mm", "offset_mm", "count_n", "pitch_mm")
        )
        entries = native_query(backend, "component.list", {})["components"]
        nodes = {entry["id"]: entry for entry in entries}
        assert len(entries) == len(nodes) == 2
        assert set(nodes) == {0, component}
        assert nodes[0]["bodies"] == ["Sentinel"]
        node = nodes[component]
        assert node["parent"] == 0 and node["bodies"] == ["Block"]
        observed = {item["id"]: item for item in node["occurrences"]}
        assert len(observed) == len(node["occurrences"]) == count + 1
        assert {item["id"] for item in nodes[0]["children"]} == set(observed)
        assert observed[sibling_id]["transform"][3][:3] == pytest.approx((0, 50, 0))
        members = sorted(
            (
                (item["transform"][3][0], identity, item["transform"])
                for identity, item in observed.items()
                if identity != sibling_id
            ),
            key=lambda member: member[0],
        )
        assert len(members) == count
        assert members[0][1] == seed
        expected = [((-1, 99, 0), (1, 101, 2), 8), ((-3, 48, 0), (3, 52, h), 24 * h)]
        for i, (station, identity, transform) in enumerate(members):
            assert type(identity) is int
            assert station == pytest.approx(x + i * pitch)
            assert transform[3][1:3] == pytest.approx((5, 0))
            assert transform[0][:3] == pytest.approx((0, 1, 0), abs=1e-5)
            assert transform[1][:3] == pytest.approx((-1, 0, 0), abs=1e-5)
            assert transform[2][:3] == pytest.approx((0, 0, 1), abs=1e-5)
            center = x + i * pitch
            expected.append(((center - 2, 2, 0), (center + 2, 8, h), 24 * h))
        measured = sorted(backend.measure(), key=lambda item: item.minimum)
        assert len(measured) == len(expected)
        for body, (lo, hi, volume) in zip(measured, sorted(expected), strict=True):
            assert body.closed
            assert body.minimum == pytest.approx(lo, abs=1e-5)
            assert body.maximum == pytest.approx(hi, abs=1e-5)
            assert body.volume_mm3 == pytest.approx(volume)
        assert (
            native_query(backend, "timeline.inspect", {"feature": feature})["name"]
            == feature_name
        )
        return tuple(identity for _, identity, _ in members)

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (source,) = result.created_components
        component, seed = source.component, source.occurrence
        (linked,) = result.created_occurrences
        sibling_id = linked.occurrence
        assert linked.component == component
        (pattern,) = result.occurrence_patterns
        feature = pattern.feature
        feature_name = native_query(backend, "timeline.inspect", {"feature": feature})[
            "name"
        ]
        assert feature_name and feature in result.created_features
        assert (pattern.component, pattern.source, pattern.parent) == (
            component,
            seed,
            0,
        )
        previous = verify(backend)
        assert set(pattern.generated_occurrences) == set(previous) - {seed}
        backend.save(design)
    failures = []
    with native_session(
        output, command, "reopen-session.json", role="verify"
    ) as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        assert verify(backend) == previous
        for key, value in (
            ("count_n", 4),
            ("pitch_mm", 18),
            ("offset_mm", -10),
            ("height_mm", 6),
            ("count_n", 3),
            ("count_n", 1),
            ("count_n", 4),
            ("offset_mm", 20),
        ):
            edit = native_query(
                backend, "parameters.change", {"name": key, "expression": value}
            )
            assert edit["errors"] == [], (key, edit)
            values[key] = value
            current = verify(backend)
            retained = min(len(previous), len(current))
            if current[:retained] != previous[:retained]:
                failures.append((key, value, previous, current))
            backend.save(design)
            native_query(backend, "doc.open", {"path": str(design)})
            reopened = verify(backend)
            if reopened != current:
                failures.append(("reopen", key, value, current, reopened))
            previous = reopened
    assert not failures, failures
