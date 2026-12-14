"""Measure saved linked-occurrence patterns and exact source placement scope."""

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


@pytest.mark.parametrize("selection", ["definition", "first", "later"])
def test_linked_occurrence_pattern_replays(
    selection, native_case, native_session, native_query
):
    """Given: A definition with two independent placements and a root sentinel.
    When: Pattern one source and edit count, pitch and shared body height.
    Then: The exact source row grows and shrinks, with one shared definition.

    The later-placement case retains any refusal or nonparametric fallback.
    It must not be interpreted as a saved editable occurrence pattern.
    """
    output, command = native_case(f"linked_occurrence_pattern_{selection}")
    design = output / "model.sc"
    height = ParameterIR("height_mm", LiteralIR(4), "mm")
    block = ShapeIR(BoxIR(6, 4, height), name="Block", anchor="bottom")
    part = ComponentIR("Part", (block,))
    sibling = OccurrenceIR(part, "Sibling")
    sentinel = ShapeIR(BoxIR(2, 2, 2), position=(0, 100, 1), name="Sentinel")
    model = ModelIR(
        (sentinel, part, sibling, PlacementIR(sibling, "at", (0, 50, 0)))
    )
    values = {"count_n": 2, "pitch_mm": 15, "height_mm": 4}
    component_id = None
    original_ids = {}
    previous_ids = {}
    feature = None
    source_y = 50 if selection == "later" else 0
    other_y = 50 - source_y

    def verify(backend):
        count, pitch, h = (values[key] for key in ("count_n", "pitch_mm", "height_mm"))
        expected = {(i * pitch, source_y): i for i in range(count)}
        expected[(0, other_y)] = -1
        measured = sorted(backend.measure(), key=lambda body: body.minimum)
        assert len(measured) == len(expected) + 1
        actual = set()
        for body in measured:
            assert body.closed
            if body.name == "Sentinel":
                assert body.volume_mm3 == pytest.approx(8)
                assert body.minimum == pytest.approx((-1, 99, 0))
                assert body.maximum == pytest.approx((1, 101, 2))
                continue
            x, y = (
                round((lo + hi) / 2, 6)
                for lo, hi in zip(body.minimum[:2], body.maximum[:2], strict=True)
            )
            assert (x, y) in expected and (x, y) not in actual
            actual.add((x, y))
            assert body.volume_mm3 == pytest.approx(24 * h)
            assert body.minimum == pytest.approx((x - 3, y - 2, 0))
            assert body.maximum == pytest.approx((x + 3, y + 2, h))
        assert actual == expected.keys()
        tree = native_query(backend, "component.list", {})
        nodes = {entry["id"]: entry for entry in tree["components"]}
        assert set(nodes) == {0, component_id}
        assert nodes[0]["bodies"] == ["Sentinel"]
        definition = nodes[component_id]
        assert definition["parent"] == 0 and definition["bodies"] == ["Block"]
        current = {}
        for occurrence in definition["occurrences"]:
            x, y, z = occurrence["transform"][3][:3]
            assert z == 0 and (x, y) in expected
            station = expected[(x, y)]
            assert station not in current
            current[station] = occurrence["id"]
        assert current.keys() == set(expected.values())
        assert len(set(current.values())) == len(current)
        assert {entry["id"] for entry in nodes[0]["children"]} == set(current.values())
        assert current[0] == original_ids[source_y]
        assert current[-1] == original_ids[other_y]
        for station in current.keys() & previous_ids.keys():
            assert current[station] == previous_ids[station]
        previous_ids.clear()
        previous_ids.update(current)
        if feature is not None:
            assert (
                native_query(backend, "timeline.inspect", {"feature": feature})["name"]
                == "OccurrenceRow"
            )

    with native_session(output, command, role="build") as backend:
        result = backend.execute(model)
        (definition,) = result.created_components
        (linked,) = result.created_occurrences
        component_id = definition.component
        original_ids = {0: definition.occurrence, 50: linked.occurrence}
        assert linked.component == component_id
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
            else {"occurrences": [[original_ids[source_y]]]}
        )
        result = native_query(
            backend,
            "solid.pattern.rectangular",
            {
                **scope,
                "dir1": [1, 0, 0],
                "count1": "count_n",
                "spacing1": "pitch_mm",
                "name": "OccurrenceRow",
                "alignment": "right",
            },
        )
        assert len(result["occurrences"]) == 1
        feature = result.get("feature")
        verify(backend)
        assert type(feature) is int and feature >= 0, {
            "selection": selection,
            "response": result,
        }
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
