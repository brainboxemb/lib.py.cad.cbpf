"""Direct adapter boundary: neutral box intent to measured geometry."""

import math

import pytest

from cbpf.ir import BoxIR, ModelIR, ShapeIR
from cbpf.ir.parameter import ParameterIR
from cbpf.ir.primitives3d import CylinderIR
from cbpf.ir.scalar import LiteralIR
from cbpf.ir.shape import BodyPatternIR, BooleanIR


@pytest.mark.verifies("VER-BOX-NATIVE-GEOMETRY", id="TEST-BOX-NATIVE-GEOMETRY")
def test_adapter_box_geometry(native_backend):
    """Realize the centered box without frontend or engine.

    Given: Neutral IR for a centered 60 x 40 x 10 mm box.
    When: The open SolidCraft adapter executes that IR.
    Then: One closed body has volume 24000 mm³ and exact centered bounds.
    """
    model = ModelIR((ShapeIR(BoxIR(60, 40, 10)),))
    result = native_backend.execute(model)
    (body,) = native_backend.measure()

    assert not result.simulated
    assert result.created_bodies == (body.name,)
    assert body.closed
    assert body.volume_mm3 == pytest.approx(60 * 40 * 10)
    assert body.minimum == pytest.approx((-30, -20, -5))
    assert body.maximum == pytest.approx((30, 20, 5))


@pytest.mark.parametrize("kind", ["linear", "rectangular"])
@pytest.mark.parametrize("applied", [False, True])
@pytest.mark.verifies("VER-SOLPAT-COUNT-ONE-EDIT", id="TEST-SOLPAT-COUNT-ONE-EDIT")
def test_adapter_pattern_one_original_saved_edits(
    kind, applied, native_case, native_session, native_query
):
    """Given: One original and a real native body or applied feature pattern.
    When: Save, reopen, change count 1 to 2 and back to 1.
    Then: Retain the pattern identity and exact geometry in both states.
    """
    output, command = native_case(f"pattern_one_{kind}_{applied}")
    count = ParameterIR("copies_count", LiteralIR(1), "")
    if applied:
        base = ShapeIR(BoxIR(60, 40, 8), name="Plate")
        tool = ShapeIR(CylinderIR(4, 20), position=(-15, 0, 0))
        source = ShapeIR(BooleanIR(base, tool, "cut"))
    else:
        source = ShapeIR(BoxIR(10, 6, 4), name="Seed")
    if kind == "linear":
        pattern = BodyPatternIR(
            source,
            kind,
            (count,),
            (20,),
            (1, 0, 0),
            source_step=0 if applied else None,
        )
    else:
        pattern = BodyPatternIR(
            source,
            kind,
            (count, 1),
            (20, 20),
            (1, 0, 0),
            (0, 1, 0),
            alignment=("start", "start"),
            reversed=(False, False),
            source_step=0 if applied else None,
        )
    model = ModelIR((ShapeIR(pattern),))
    design = output / "model.sc"
    with native_session(output, command) as backend:
        executed = backend.execute(model)
        (original,) = executed.created_bodies
        identity = executed.created_features[-1]
        name = native_query(backend, "timeline.inspect", {"feature": identity})["name"]
        commands = [c.to_dict() for c in backend.last_commands]
        (native,) = [
            c["params"] for c in commands if c["command"] == "solid.pattern.rectangular"
        ]
        assert native["count1"] == "copies_count"
        assert ("features" in native) is applied
        assert ("bodies" in native) is not applied
        _verify_pattern_one(backend, native_query, original, applied, 1)
        backend.save(design)
    with native_session(output, command, "reopen-session.json") as backend:
        native_query(backend, "doc.open", {"path": str(design)})
        _verify_pattern_one(backend, native_query, original, applied, 1)
        for value in (2, 1):
            edit = native_query(
                backend,
                "parameters.change",
                {"name": "copies_count", "expression": value},
            )
            assert edit["errors"] == []
            _verify_pattern_one(backend, native_query, original, applied, value)
            observed = native_query(backend, "timeline.inspect", {"feature": identity})
            assert observed["name"] == name
            saved = output / f"copies-{value}.sc"
            backend.save(saved)
            native_query(backend, "doc.open", {"path": str(saved)})
            _verify_pattern_one(backend, native_query, original, applied, value)


def test_persistent_session_diagnostic(native_case, native_session, native_query):
    """Compare fresh processes and catalog-style document reset on one worker.

    Given: Eight neutral boxes with reused body and parameter names.
    When: Compare fresh processes with catalog-style resets in A/B/B/A order.
    Then: Every box has independent bounds, volume and parameter values,
          reset removes residual state, and previous execution handles expire.
    """
    import json
    from time import perf_counter

    from cbpf.shared.diagnostics import ForgeError

    lengths = (12, 24, 16, 32, 18, 30, 20, 28)
    output, command = native_case("persistent_session_diagnostic")
    phases = []

    def build(backend, length):
        param = ParameterIR("length_mm", LiteralIR(length), "mm")
        model = ModelIR((ShapeIR(BoxIR(param, 8, 6), name="Seed"),))
        result = backend.execute(model)
        (body,) = backend.measure()
        assert body.name == "Seed" and result.created_bodies == (body.name,)
        assert body.closed
        assert body.volume_mm3 == pytest.approx(length * 8 * 6)
        assert body.minimum == pytest.approx((-length / 2, -4, -3))
        assert body.maximum == pytest.approx((length / 2, 4, 3))
        table = native_query(backend, "parameters.list", {"filter": "user"})
        assert not table["cycles"]
        rows = {row["name"]: row for row in table["parameters"]}
        assert set(rows) == {"length_mm"}
        assert rows["length_mm"]["value"] == pytest.approx(length)
        return result

    for index, mode in enumerate(("fresh", "persistent", "persistent", "fresh")):
        started = perf_counter()
        reset_seconds = []
        if mode == "fresh":
            for case, length in enumerate(lengths):
                trace = f"phase-{index}-case-{case}-session.json"
                with native_session(output, command, trace) as backend:
                    build(backend, length)
        else:
            with native_session(
                output, command, f"phase-{index}-session.json"
            ) as backend:
                previous = None
                for length in lengths:
                    if previous is not None:
                        reset_started = perf_counter()
                        _reset_for_probe(backend, native_query)
                        with pytest.raises(ForgeError, match="current executed model"):
                            backend.export(previous, format="sc")
                        reset_seconds.append(perf_counter() - reset_started)
                    previous = build(backend, length)
        phases.append(
            {
                "phase": index,
                "mode": mode,
                "models": len(lengths),
                "elapsed_seconds": perf_counter() - started,
                "reset_seconds": reset_seconds,
            }
        )
    report = {"lengths_mm": lengths, "phases": phases}
    (output / "timing.json").write_text(json.dumps(report, indent=2))
    print("Persistent session diagnostic:", json.dumps(report))


def _reset_for_probe(backend, query):
    """Use the existing CAD catalog's fail-closed reset observations."""
    before = query(backend, "document.revision", {})["document_id"]
    query(backend, "file.new", {})
    after = query(backend, "document.revision", {})["document_id"]
    assert after and before != after
    assert not backend.measure()
    parameters = query(backend, "parameters.list", {"filter": "all"})
    assert not parameters["parameters"] and not parameters["cycles"]
    document = query(
        backend, "document.inspect", {"bodies": "names", "timeline": "summary"}
    )
    assert not any(
        document[key]
        for key in ("bodies", "params", "sketches", "selection", "timeline")
    )
    assert document["active_sketch"] is None and document["path"] is None
    components = query(backend, "component.list", {"compact": True})
    roots = components["components"]
    assert components["active"] == 0
    assert not components["active_path"] and not components["pending_moves"]
    assert len(roots) == 1 and roots[0]["id"] == 0
    assert not any(
        roots[0][key]
        for key in (
            "bodies",
            "features",
            "sketches",
            "construction",
            "occurrences",
            "children",
        )
    )


def _verify_pattern_one(backend, query, original, applied, count):
    bodies = backend.measure()
    if applied:
        (body,) = bodies
        assert body.name == original and body.closed
        assert body.minimum == pytest.approx((-30, -20, -4))
        assert body.maximum == pytest.approx((30, 20, 4))
        assert body.volume_mm3 == pytest.approx((60 * 40 - count * math.pi * 4) * 8)
        faces = query(backend, "model.faces", {"body": original})["faces"]
        centers = {
            tuple(round(v, 6) for v in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(2)
        }
        assert centers == {(-15 + i * 20, 0) for i in range(count)}
    else:
        assert len(bodies) == count
        assert all(
            body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies
        )
        assert sorted(tuple(body.minimum) for body in bodies) == [
            (-5 + i * 20, -3, -2) for i in range(count)
        ]
        seed = next(body for body in bodies if body.name == original)
        assert seed.minimum == pytest.approx((-5, -3, -2))
        assert seed.maximum == pytest.approx((5, 3, 2))
