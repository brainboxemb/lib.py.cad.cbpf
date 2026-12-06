"""Native material union of crossing closed sketch strokes."""

import math

import pytest

from cbpf import Anchor, Box, Direction, Faces, Parameter, Sketch, SlotCenterToCenter2D
from cbpf.ir.model import ModelIR


@pytest.mark.verifies("VER-EXTRUDE-OVERLAP-NATIVE", id="TEST-EXTRUDE-OVERLAP-NATIVE")
@pytest.mark.parametrize("patterned", [False, True])
def test_overlapping_logo_strokes(patterned, native_case, forge_session, native_query):
    """Given: Nine overlapping rounded strokes around three enclosed islands.
    When: Cut once with explicit strokes or two native patterns, then edit.
    Then: Count material once, keep all three islands and retain one cut.
    """
    width = Parameter("stroke_mm", 0.6)
    depth = Parameter("engraving_mm", 0.6)
    plate = Box(20, 20, 5, anchor=Anchor.BOTTOM, name="Plate")
    x = 2 * math.sqrt(3)
    vertices = ((0, 4), (x, 2), (x, -2), (0, -4), (-x, -2), (-x, 2))
    with Sketch("Logo", plane=plate.face(Faces.TOP)) as sketch:
        if patterned:
            rim = SlotCenterToCenter2D(vertices[0], vertices[1], width)
            sketch.circular_pattern(rim, count=6)
            spoke = SlotCenterToCenter2D((0, 0), vertices[0], width)
            sketch.circular_pattern(spoke, count=3)
        else:
            for a, b in zip(vertices, vertices[1:] + vertices[:1], strict=True):
                SlotCenterToCenter2D(a, b, width)
            for vertex in vertices[::2]:
                SlotCenterToCenter2D((0, 0), vertex, width)
    model = plate - sketch.extrude(depth, dir=Direction.NEGATIVE)
    output, command = native_case(f"overlapping_logo_{patterned}")
    with forge_session(output, command) as (forge, backend):
        result = forge.execute(ModelIR((model.to_ir(),)))
        assert result.created_bodies == ("Plate",)
        assert len(result.created_sketches) == 1
        commands = [item.to_dict() for item in backend.last_commands]
        solids = [item for item in commands if item["command"].startswith("solid.")]
        assert [item["command"] for item in solids] == ["solid.box", "solid.extrude"]
        assert solids[-1]["params"]["operation"] == "cut"
        assert solids[-1]["params"]["targets"] == ["Plate"]
        patterns = [
            item for item in commands if item["command"] == "sketch.pattern.circular"
        ]
        assert len(patterns) == (2 if patterned else 0)
        if patterned:
            assert [item["params"]["count"] for item in patterns] == [6, 3]
            assert all(len(item["params"]["entities"]) == 4 for item in patterns)
        _verify(forge, backend, native_query, 0.6, 0.6)
        forge.save(output / "model.sc")
        forge.screenshot(output / "preview.png")
    with forge_session(output, command, "reopen-session.json") as (forge, backend):
        native_query(backend, "doc.open", {"path": str(output / "model.sc")})
        _verify(forge, backend, native_query, 0.6, 0.6)
        for name, value, w, d in (
            ("stroke_mm", 0.8, 0.8, 0.6),
            ("engraving_mm", 0.8, 0.8, 0.8),
            ("stroke_mm", 0.6, 0.6, 0.8),
            ("engraving_mm", 0.6, 0.6, 0.6),
        ):
            changed = native_query(
                backend, "parameters.change", {"name": name, "expression": value}
            )
            assert changed["errors"] == [], (name, changed)
            _verify(forge, backend, native_query, w, d)
        forge.save(output / "restored.sc")


def _verify(forge, backend, query, width, depth):
    (body,) = forge.measure()
    assert body.closed and body.name == "Plate"
    assert body.minimum == pytest.approx((-10, -10, 0))
    assert body.maximum == pytest.approx((10, 10, 5))
    # Offset the hexagon outward by r; subtract the three inward-offset
    # rhombi. Each rhombus has two 60-degree and two 120-degree corners.
    radius = width / 2
    area = 36 * width + (math.pi - 8 * math.sqrt(3)) * radius**2
    assert body.volume_mm3 == pytest.approx(2000 - area * depth, abs=1e-4, rel=0)
    # The origin and a spoke midpoint must be recessed. Interior witnesses
    # of each rhombus and the outside plate must remain at the top plane.
    points = (
        (0, 0.1),
        (0, 2),
        (math.sqrt(3), 1),
        (-math.sqrt(3), 1),
        (0, -2),
        (8, 8),
    )
    hits = query(
        backend,
        "view.pick",
        {
            "bodies": [body.name],
            "clouds": False,
            "rays": [{"origin": [x, y, 15], "dir": [0, 0, -1]} for x, y in points],
        },
    )["hits"]
    assert len(hits) == len(points)
    assert [hit["point"][2] for hit in hits] == pytest.approx(
        [5 - depth, 5 - depth, 5, 5, 5, 5], abs=1e-6, rel=0
    )
