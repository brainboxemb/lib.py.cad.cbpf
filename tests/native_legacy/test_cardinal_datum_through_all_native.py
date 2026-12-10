"""Measure same-owner datum through cuts, sketch frames and saved edits."""

import json
import math

import pytest

from cbpf import Anchor, Box, Circle2D, Parameter, Sketch
from cbpf.backend.solidcraft import SolidCraftBackend
from cbpf.forge import Forge
from cbpf.ir.model import ModelIR


@pytest.mark.parametrize("side,sign", [("top", 1), ("bottom", -1)])
@pytest.mark.parametrize("moved", [False, True])
def test_box_datum_through_cut_saved_edit(side, sign, moved, native_case, native_query):
    """Keep local XY position and inward cut extent across edits."""
    output, command = native_case(f"datum_through_{side}_{moved}")
    height = Parameter("height_mm", 18)
    plate = Box(100, 80, height)
    if moved:
        plate = plate.move(x=Parameter("x_mm", 13), y=7)
    with Sketch("Datum holes", plane=getattr(plate, side)) as sketch:
        Circle2D(d=8).move(x=12, y=9)
    model = ModelIR(((plate - sketch.extrude(through_all=True)).to_ir(),))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(model)
        (sketch_id,) = result.created_sketches
        _verify(
            forge,
            backend,
            sketch_id,
            sign,
            13 if moved else 0,
            7 if moved else 0,
            18,
            native_query,
        )
        extrude = [
            item.to_dict()["params"]
            for item in backend.last_commands
            if item.to_dict()["command"] == "solid.extrude"
        ][-1]
        assert extrude["through_all"] is True
        assert extrude["operation"] == "cut"
        assert "distance" not in extrude
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = native_query(
            reopened, "parameters.change", {"name": "height_mm", "expression": 24}
        )
        assert changed["errors"] == []
        if moved:
            changed = native_query(
                reopened, "parameters.change", {"name": "x_mm", "expression": 25}
            )
            assert changed["errors"] == []
        _verify(
            fresh,
            reopened,
            sketch_id,
            sign,
            25 if moved else 0,
            7 if moved else 0,
            24,
            native_query,
        )
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_box_derived_postcut_datum_grid_selection(native_case, native_query):
    """Exercise a second datum cut on an already perforated anchored plate."""
    output, command = native_case("datum_postcut_grid")
    height = Parameter("height_mm", 18)
    plate = Box(100, 80, height, anchor=Anchor.BOTTOM)
    with Sketch("First", plane=plate.top) as sketch:
        Circle2D(d=8)
    plate = plate - sketch.extrude(through_all=True)
    with Sketch("Grid", plane=plate.top) as grid_sketch:
        seed = Circle2D(d=6)
        grid = grid_sketch.rectangular_pattern(
            seed, count=(3, 3), spacing=20, alignment="center"
        )
    plate = plate - grid_sketch.extrude(
        through_all=True, profiles=grid.exclude([(1, 1)])
    )
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        result = forge.execute(ModelIR((plate.to_ir(),)))
        assert len(result.created_sketches) == 2
        (body,) = forge.measure()
        assert body.closed
        area = 100 * 80 - math.pi * (16 + 8 * 9)
        assert body.volume_mm3 == pytest.approx(area * 18)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        native_query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = native_query(
            reopened, "parameters.change", {"name": "height_mm", "expression": 24}
        )
        assert changed["errors"] == []
        (body,) = fresh.measure()
        assert body.volume_mm3 == pytest.approx(area * 24)
        for sketch_id in result.created_sketches:
            observed = native_query(reopened, "sketch.inspect", {"sketch": sketch_id})
            assert observed["plane"]["origin"] == pytest.approx((0, 0, 24))


def _verify(forge, backend, sketch, sign, x, y, height, native_query):
    (body,) = forge.measure()
    assert body.closed
    assert body.volume_mm3 == pytest.approx((100 * 80 - math.pi * 16) * height)
    observed = native_query(backend, "sketch.inspect", {"sketch": sketch})
    plane = observed["plane"]
    assert plane["origin"] == pytest.approx((x, y, sign * height / 2))
    assert plane["x_dir"] == pytest.approx((1, 0, 0))
    assert plane["y_dir"] == pytest.approx((0, sign, 0))
    (profile,) = observed["profiles"]
    assert profile["centroid_sketch"] == pytest.approx((12, 9))
