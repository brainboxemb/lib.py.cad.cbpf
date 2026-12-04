"""Native grouped named endpoint and semantic selection proof."""

import json
import math

import pytest
from test_parameters_native import _query, _runtime

from forge import (
    Axis,
    Close,
    Direction,
    Edges,
    Faces,
    Left,
    Parameter,
    Path2D,
    Polygon2D,
    Right,
    Start,
    Up,
)
from forge.backend.solidcraft import SolidCraftBackend
from forge.backend.solidcraft.commands.edge_modifier import EdgeModifierCommand
from forge.forge import Forge
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["fillet", "chamfer"])
def test_grouped_endpoints_native_and_saved_edit(kind):
    output, command = _runtime("composed_endpoints_" + kind)
    height = Parameter("height_mm", 15)
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(height)
    selection = Edges.at_start("a") + Edges.at_end("d") + Edges.at_end("b")
    model = getattr(body, kind)(2, edges=selection)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    removed = 2 * (4 - math.pi) if kind == "fillet" else 4
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (modifier,) = [
            c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
        ]
        assert len(modifier.references) == 2
        (measured,) = forge.measure()
        assert measured.closed
        assert measured.volume_mm3 == pytest.approx((60 * 40 - removed) * 15)
        forge.save(output / "model.sc")
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        _query(reopened, "doc.open", {"path": str(output / "model.sc")})
        changed = _query(
            reopened, "parameters.change", {"name": "height_mm", "expression": 20}
        )
        assert changed["errors"] == []
        (edited,) = fresh.measure()
        assert edited.closed
        assert edited.volume_mm3 == pytest.approx((60 * 40 - removed) * 20)
        fresh.save(output / "edited.sc")
    (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    (output / "reopen-session.json").write_text(json.dumps(reopened.trace, indent=2))


def test_mixed_named_and_direction_selection_native():
    output, command = _runtime("composed_mixed_edges")
    body = Polygon2D(
        [("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]
    ).extrude(15)
    selection = Edges.at_start("a") + Edges.parallel(Axis.Z)
    model = body.fillet(2, edges=selection)
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    with forge:
        forge.execute(ModelIR((model.to_ir(),)))
        (modifier,) = [
            c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
        ]
        assert len(modifier.references) == 4
        (actual,) = forge.measure()
        assert actual.closed
        assert actual.volume_mm3 == pytest.approx((60 * 40 - 4 * (4 - math.pi)) * 15)
        forge.save(output / "model.sc")


def test_corner_bracket_grouped_endpoint_sequence():
    output, command = _runtime("corner_bracket_grouped_endpoints")
    width = Parameter("width_mm", 24)
    profile = Path2D(
        [
            Start(0, 0),
            Right(60, name="outer_horizontal"),
            Up(12, name="horizontal_tip"),
            Left(48, name="inner_horizontal"),
            Up(48, name="inner_vertical"),
            Left(12, name="vertical_tip"),
            Close(name="outer_vertical"),
        ]
    )
    body = profile.extrude(width, dir=Direction.BOTH)
    body = body.fillet(4, edges=Edges.at_end("inner_horizontal"))
    body = body.chamfer(6, edges=Edges.at_start("outer_horizontal"))
    body = body.chamfer(
        3,
        edges=Edges.at_start("horizontal_tip") + Edges.at_end("vertical_tip"),
    )
    body = body.chamfer(
        0.6,
        edges=Edges.at_end("horizontal_tip") + Edges.at_start("vertical_tip"),
    )
    body = body.chamfer(0.3, edges=Edges.from_faces(Faces.TOP, Faces.BOTTOM))
    forge = Forge()
    backend = SolidCraftBackend(command, workspace=output)
    forge.configure_backend(backend)
    area = 60 * 12 + 48 * 12 + 16 - 4 * math.pi - 18 - 9 - 0.36
    with forge:
        try:
            forge.execute(ModelIR((body.to_ir(),)))
            modifiers = [
                c for c in backend.last_commands if isinstance(c, EdgeModifierCommand)
            ]
            assert [c.kind for c in modifiers] == [
                "fillet",
                "chamfer",
                "chamfer",
                "chamfer",
                "chamfer",
            ]
            assert [len(c.references) for c in modifiers[:4]] == [1, 1, 2, 2]
            assert len(modifiers[4].references) > 12
            (actual,) = forge.measure()
            assert actual.closed
            assert actual.minimum == pytest.approx((0, 0, -12))
            assert actual.maximum == pytest.approx((60, 60, 12))
            assert 0 < actual.volume_mm3 < area * 24
            forge.save(output / "model.sc")
        finally:
            (output / "session.json").write_text(json.dumps(backend.trace, indent=2))
    fresh = Forge()
    reopened = SolidCraftBackend(command, workspace=output)
    fresh.configure_backend(reopened)
    with fresh:
        try:
            _query(reopened, "doc.open", {"path": str(output / "model.sc")})
            changed = _query(
                reopened, "parameters.change", {"name": "width_mm", "expression": 30}
            )
            assert changed["errors"] == []
            (edited,) = fresh.measure()
            assert edited.closed
            assert edited.volume_mm3 - actual.volume_mm3 == pytest.approx(area * 6)
            fresh.save(output / "edited.sc")
        finally:
            (output / "reopen-session.json").write_text(
                json.dumps(reopened.trace, indent=2)
            )
