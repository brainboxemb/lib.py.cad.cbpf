"""Native exploded presentation, exact physical placement and persistence."""

import json
import math
from dataclasses import asdict
from functools import partial
from statistics import median
from time import perf_counter

import pytest

from cbpf.ir import BoxIR, Circle2DIR, ExtrudeIR, ModelIR, ShapeIR, SketchIR
from cbpf.ir.component import ComponentIR, OccurrenceIR, PlacementIR
from cbpf.ir.exploded_view import ExplodedMoveIR, ExplodedViewIR
from cbpf.ir.shape import BooleanIR, Face
from cbpf.shared.geometry import Faces


@pytest.mark.verifies("VER-EXPLODED-SC-NATIVE", id="TEST-EXPLODED-SC-NATIVE")
def test_native_exploded_views(native_case, native_session, native_query):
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


@pytest.mark.parametrize("count", [12, 100])
def test_diagnostic_plate_verification(
    count, native_case, native_session, native_query, capsys
):
    """Given: A plate with 12 or 100 known circular through-holes.
    When: Measure, inspect, project and round-trip the plate in a warm session.
    Then: Analytic geometry agrees and the small negative controls discriminate.
    """
    output, command = native_case(f"diagnostic_plate_{count}")
    centers, width = _plate_dimensions(count)
    expected = (120, width, 3)
    query = native_query
    reference = output / "reference.step"
    saved = output / "plate.sc"
    samples = {}
    warmup = {}
    with native_session(output, command) as backend:
        executed = backend.execute(_plate_model(centers, expected))
        (body,) = backend.measure()
        assert _plate_measure_matches(body, expected, count)
        identity = body.name
        backend.save(saved)
        backend.export(executed, reference)
        for repetition in range(6):
            target = output / f"roundtrip-{repetition}.step"
            operations = (
                ("measure", backend.measure),
                ("faces", partial(query, backend, "model.faces", {"body": identity})),
                (
                    "silhouette",
                    partial(
                        query,
                        backend,
                        "inspect.silhouette",
                        {"view": "top", "rows": 600},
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
                (
                    "step_export",
                    partial(
                        query,
                        backend,
                        "file.export",
                        {"path": str(target), "format": "step"},
                    ),
                ),
            )
            ordered = operations if repetition % 2 == 0 else reversed(operations)
            for name, operation in ordered:
                start = perf_counter()
                result = operation()
                _record_timing(name, start, repetition, samples, warmup)
                if name == "measure":
                    assert len(result) == 1
                    assert _plate_measure_matches(result[0], expected, count)
                elif name == "faces":
                    assert _plate_faces_match(result, centers)
                elif name == "silhouette":
                    assert _plate_mask_matches(result, centers, expected)
                elif name == "step_export":
                    assert target.stat().st_size > 0
            start = perf_counter()
            query(
                backend,
                "file.insert_step",
                {"path": str(target), "name": "Reference", "link": False},
            )
            _record_timing("step_import", start, repetition, samples, warmup)
            (imported,) = [item for item in backend.measure() if item.name != identity]
            start = perf_counter()
            comparison = _compare_plate(backend, query, identity, imported.name)
            _record_timing("compare", start, repetition, samples, warmup)
            assert comparison["identical"]
            start = perf_counter()
            query(backend, "doc.open", {"path": str(saved)})
            _record_timing("reset", start, repetition, samples, warmup)
            assert len(backend.measure()) == 1

    report = {
        "holes": count,
        "unit": "ms",
        "reference_bytes": reference.stat().st_size,
        "warmup_ms": warmup,
        "operations": {
            name: {
                "median": median(values),
                "min": min(values),
                "max": max(values),
                "samples": values,
            }
            for name, values in samples.items()
        },
        "comparison_scope": "STEP roundtrip, not independent design equivalence",
    }
    with capsys.disabled():
        print("S123_PLATE_BENCHMARK " + json.dumps(report, sort_keys=True))
    (output / "comparative-timing.json").write_text(json.dumps(report, indent=2))

    # The smaller model is sufficient to exercise distinct failure modes.
    if count == 12:
        _diagnose_plate_errors(
            native_case, native_session, query, centers, expected, reference, capsys
        )


def _plate_dimensions(count):
    if count == 12:
        return tuple((x, y) for x in (-45, -15, 15, 45) for y in (-20, 0, 20)), 60
    return tuple((x, y) for x in range(-45, 46, 10) for y in range(-45, 46, 10)), 110


def _plate_model(centers, dimensions):
    base = ShapeIR(BoxIR(*dimensions), name="Plate")
    sketch = SketchIR(
        "Holes",
        Face(base, Faces.TOP),
        tuple(Circle2DIR(5, point) for point in centers),
    )
    cut = ShapeIR(ExtrudeIR(sketch, None, through_all=True))
    return ModelIR((ShapeIR(BooleanIR(base, cut, "cut"), name="Plate"),))


def _plate_measure_matches(body, dimensions, count):
    length, width, height = dimensions
    return (
        body.closed
        and body.minimum == pytest.approx(tuple(-v / 2 for v in dimensions))
        and body.maximum == pytest.approx(tuple(v / 2 for v in dimensions))
        and body.volume_mm3
        == pytest.approx((length * width - count * math.pi * 2.5**2) * height)
    )


def _plate_faces_match(result, centers):
    observed = {
        tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
        for face in result["faces"]
        if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2.5)
    }
    return observed == set(centers)


def _plate_mask_matches(mask, centers, dimensions):
    # Sample well inside and outside each circular boundary; this is not a
    # subpixel or full-raster equivalence test.
    length, width, _ = dimensions
    if (
        mask["projection"] != "parallel"
        or mask["right"] != pytest.approx((1, 0, 0))
        or mask["up"] != pytest.approx((0, 1, 0))
        or mask["box_mm"][0] != pytest.approx((-length / 2, -width / 2))
        or mask["box_mm"][1] != pytest.approx((length / 2, width / 2))
    ):
        return False

    def occupied(x, y):
        column = int((x + length / 2) / mask["mm_per_px"])
        row = int((width / 2 - y) / mask["mm_per_px"])
        return any(lo <= column < hi for lo, hi in mask["mask"][row])

    for x, y in centers:
        if occupied(x, y):
            return False
        for direction in range(8):
            angle = direction * math.pi / 4
            dx, dy = math.cos(angle), math.sin(angle)
            if occupied(x + 1.5 * dx, y + 1.5 * dy):
                return False
            if not occupied(x + 3.5 * dx, y + 3.5 * dy):
                return False
    return True


def _compare_plate(backend, query, candidate, reference):
    return query(
        backend,
        "inspect.compare",
        {
            "a": candidate,
            "b": reference,
            "tolerance": 0.05,
            "spacing": 0.25,
            "measure_regions": False,
        },
    )


def _record_timing(name, start, repetition, samples, warmup):
    elapsed = (perf_counter() - start) * 1000
    if repetition == 0:
        warmup[name] = elapsed
    else:
        samples.setdefault(name, []).append(elapsed)


def _diagnose_plate_errors(
    native_case, native_session, query, centers, dimensions, reference, capsys
):
    x, y = centers[0]
    length, width, height = dimensions
    variants = (
        ("shifted", ((x + 3, y), *centers[1:]), dimensions, (True, False, False)),
        ("wider", centers, (length + 1, width, height), (False, True, False)),
        ("thicker", centers, (length, width, height + 1), (False, True, True)),
    )
    for name, points, size, expected in variants:
        output, command = native_case(f"diagnostic_plate_{name}")
        # Keep imported files in the native session's allowed workspace.
        target = output / "reference.step"
        target.write_bytes(reference.read_bytes())
        with native_session(output, command) as backend:
            backend.execute(_plate_model(points, size))
            (body,) = backend.measure()
            actual = (
                _plate_measure_matches(body, dimensions, len(centers)),
                _plate_faces_match(
                    query(backend, "model.faces", {"body": body.name}), centers
                ),
                _plate_mask_matches(
                    query(backend, "inspect.silhouette", {"view": "top", "rows": 600}),
                    centers,
                    dimensions,
                ),
            )
            assert actual == expected
            query(
                backend,
                "file.insert_step",
                {"path": str(target), "name": "Reference", "link": False},
            )
            (imported,) = [item for item in backend.measure() if item.name != body.name]
            comparison = _compare_plate(backend, query, body.name, imported.name)
            assert not comparison["identical"]
        with capsys.disabled():
            print(
                "S123_PLATE_ERROR "
                + json.dumps(
                    {
                        "variant": name,
                        "measure_pass": actual[0],
                        "faces_pass": actual[1],
                        "silhouette_pass": actual[2],
                        "compare_pass": comparison["identical"],
                    },
                    sort_keys=True,
                )
            )
