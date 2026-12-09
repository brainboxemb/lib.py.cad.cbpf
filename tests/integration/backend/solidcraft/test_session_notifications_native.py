"""Native adapter protocol: asynchronous notification and response identity."""

import json
from statistics import median
from time import perf_counter

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.scalar import LiteralIR


def test_native_notifications_preserve_reply_and_body_identity(
    native_case, native_session
):
    """Observe genuine runtime notifications without an authoring or engine layer.

    Given: Neutral IR for a 60 x 40 x 10 mm box.
    When: The adapter executes, measures and saves the real native body.
    Then: The returned identity and closed volume agree and the wire trace
          contains a resources/list_changed notification.
    """
    output, command = native_case("native_session_notifications")
    with native_session(output, command) as backend:
        (name,) = backend.execute(ModelIR((ShapeIR(BoxIR(60, 40, 10)),))).created_bodies
        (body,) = backend.measure()
        assert body.name == name and body.closed
        assert body.volume_mm3 == pytest.approx(24000)
        backend.save(output / "model.sc")

    notifications = [
        entry["notification"] for entry in backend.trace if "notification" in entry
    ]
    assert any(
        note["method"] == "notifications/resources/list_changed"
        for note in notifications
    )


def test_exploratory_session_timing(native_case, native_session, native_query):
    """Compare equivalent cold and reused sessions on this runner only.

    Given: The same parameterized box and independent build/verify roles.
    When: Alternate fresh process and persistent reset for twelve pairs.
    Then: Every saved, edited and restored geometry is correct; retain
          phase durations without imposing a hosted-runner speed threshold.
    """
    length = ParameterIR("length_mm", LiteralIR(60), "mm")
    model = ModelIR((ShapeIR(BoxIR(length, 40, 10)),))
    rows = []
    summary = None
    for index in range(13):
        order = ("cold", "warm") if index % 2 == 0 else ("warm", "cold")
        for mode in order:
            output, command = native_case(f"session_timing_{index:02d}_{mode}")
            row = _timing_sample(
                model, output, command, native_session, native_query, mode
            )
            row.update(pair=index, mode=mode, warmup=index == 0)
            (output / "timing.json").write_text(json.dumps(row, indent=2))
            if index == 0 and mode == "warm":
                summary = output
            if index:
                rows.append(row)
    assert summary is not None
    medians = {
        mode: {
            phase: median(row[phase] for row in rows if row["mode"] == mode)
            for phase in rows[0]
            if phase.endswith("_s")
        }
        for mode in ("cold", "warm")
    }
    report = {"samples": rows, "median_seconds": medians}
    (summary / "timing-summary.json").write_text(json.dumps(report, indent=2))
    print("SESSION_TIMING " + json.dumps(report))


def _timing_sample(model, output, command, native_session, query, mode):
    """Measure equivalent build, save, reopen and parameter operations."""
    timings = {}
    build_role = "build" if mode == "warm" else None
    verify_role = "verify" if mode == "warm" else None
    design = output / "model.sc"

    start = perf_counter()
    with native_session(output, command, role=build_role) as backend:
        timings["build_entry_s"] = perf_counter() - start
        start = perf_counter()
        (identity,) = backend.execute(model).created_bodies
        timings["build_execute_s"] = perf_counter() - start
        start = perf_counter()
        _timing_measure(backend, identity, 60)
        timings["build_measure_s"] = perf_counter() - start
        start = perf_counter()
        backend.save(design)
        timings["save_s"] = perf_counter() - start
        start = perf_counter()
    timings["build_exit_s"] = perf_counter() - start
    assert design.is_file()

    start = perf_counter()
    with native_session(
        output, command, "reopen-session.json", role=verify_role
    ) as backend:
        timings["verify_entry_s"] = perf_counter() - start
        start = perf_counter()
        query(backend, "doc.open", {"path": str(design)})
        timings["reopen_s"] = perf_counter() - start
        start = perf_counter()
        _timing_measure(backend, identity, 60)
        timings["reopen_measure_s"] = perf_counter() - start
        for phase, length in (("edit", 80), ("restore", 60)):
            start = perf_counter()
            result = query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": f"{length} mm"},
            )
            timings[f"{phase}_s"] = perf_counter() - start
            assert result["errors"] == []
            start = perf_counter()
            _timing_measure(backend, identity, length)
            timings[f"{phase}_measure_s"] = perf_counter() - start
        start = perf_counter()
    timings["verify_exit_s"] = perf_counter() - start
    return timings


def _timing_measure(backend, identity, length):
    """Assert independently calculated bounds and volume for every state."""
    (body,) = backend.measure()
    assert body.name == identity
    assert body.closed
    assert body.volume_mm3 == pytest.approx(length * 40 * 10)
    assert body.minimum == pytest.approx((-length / 2, -20, -5))
    assert body.maximum == pytest.approx((length / 2, 20, 5))
