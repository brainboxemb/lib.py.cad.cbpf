"""Native exploded presentation, exact physical placement and persistence."""

import json
from dataclasses import asdict
from functools import partial
from statistics import median
from time import perf_counter

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.exploded_view import ExplodedMoveIR, ExplodedViewIR


@pytest.mark.verifies("VER-EXPLODED-SC-NATIVE", id="TEST-EXPLODED-SC-NATIVE")
def test_native_exploded_views(native_case, native_session, native_query, capsys):
    """Given: Three linked centered cubes and two presentation views.
    When: Switch views, save and reopen the same native document.
    Then: Display changes without changing authored occurrence transforms.
    """
    output, command = native_case("exploded_views")
    first = ComponentIR("Cube", (ShapeIR(BoxIR(10, 10, 10)),))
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

        # One calibrated native mask, no image renderer or geometry export.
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

        query(backend, "explode.show", {"view": by_name["Automatic"]["id"]})
        _assert_state(backend, query, ids, assembled, automatic)
        query(backend, "explode.show", {"view": None})
        _assert_state(backend, query, ids, assembled, assembled)
        # Temporary comparative diagnostic; remove before full qualification.
        _benchmark_assembled(backend, query, executed, output, capsys)
        backend.save(path)
        query(backend, "doc.open", {"path": str(path)})
        assert query(backend, "explode.list", {})["views"] == views
        _assert_state(backend, query, ids, assembled, assembled)
        query(backend, "explode.show", {"view": by_name["Manual"]["id"]})
        _assert_state(backend, query, ids, assembled, manual)
        bodies = backend.measure()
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


def _benchmark_assembled(backend, query, executed, output, capsys):
    """Measure existing native operations on the same warm assembled model."""
    samples = {}
    warmup = {}
    sizes = []
    for repetition in range(6):
        target = output / f"diagnostic-{repetition}.step"
        operations = (
            ("placement", partial(query, backend, "component.list", {})),
            ("measure", backend.measure),
            (
                "silhouette",
                partial(
                    query, backend, "inspect.silhouette", {"view": "top", "rows": 600}
                ),
            ),
            (
                "screenshot",
                partial(
                    backend.screenshot,
                    view="top",
                    width=700,
                    height=600,
                    grid=False,
                    axes=False,
                ),
            ),
            ("step_export", partial(backend.export, executed, target)),
        )
        ordered = operations if repetition % 2 == 0 else reversed(operations)
        for name, operation in ordered:
            start = perf_counter()
            result = operation()
            elapsed = (perf_counter() - start) * 1000
            if name == "silhouette":
                assert result["projection"] == "parallel"
                assert result["box_mm"][0] == pytest.approx((-5, -5))
                assert result["box_mm"][1] == pytest.approx((65, 5))
            elif name == "step_export":
                sizes.append(target.stat().st_size)
                assert sizes[-1] > 0
            if repetition == 0:
                warmup[name] = elapsed
            else:
                samples.setdefault(name, []).append(elapsed)
    report = {
        "model": "three assembled linked cubes",
        "unit": "ms",
        "repetitions": 5,
        "warmup_ms": warmup,
        "step_bytes": sizes,
        "operations": {
            name: {
                "median": median(values),
                "min": min(values),
                "max": max(values),
                "samples": values,
            }
            for name, values in samples.items()
        },
    }
    (output / "comparative-timing.json").write_text(json.dumps(report, indent=2))
    with capsys.disabled():
        print("S123_NATIVE_BENCHMARK " + json.dumps(report, sort_keys=True))
