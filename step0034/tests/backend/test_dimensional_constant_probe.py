"""Test SolidCraft's own dimensional literal syntax without Forge expressions."""

import json

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge


def test_native_dimensioned_pitch_literal():
    output, command = _runtime("native_dimensional_constant")
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        try:
            _query(backend, "parameters.add", {
                "name": "length_mm", "expression": 250, "unit": "mm",
            })
            _query(backend, "parameters.add", {
                "name": "count_count",
                "expression": "floor(length_mm / (100 mm))",
                "unit": "",
            })
            _verify(backend, 250, 2)
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            _verify(reopened, 250, 2)
            for length, expected in ((350, 3), (150, 1), (1000, 10)):
                changed = _query(reopened, "parameters.change", {
                    "name": "length_mm", "expression": length,
                })
                assert changed["errors"] == []
                _verify(reopened, length, expected)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )


def _verify(backend, length, count):
    table = _table(backend)
    assert set(table) == {"length_mm", "count_count"}
    assert table["length_mm"]["value"] == pytest.approx(length)
    assert table["count_count"]["value"] == pytest.approx(count)
    assert table["count_count"]["unit"] == ""
