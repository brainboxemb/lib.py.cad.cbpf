"""Native exploded presentation, exact physical placement and persistence."""

import json
from dataclasses import asdict
from time import perf_counter

import pytest

from cbpf.ir import BoxIR, ModelIR, Shape3DIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.exploded_view import ExplodedMoveIR, ExplodedViewIR


@pytest.mark.verifies("VER-EXPLODED-SC-NATIVE", id="TEST-EXPLODED-SC-NATIVE")
def test_native_exploded_views(native_case, native_session, native_query):
    """Given: Three linked centered cubes and two presentation views.
    When: Switch views, export while exploded, save and reopen the document.
    Then: Display changes; physical properties, BOM and STEP remain assembled.
    """
    output, command = native_case("exploded_views")
    first = ComponentIR("Cube", (Shape3DIR(BoxIR(10, 10, 10)),))
    second = OccurrenceIR(first, "Second")
    third = OccurrenceIR(first, "Third")
    model = ModelIR(
        (
            first,
            second,
            PlacementIR(second, "at", (30, 0, 0)),
            third,
            PlacementIR(third, "at", (60, 0, 0)),
        ),
        exploded_views=(
            ExplodedViewIR("Automatic", scale=1.5),
            ExplodedViewIR(
                "Manual",
                moves=(
                    ExplodedMoveIR(second, (0, 25, 0)),
                    ExplodedMoveIR(third, (0, 50, 10)),
                ),
            ),
        ),
        active_exploded_view="Manual",
    )
    assembled = ((0, 0, 0), (30, 0, 0), (60, 0, 0))
    manual = ((0, 0, 0), (30, 25, 0), (60, 50, 10))
    automatic = ((-45, 0, 0), (30, 0, 0), (105, 0, 0))
    path = output / "model.sc"
    query = native_query
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (part,) = executed.created_components
        left, right = executed.created_occurrences
        ids = (part.occurrence, left.occurrence, right.occurrence)
        assert left.component == right.component == part.component
        assert len(set(ids)) == 3
        commands = [cmd.to_dict() for cmd in backend.last_commands]
        assert [cmd["command"] for cmd in commands[-3:]] == [
            "explode.create",
            "explode.create",
            "explode.show",
        ]
        views = query(backend, "explode.list", {})["views"]
        by_name = {view["name"]: view for view in views}
        assert set(by_name) == {"Manual", "Automatic"}
        assert by_name["Manual"]["moves"] == [
            [ids[1], [0, 25, 0]],
            [ids[2], [0, 50, 10]],
        ]
        _assert_state(backend, query, ids, assembled, manual)

        # Independently calibrated mask of the displayed geometry.
        start = perf_counter()
        mask = query(backend, "inspect.silhouette", {"view": "top", "rows": 600})
        mask_seconds = perf_counter() - start
        assert mask["projection"] == "parallel"
        assert mask["right"] == pytest.approx((1, 0, 0))
        assert mask["up"] == pytest.approx((0, 1, 0))
        assert mask["box_mm"][0] == pytest.approx((-5, -5))
        assert mask["box_mm"][1] == pytest.approx((65, 55))
        assert mask["mm_per_px"] == pytest.approx(0.1)
        assert (mask["width"], mask["height"]) == (700, 600)
        expected = []
        for row in range(600):
            if row < 100:
                expected.append([[600, 700]])
            elif 250 <= row < 350:
                expected.append([[300, 400]])
            elif 500 <= row:
                expected.append([[0, 100]])
            else:
                expected.append([])
        assert mask["mask"] == expected
        (output / "silhouette.json").write_text(json.dumps(mask, indent=2))
        (output / "silhouette-timing.json").write_text(
            json.dumps({"native_rpc_seconds": mask_seconds, "rows": 600}, indent=2)
        )

        properties = query(backend, "occurrence.properties", {"occurrence": ids[2]})
        assert properties["total"]["center_of_mass"] == pytest.approx((60, 0, 0))
        assert properties["total"]["volume_mm3"] == pytest.approx(1000)
        bom = query(backend, "assembly.bom", {})
        assert bom["total_occurrences"] == 3
        (row,) = bom["rows"]
        assert row["count"] == 3
        exported = output / "assembled.step"
        backend.export(executed, exported)
        (output / "exploded.png").write_bytes(
            backend.screenshot(
                view="iso", width=800, height=600, grid=False, axes=False
            )
        )
        _assert_state(backend, query, ids, assembled, manual)

        query(backend, "explode.show", {"view": by_name["Automatic"]["id"]})
        _assert_state(backend, query, ids, assembled, automatic)
        query(backend, "explode.show", {"view": None})
        _assert_state(backend, query, ids, assembled, assembled)
        assert query(backend, "assembly.bom", {}) == bom
        assert (
            query(backend, "occurrence.properties", {"occurrence": ids[2]})
            == properties
        )
        (output / "assembled.png").write_bytes(
            backend.screenshot(
                view="iso", width=800, height=600, grid=False, axes=False
            )
        )
        query(backend, "explode.show", {"view": by_name["Manual"]["id"]})
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        assert query(backend, "explode.list", {})["views"] == views
        _assert_state(backend, query, ids, assembled, assembled)
        query(backend, "explode.show", {"view": by_name["Manual"]["id"]})
        _assert_state(backend, query, ids, assembled, manual)
        bodies = backend.measure()
        query(backend, "doc.open", {"path": str(exported)})
        imported = sorted(backend.measure(), key=lambda body: body.minimum[0])
        assert len(imported) == 3
        for body, center in zip(imported, assembled, strict=True):
            assert body.closed
            assert body.volume_mm3 == pytest.approx(1000)
            assert body.minimum == pytest.approx(tuple(v - 5 for v in center))
            assert body.maximum == pytest.approx(tuple(v + 5 for v in center))
    for name, value in (
        ("ir.json", model.to_dict()),
        ("execution.json", {**asdict(executed), "status": "passed"}),
        (
            "verification.json",
            {
                "result": "passed",
                "execution_id": executed.execution_id,
                "bodies": [asdict(body) for body in bodies],
            },
        ),
    ):
        (output / name).write_text(json.dumps(value, indent=2))


@pytest.mark.verifies("VER-EXPLODED-SC-NATIVE", id="TEST-EXPLODED-SC-NESTED")
def test_native_nested_exploded_view(native_case, native_session, native_query):
    """Given: A pin inside a frame turned 90 degrees about world Z.
    When: Displace the exact child by 80 mm along world X.
    Then: The pin moves along world X and the frame remains unchanged.
    """
    output, command = native_case("exploded_nested")
    pin = ComponentIR("Pin", (Shape3DIR(BoxIR(10, 10, 30), position=(30, 10, 25)),))
    frame = ComponentIR(
        "Frame", (Shape3DIR(BoxIR(60, 20, 10), position=(30, 10, 5)), pin)
    )
    model = ModelIR(
        (frame, PlacementIR(frame, "rotate", (0, 0, 90))),
        exploded_views=(
            ExplodedViewIR("Out", moves=(ExplodedMoveIR(pin, (80, 0, 0)),)),
        ),
        active_exploded_view="Out",
    )
    with native_session(output, command) as backend:
        backend.execute(model)
        shown = sorted(backend.measure(), key=lambda body: body.volume_mm3)
        assert len(shown) == 2
        _assert_pin_bounds(shown[0], (70, 30, 25))
        view = native_query(backend, "explode.list", {})["views"][0]
        native_query(backend, "explode.show", {"view": None})
        restored = sorted(backend.measure(), key=lambda body: body.volume_mm3)
        assert len(restored) == 2
        _assert_pin_bounds(restored[0], (-10, 30, 25))
        assert restored[1] == shown[1]
        assert view["name"] == "Out"
        assert view["moves"][0][1] == [80, 0, 0]


def _assert_pin_bounds(body, center):
    assert body.closed
    assert body.volume_mm3 == pytest.approx(3000)
    half = (5, 5, 15)
    assert body.minimum == pytest.approx(
        tuple(v - d for v, d in zip(center, half, strict=True))
    )
    assert body.maximum == pytest.approx(
        tuple(v + d for v, d in zip(center, half, strict=True))
    )


def _assert_state(backend, query, ids, physical, displayed):
    occurrences = {
        row["id"]: row
        for component in query(backend, "component.list", {})["components"]
        for row in component.get("occurrences", [])
    }
    for identity, expected in zip(ids, physical, strict=True):
        assert occurrences[identity]["transform"][3] == pytest.approx((*expected, 1))
    bodies = sorted(backend.measure(), key=lambda body: body.minimum[0])
    assert len(bodies) == 3
    for body, center in zip(bodies, displayed, strict=True):
        assert body.closed
        assert body.volume_mm3 == pytest.approx(1000)
        assert body.minimum == pytest.approx(tuple(value - 5 for value in center))
        assert body.maximum == pytest.approx(tuple(value + 5 for value in center))
