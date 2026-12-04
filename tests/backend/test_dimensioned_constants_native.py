"""Native count and constant-unit regressions, including saved design edits."""

import json
from dataclasses import asdict
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_dimensioned_constants_native_pattern():
    output, command = _runtime("dimensioned_constants")
    folder = Path(__file__).resolve().parents[2] / "examples/dimensioned_constants"
    forge = Forge()
    model = forge.load_file_model(folder / "model.py")
    assert model.to_dict() == json.loads((folder / "expected-ir.yml").read_text())
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        before = forge.measure()
        _verify(before, 2)
        assert set(_table(backend)) == {"length_mm", "count"}
        assert _table(backend)["count"]["value"] == 2
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for length, count in ((350, 3), (1000, 10)):
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "length_mm", "expression": length},
            )
            assert changed["errors"] == []
            table = _table(reopened)
            assert set(table) == {"length_mm", "count"}
            assert table["count"]["value"] == count
            _verify(fresh.measure(), count)
        fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "execution.json").write_text(
        json.dumps({**asdict(result), "status": "passed"}, indent=2)
    )
    (output / "verification.json").write_text(
        json.dumps(
            {
                "result": "passed",
                "execution_id": result.execution_id,
                "bodies": [asdict(body) for body in before],
            },
            indent=2,
        )
    )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_unnamed_derived_pattern_count():
    output, command = _runtime("unnamed_derived_pattern_count")
    forge = Forge()
    model = forge.load_model(
        "from forge import Axis, Box, cadmath\n"
        "PITCH_MM = 100\n"
        "length_mm = 250\n"
        "count = cadmath.floor(length_mm / PITCH_MM)\n"
        "model = Box(10, 6, 4).linear_pattern("
        "count=count, spacing=PITCH_MM, direction=Axis.X)\n"
    )
    assert [p.name for p in model.parameters] == ["length_mm"]
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(model)
        assert set(_table(backend)) == {"length_mm"}
        _verify(forge.measure(), 2)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        for length, count in ((350, 3), (1000, 10)):
            changed = _query(
                reopened,
                "parameters.change",
                {"name": "length_mm", "expression": length},
            )
            assert changed["errors"] == []
            assert set(_table(reopened)) == {"length_mm"}
            _verify(fresh.measure(), count)


def test_fixed_noncanonical_dimension_and_derived_count():
    output, command = _runtime("dimensioned_constant_cm")
    forge = Forge()
    model = forge.load_model(
        "from forge import Box, cadmath\n"
        "PITCH_CM = 10\n"
        "HEIGHT_IN = 0.5\n"
        "length_mm = 250\n"
        "count = cadmath.floor(length_mm / PITCH_CM)\n"
        "Box(PITCH_CM, count * 10, HEIGHT_IN)\n"
    )
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(model)
        for length, count in ((250, 2), (150, 1), (1000, 10)):
            changed = _query(
                backend,
                "parameters.change",
                {"name": "length_mm", "expression": length},
            )
            assert changed["errors"] == []
            table = _table(backend)
            assert set(table) == {"length_mm"}
            (body,) = forge.measure()
            assert body.closed
            assert body.volume_mm3 == pytest.approx(100 * count * 10 * 12.7)


def _verify(bodies, count):
    assert len(bodies) == count
    assert all(body.closed and body.volume_mm3 == pytest.approx(240) for body in bodies)
    centers = {
        tuple(round((lo + hi) / 2, 6) for lo, hi in zip(b.minimum, b.maximum))
        for b in bodies
    }
    assert centers == {(i * 100, 0, 0) for i in range(count)}
