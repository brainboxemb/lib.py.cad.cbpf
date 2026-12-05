"""Direct applied Hole source in linear, circular and path native patterns."""

import math

import pytest

from forge import Box, Hole, Polygon2D, Sketch
from forge.ir.model import ModelIR


@pytest.mark.parametrize("kind", ["linear", "circular", "path"])
@pytest.mark.verifies(
    "VER-SOLPAT-NATIVE-DIRECT-HOLE", id="TEST-SOLPAT-NATIVE-DIRECT-HOLE"
)
def test_direct_hole_pattern_native(kind, native_case, native_query, forge_session):
    """Given: A plate with one explicitly applied single Hole.
    When: Apply the linear, circular or path feature pattern.
    Then: The closed body has exact hole centers, volume and one native seed.
    """
    output, command = native_case("direct_hole_" + kind)
    plate = Box(200, 160, 10)
    hole = Hole(d=6).on(plate.top, x=30 if kind == "circular" else 0)
    plate = plate + hole
    if kind == "linear":
        plate = plate.linear_pattern(hole, count=3, spacing=20)
        expected = {(0, 0), (20, 0), (40, 0)}
    elif kind == "circular":
        plate = plate.circular_pattern(hole, count=4)
        expected = {(30, 0), (0, 30), (-30, 0), (0, -30)}
    else:
        with Sketch("Path") as path:
            Polygon2D([(0, 0), (100, 0), (100, 60), (0, 60)])
        plate = plate.path_pattern(hole, path=path, count=3, spacing=20)
        expected = {(0, 0), (20, 0), (40, 0)}
    with forge_session(output, command) as (forge, backend):
        forge.execute(ModelIR((plate.to_ir(),)))
        (body,) = forge.measure()
        assert body.closed
        assert body.volume_mm3 == pytest.approx(
            (200 * 160 - len(expected) * math.pi * 9) * 10
        )
        faces = native_query(backend, "model.faces", {"body": body.name})["faces"]
        centers = {
            tuple(round(value, 6) for value in face["cylinder"]["origin"][:2])
            for face in faces
            if face.get("cylinder") and face["cylinder"]["radius"] == pytest.approx(3)
        }
        assert centers == expected
        commands = [c.to_dict() for c in backend.last_commands]
        assert sum(c["command"] == "solid.hole" for c in commands) == 1
        (pattern,) = [c for c in commands if c["command"].startswith("solid.pattern.")]
        assert len(pattern["params"]["features"]) == 1
        assert "bodies" not in pattern["params"]
        forge.save(output / "model.sc")
