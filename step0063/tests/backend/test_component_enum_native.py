"""Native geometry and parameter publication for create-time enum choices."""

import json
import math
from pathlib import Path

import pytest
from test_parameters_native import _query, _runtime, _table

from forge.backend.solidcraft import SolidCraftBackend
from forge.forge import Forge

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "component_enum.py"
_SOURCE = FIXTURE.read_text(encoding="utf-8").split("\nmodel = ")[0]


@pytest.mark.parametrize("variant", ["fillet", "chamfer", "sharp"])
def test_native_component_enum(variant):
    output, command = _runtime("component_enum_" + variant)
    call = (
        "CornerBracket()"
        if variant == "fillet"
        else f"CornerBracket(inner_corner_type=CornerType.{variant.upper()})"
    )
    forge = Forge()
    model = forge.load_model(f"{_SOURCE}\nmodel = {call}\n")
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    design = output / "model.sc"
    with forge:
        forge.execute(model)
        _verify(forge, backend, variant, 4)
        commands = [item.to_dict() for item in backend.last_commands]
        modifiers = [
            item["command"]
            for item in commands
            if item["command"] in {"solid.fillet", "solid.chamfer"}
        ]
        assert modifiers == ([] if variant == "sharp" else [f"solid.{variant}"])
        forge.save(design)
        forge.screenshot(output / "preview.png")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(design)})
        _verify(fresh, reopened, variant, 4)
        if variant != "sharp":
            change = _query(
                reopened,
                "parameters.change",
                {"name": "inner_corner_size_mm", "expression": 5},
            )
            assert change["errors"] == []
            _verify(fresh, reopened, variant, 5)
            fresh.save(output / "edited.sc")
    (output / "ir.json").write_text(json.dumps(model.to_dict(), indent=2))
    (output / "commands.json").write_text(json.dumps(commands, indent=2))
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(
        json.dumps(reopened.trace, indent=2)
    )


def _verify(forge, backend, variant, size):
    (body,) = forge.measure()
    assert body.closed
    assert body.minimum == pytest.approx((-30, -20, -6))
    assert body.maximum == pytest.approx((30, 20, 6))
    removed = {
        "fillet": 4 * (1 - math.pi / 4) * size**2 * 12,
        "chamfer": 4 * size**2 * 12 / 2,
        "sharp": 0,
    }[variant]
    assert body.volume_mm3 == pytest.approx(60 * 40 * 12 - removed)
    table = _table(backend)
    assert set(table) == (
        set() if variant == "sharp" else {"inner_corner_size_mm"}
    )
    if variant != "sharp":
        assert table["inner_corner_size_mm"]["value"] == pytest.approx(size)
        assert table["inner_corner_size_mm"]["unit"] == "mm"
