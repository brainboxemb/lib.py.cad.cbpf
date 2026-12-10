"""Permanent flat M8 rail consumer: exact slots and length-only edits."""

import json
import math
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge


def test_mounting_rail_length_drives_all_openings():
    output, command = _runtime("mounting_rail_m8")
    folder = Path(__file__).resolve().parents[2] / "examples/mounting_rail_m8"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    assert [p.name for p in model.parameters] == ["length_mm"]
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    evidence = {}
    with forge:
        try:
            result = forge.execute(model)
            (sketch,) = result.created_sketches
            evidence["250"] = _verify(forge, backend, sketch, 250, (5, 3, 2))
            forge.save(output / "model.sc")
            forge.screenshot(output / "preview.png")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify(fresh, reopened, sketch, 250, (5, 3, 2))
            for length, counts in (
                (350, (7, 4, 3)),
                (150, (3, 2, 1)),
                (1000, (20, 10, 10)),
            ):
                changed = _query(
                    reopened,
                    "parameters.change",
                    {"name": "length_mm", "expression": length},
                )
                assert changed["errors"] == []
                evidence[str(length)] = _verify(fresh, reopened, sketch, length, counts)
                fresh.save(output / f"length-{length}.sc")
                fresh.screenshot(output / f"length-{length}.png")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
            (output / "edit-evidence.json").write_text(json.dumps(evidence, indent=2))
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [evidence["250"]["body"]],
                "lengths": evidence,
            },
            indent=2,
        )
    )


def test_mounting_rail_model_set_preserves_history():
    """Build the public nominal rail, set final length, then edit saved history."""
    output, command = _runtime("mounting_rail_m8_set")
    folder = Path(__file__).resolve().parents[2] / "examples/mounting_rail_m8_set"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert [p.name for p in model.parameters] == ["length_mm"]
    assert model.parameters[0].evaluate() == 250
    assert model.parameter_edit_values == ((("length_mm", 150),),)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    observations = {}
    design = output / "model.sc"
    with forge:
        result = forge.execute(model)
        (sketch,) = result.created_sketches
        calls = [item.to_dict() for item in backend.last_commands]
        names = [item["command"] for item in calls]
        assert names.count("solid.box") == names.count("parameters.change") == 1
        assert names.index("solid.box") < names.index("parameters.change")
        assert names.index("solid.extrude") < names.index("parameters.change")
        observations["150"] = _verify(forge, backend, sketch, 150, (3, 2, 1))
        forge.save(design)
        forge.screenshot(output / "preview.png")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    reopened = SolidCraftBackend(command, workspace=output)
    fresh = Forge()
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design)})
        _verify(fresh, reopened, sketch, 150, (3, 2, 1))
        for length, counts in ((2000, (40, 20, 20)), (150, (3, 2, 1))):
            response = _query(
                reopened,
                "parameters.change",
                {"name": "length_mm", "expression": length},
            )
            assert response["errors"] == []
            observations[str(length)] = _verify(fresh, reopened, sketch, length, counts)
            fresh.save(output / f"length-{length}.sc")
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [observations["150"]["body"]],
                "lengths": observations,
            },
            indent=2,
        )
    )


@pytest.mark.parametrize(
    "case", ["mounting_rail_m8_optional_set", "mounting_rail_m8_auto_suppress_set"]
)
def test_mounting_rail_optional_cut_set_full_range(case):
    """Author at 250 mm, set 50, and restore the same optional physical cut."""
    output, command = _runtime(case)
    folder = Path(__file__).resolve().parents[2] / "examples"
    forge = Forge()
    model = forge.load_file_model(folder / case / "model.py")
    assert [p.name for p in model.parameters] == ["length_mm"]
    assert model.parameters[0].evaluate() == 250
    assert model.parameter_edit_values == ((("length_mm", 50),),)
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    evidence = {}
    with forge:
        result = forge.execute(model)
        sketches = result.created_sketches
        assert len(sketches) == 2
        table = _query(backend, "config.table", {})
        (identity,) = (
            row["target"]["suppress"]
            for row in table["targets"]
            if "suppress" in row["target"]
        )
        assert identity in result.created_features
        feature = _query(backend, "timeline.inspect", {"feature": identity})
        assert feature["suppressed"] and feature["error"] is None
        evidence["50"] = _verify(forge, backend, sketches[:1], 50, (1, 1, 0))
        forge.save(design)
        forge.screenshot(output / "preview.png")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design)})
        _verify(fresh, reopened, sketches[:1], 50, (1, 1, 0))
        for length, counts in (
            (68.74, (1, 1, 0)),
            (68.76, (2, 1, 0)),
            (91.69, (2, 1, 0)),
            (91.71, (2, 1, 1)),
            (142.49, (3, 1, 1)),
            (142.51, (3, 2, 1)),
            (150, (3, 2, 1)),
            (250, (5, 3, 2)),
            (1000, (20, 10, 10)),
            (2000, (40, 20, 20)),
            (50, (1, 1, 0)),
        ):
            response = _query(
                reopened,
                "parameters.change",
                {"name": "length_mm", "expression": length},
            )
            assert response["errors"] == []
            feature = _query(reopened, "timeline.inspect", {"feature": identity})
            assert feature["id"] == identity and feature["error"] is None
            assert feature["suppressed"] is (counts[2] == 0)
            active = sketches if counts[2] else sketches[:1]
            evidence[str(length)] = _verify(fresh, reopened, active, length, counts)
            if length in (50, 2000):
                fresh.save(output / f"length-{length}.sc")
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [evidence["50"]["body"]],
                "lengths": evidence,
            },
            indent=2,
        )
    )


def _verify(forge, backend, sketch, length, counts):
    nr, nl, nt = counts
    table = _table(backend)
    assert set(table) == {"length_mm"}
    assert table["length_mm"]["value"] == pytest.approx(length)
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-13.5, 0, 0), abs=1e-6)
    assert body.maximum == pytest.approx((13.5, length, 1.25), abs=1e-6)
    round_area = math.pi * 6.25**2
    long_area = 6.4 * 3.6 + math.pi * 3.2**2
    transverse_area = 8.4 * 6.6 + math.pi * 4.2**2
    expected = (
        27 * length - nr * round_area - nl * long_area - nt * transverse_area
    ) * 1.25
    assert body.volume_mm3 == pytest.approx(expected, rel=0, abs=1e-4)
    sketches = sketch if isinstance(sketch, tuple) else (sketch,)
    observations = [
        _query(backend, "sketch.inspect", {"sketch": identity}) for identity in sketches
    ]
    observed = observations if isinstance(sketch, tuple) else observations[0]
    boundary = [
        curve
        for item in observations
        for curve in item["curves"]
        if not curve.get("construction")
    ]
    circles = [c for c in boundary if c["type"] == "circle"]
    assert sorted(tuple(round(v, 6) for v in c["center_at"]) for c in circles) == [
        (0, 12.5 + i * 50) for i in range(nr)
    ]
    assert all(c["radius"] == pytest.approx(6.25, abs=1e-6) for c in circles)
    arcs = [c for c in boundary if c["type"] == "arc"]
    assert len(arcs) == 2 * (nl + nt)
    assert len(boundary) == nr + 4 * (nl + nt)
    for radius, centers in (
        (3.2, [(0, 37.5 + i * 100 + d) for i in range(nl) for d in (-1.8, 1.8)]),
        (4.2, [(x, 87.5 + i * 100) for i in range(nt) for x in (-3.3, 3.3)]),
    ):
        selected = [c for c in arcs if math.isclose(c["radius"], radius, abs_tol=1e-6)]
        actual = sorted(tuple(round(v, 6) for v in c["center_at"]) for c in selected)
        assert actual == sorted(tuple(round(v, 6) for v in p) for p in centers)
    return {
        "body": asdict(body),
        "counts": counts,
        "sketch": observed,
        "parameters": table,
    }
